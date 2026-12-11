# -*- coding: utf-8 -*-
"""
core/diemdoc/ai_router.py — Bộ Định Tuyến & Xoay Vòng API Key Đa Nền Tảng (Điểm Đọc)
======================================================================================
Quản lý xoay vòng key (Round-Robin) và dự phòng liên nền tảng (Cross-Provider Fallback)
cho 5 nền tảng miễn phí: Gemini, Groq, Mistral, Cloudflare Workers AI, OpenRouter (:free).

- Bảo mật: Đọc key từ `.env` tại ROOT (đã chặn bởi `.gitignore`), che giấu giá trị key
  khi ghi log (`...XXXX`), tuyệt đối không dùng `GITHUB_TOKENS`.
- Phân công sở trường:
  + Vision / Video QA: `gemini` -> `openrouter` (model `:free` hỗ trợ image)
  + Text / Tóm tắt / SEO / HTML: `groq` -> `mistral` -> `cloudflare` -> `openrouter` -> `gemini`
"""

from __future__ import annotations

import os
import sys

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

import base64
import json
import mimetypes
import threading
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple, Union

import requests

try:
    from dotenv import dotenv_values
except ImportError:  # pragma: no cover — slim environments (e.g. GitHub Cloud render worker)
    dotenv_values = None  # type: ignore[assignment]

try:
    from google import genai
    from google.genai import types
except ImportError:  # pragma: no cover
    genai = None  # type: ignore[assignment]
    types = None  # type: ignore[assignment]

try:
    from openai import OpenAI
except ImportError:  # pragma: no cover
    OpenAI = None  # type: ignore[assignment,misc]

from . import paths

ENV_PATH = Path(paths.ROOT) / ".env"
OPENROUTER_CACHE_PATH = Path(paths.WORK) / "openrouter_free_models.json"

DEFAULT_TEXT_PROVIDERS: Tuple[str, ...] = ("groq", "mistral", "cloudflare", "openrouter", "gemini")
DEFAULT_VISION_PROVIDERS: Tuple[str, ...] = ("gemini", "openrouter")

DEFAULT_MODELS: Dict[str, List[str]] = {
    "gemini_text": ["gemini-3.5-flash-lite", "gemini-3.5-flash", "gemini-2.5-flash-lite"],
    "gemini_vision": ["gemini-3.5-flash", "gemini-3.5-flash-lite"],
    "groq": ["openai/gpt-oss-120b", "openai/gpt-oss-20b", "allam-2-7b"],
    "mistral": ["mistral-small-latest", "open-mistral-nemo", "ministral-8b-latest"],
    "cloudflare": [
        "@cf/meta/llama-3.3-70b-instruct-fp8-fast",
        "@cf/meta/llama-3.1-8b-instruct",
    ],
    "openrouter_text": [
        "openrouter/free",
        "nvidia/nemotron-3.5-lightning:free",
        "google/gemma-4-31b-it:free",
        "google/gemma-4-26b-a4b-it:free",
        "nvidia/nemotron-3.5-super-vl:free",
    ],
    "openrouter_vision": [
        "nvidia/nemotron-3.5-super-vl:free",
        "google/gemma-4-31b-it:free",
        "google/gemma-4-26b-a4b-it:free",
        "nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free",
    ],
}


def mask_secret(val: str) -> str:
    """Che giấu API key khi ghi log, chỉ giữ 4 ký tự cuối."""
    s = (val or "").strip()
    if len(s) <= 8:
        return "****"
    return f"***{s[-4:]}"


def _parse_csv(raw: str) -> List[str]:
    return [x.strip().strip("\"'") for x in (raw or "").split(",") if x.strip()]


class KeyPool:
    """Quản lý danh sách key/tài khoản xoay vòng an toàn đa luồng."""

    def __init__(self, provider: str, entries: List[Any]) -> None:
        self.provider = provider
        self.entries = entries
        self._idx = 0
        self._lock = threading.Lock()
        self._last_call_ts = 0.0

    def __len__(self) -> int:
        return len(self.entries)

    def acquire_sequence(self) -> List[Tuple[int, Any]]:
        """Trả về thứ tự xoay vòng bắt đầu từ con trỏ hiện tại và tịnh tiến con trỏ."""
        if not self.entries:
            return []
        with self._lock:
            n = len(self.entries)
            start = self._idx % n
            self._idx = (self._idx + 1) % n
            return [((start + offset) % n, self.entries[(start + offset) % n]) for offset in range(n)]

    def throttle(self, min_interval_sec: float) -> None:
        """Giãn nhịp gọi API liên tiếp trên cùng nền tảng để tránh vượt RPM."""
        if min_interval_sec <= 0:
            return
        with self._lock:
            now = time.monotonic()
            if self._last_call_ts > 0.0:
                wait = self._last_call_ts + min_interval_sec - now
                if wait > 0:
                    time.sleep(wait)
            self._last_call_ts = time.monotonic()


def _load_env_map() -> Dict[str, str]:
    """Đọc biến môi trường từ `.env` (ưu tiên file `.env`, fallback `os.environ`)."""
    merged: Dict[str, str] = {}
    if ENV_PATH.exists():
        if dotenv_values is not None:
            raw_vals = dotenv_values(str(ENV_PATH))
            for k, v in raw_vals.items():
                if k and v is not None:
                    merged[k.strip()] = str(v).strip()
        else:
            for line in ENV_PATH.read_text(encoding="utf-8").splitlines():
                s = line.strip()
                if not s or s.startswith("#") or "=" not in s:
                    continue
                k, v = s.split("=", 1)
                merged[k.strip()] = v.strip().strip("\"'")
    for key_name in (
        "GEMINI_API_KEYS",
        "GROQ_API_KEYS",
        "OPENROUTER_API_KEYS",
        "MISTRAL_API_KEYS",
        "CLOUDFLARE_ACCOUNT_ID",
        "CLOUDFLARE_API_TOKENS",
    ):
        if not merged.get(key_name) and os.environ.get(key_name):
            merged[key_name] = os.environ[key_name].strip()
    return merged


def _build_pools() -> Dict[str, KeyPool]:
    env = _load_env_map()
    cf_ids = _parse_csv(env.get("CLOUDFLARE_ACCOUNT_ID", ""))
    cf_tokens = _parse_csv(env.get("CLOUDFLARE_API_TOKENS", ""))
    cf_pairs = list(zip(cf_ids, cf_tokens))  # Ghép cặp chính xác theo đúng index

    return {
        "gemini": KeyPool("gemini", _parse_csv(env.get("GEMINI_API_KEYS", ""))),
        "groq": KeyPool("groq", _parse_csv(env.get("GROQ_API_KEYS", ""))),
        "openrouter": KeyPool("openrouter", _parse_csv(env.get("OPENROUTER_API_KEYS", ""))),
        "mistral": KeyPool("mistral", _parse_csv(env.get("MISTRAL_API_KEYS", ""))),
        "cloudflare": KeyPool("cloudflare", cf_pairs),
    }


_POOLS_LOCK = threading.Lock()
_POOLS: Optional[Dict[str, KeyPool]] = None


def get_pools(reload_env: bool = False) -> Dict[str, KeyPool]:
    global _POOLS
    with _POOLS_LOCK:
        if _POOLS is None or reload_env:
            _POOLS = _build_pools()
        return _POOLS


def fetch_openrouter_free_models(force_refresh: bool = False) -> Dict[str, List[str]]:
    """
    Lấy danh sách model miễn phí (đuôi `:free`) từ OpenRouter API, phân tách Text & Vision.
    Kết quả được cache 6 giờ tại WORK/openrouter_free_models.json.
    """
    if not force_refresh and OPENROUTER_CACHE_PATH.exists():
        age = time.time() - OPENROUTER_CACHE_PATH.stat().st_mtime
        if age < 6 * 3600:
            try:
                cached = json.loads(OPENROUTER_CACHE_PATH.read_text(encoding="utf-8"))
                if cached.get("text"):
                    return cached
            except Exception:
                pass

    text_free: List[str] = []
    vision_free: List[str] = []
    try:
        resp = requests.get("https://openrouter.ai/api/v1/models", timeout=15)
        if resp.status_code == 200:
            data = resp.json().get("data", [])
            for m in data:
                mid = str(m.get("id") or "")
                if not mid.endswith(":free"):
                    continue
                arch = m.get("architecture") or {}
                in_mods = [str(x).lower() for x in (arch.get("input_modalities") or [])]
                if "image" in in_mods:
                    vision_free.append(mid)
                text_free.append(mid)
    except Exception:
        pass

    result = {
        "text": text_free or list(DEFAULT_MODELS["openrouter_text"]),
        "vision": vision_free or list(DEFAULT_MODELS["openrouter_vision"]),
    }
    try:
        OPENROUTER_CACHE_PATH.parent.mkdir(parents=True, exist_ok=True)
        OPENROUTER_CACHE_PATH.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    except Exception:
        pass
    return result


def _encode_image_data_url(image_path: Union[str, Path]) -> Tuple[bytes, str, str]:
    p = Path(image_path)
    if not p.exists():
        raise FileNotFoundError(f"Không tìm thấy ảnh: {p}")
    mime, _ = mimetypes.guess_type(str(p))
    if not mime or not mime.startswith("image/"):
        mime = "image/jpeg"
    raw = p.read_bytes()
    b64 = base64.b64encode(raw).decode("ascii")
    return raw, mime, f"data:{mime};base64,{b64}"


def _is_retryable_or_fatal_key_error(exc: Exception) -> bool:
    """Kiểm tra lỗi có nên đổi sang key/nền tảng tiếp theo hay không."""
    msg = str(exc).lower()
    markers = (
        "429", "402", "rate", "quota", "limit", "timeout", "timed out",
        "connection", "502", "503", "504", "401", "403", "404", "400",
        "invalid", "unavailable", "subscription", "payment", "rỗng", "empty",
    )
    return any(m in msg for m in markers) or isinstance(exc, (requests.RequestException, TimeoutError, OSError))


def _call_gemini(
    api_key: str,
    model: str,
    prompt: str,
    system_prompt: str = "",
    image_paths: Optional[Sequence[Union[str, Path]]] = None,
    temperature: float = 0.3,
    max_tokens: int = 2048,
    timeout: int = 45,
) -> str:
    if genai is None or types is None:
        raise ImportError("Thiếu thư viện `google-genai`. Cài bằng: pip install google-genai")
    contents: List[Any] = []
    if image_paths:
        for ip in image_paths:
            raw, mime, _ = _encode_image_data_url(ip)
            contents.append(types.Part.from_bytes(data=raw, mime_type=mime))
    contents.append(prompt)

    cfg = types.GenerateContentConfig(
        temperature=temperature,
        max_output_tokens=max_tokens,
        system_instruction=system_prompt or None,
    )

    # Key đầu AQ. trên Google AI / Vertex AI Express hỗ trợ vertexai=True, fallback sang AI Studio chuẩn nếu cần
    modes = (True, False) if api_key.startswith("AQ.") else (False, True)
    last_err: Optional[Exception] = None
    for use_vertex in modes:
        try:
            client = genai.Client(
                vertexai=use_vertex,
                api_key=api_key,
                http_options=types.HttpOptions(timeout=timeout * 1000),
            )
            resp = client.models.generate_content(model=model, contents=contents, config=cfg)
            text = (getattr(resp, "text", None) or "").strip()
            if not text:
                raise RuntimeError("Gemini trả về phản hồi rỗng")
            return text
        except Exception as exc:
            last_err = exc
            continue
    assert last_err is not None
    raise last_err


def _call_openai_compat(
    base_url: str,
    api_key: str,
    model: str,
    prompt: str,
    system_prompt: str = "",
    image_paths: Optional[Sequence[Union[str, Path]]] = None,
    temperature: float = 0.3,
    max_tokens: int = 2048,
    timeout: int = 45,
    extra_headers: Optional[Dict[str, str]] = None,
    is_openrouter: bool = False,
) -> str:
    if OpenAI is None:
        raise ImportError("Thiếu thư viện `openai`. Cài bằng: pip install openai")
    # Tránh zstd/brotli decoder lỗi `process() takes no keyword arguments` trên httpx2
    headers = {"Accept-Encoding": "gzip, deflate"}
    if extra_headers:
        headers.update(extra_headers)
    client = OpenAI(
        base_url=base_url,
        api_key=api_key,
        timeout=float(timeout),
        max_retries=0,
        default_headers=headers,
    )
    messages: List[Dict[str, Any]] = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})

    if image_paths:
        user_parts: List[Dict[str, Any]] = [{"type": "text", "text": prompt}]
        for ip in image_paths:
            _, _, data_url = _encode_image_data_url(ip)
            user_parts.append({"type": "image_url", "image_url": {"url": data_url}})
        messages.append({"role": "user", "content": user_parts})
    else:
        messages.append({"role": "user", "content": prompt})

    kwargs: Dict[str, Any] = {
        "model": model,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
    }
    if is_openrouter and model != "openrouter/free":
        kwargs["extra_body"] = {"reasoning": {"enabled": False}}

    try:
        resp = client.chat.completions.create(**kwargs)
    except Exception as exc:
        if is_openrouter and "reasoning" in str(exc).lower():
            kwargs.pop("extra_body", None)
            kwargs["max_tokens"] = max(max_tokens, 1024)
            resp = client.chat.completions.create(**kwargs)
        else:
            raise

    content = (resp.choices[0].message.content or "").strip()
    if not content:
        raise RuntimeError(f"Model {model} trả về phản hồi rỗng")
    return content


def _call_cloudflare(
    account_id: str,
    api_token: str,
    model: str,
    prompt: str,
    system_prompt: str = "",
    temperature: float = 0.3,
    max_tokens: int = 2048,
    timeout: int = 45,
) -> str:
    url = f"https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/run/{model}"
    messages: List[Dict[str, str]] = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})
    messages.append({"role": "user", "content": prompt})

    resp = requests.post(
        url,
        headers={"Authorization": f"Bearer {api_token}", "Content-Type": "application/json"},
        json={"messages": messages, "temperature": temperature, "max_tokens": max_tokens},
        timeout=timeout,
    )
    if resp.status_code != 200:
        raise RuntimeError(f"HTTP {resp.status_code}: {resp.text[:240]}")
    payload = resp.json()
    if not payload.get("success", False):
        raise RuntimeError(f"Cloudflare AI error: {payload.get('errors')}")
    res = payload.get("result") or {}
    text = str(res.get("response") or res.get("text") or "").strip()
    if not text:
        raise RuntimeError(f"Cloudflare AI ({model}) trả về rỗng")
    return text


def _is_free_openrouter_model(model_id: str) -> bool:
    return model_id == "openrouter/free" or model_id.endswith(":free")


def _models_for_provider(provider: str, is_vision: bool, explicit_model: Optional[str]) -> List[str]:
    if explicit_model:
        if provider == "openrouter" and not _is_free_openrouter_model(explicit_model):
            raise ValueError(f"OpenRouter bắt buộc dùng model miễn phí (`:free` hoặc `openrouter/free`), nhận được: {explicit_model}")
        return [explicit_model]

    if provider == "gemini":
        return list(DEFAULT_MODELS["gemini_vision" if is_vision else "gemini_text"])
    if provider == "openrouter":
        discovered = fetch_openrouter_free_models()
        base = list(DEFAULT_MODELS["openrouter_vision" if is_vision else "openrouter_text"])
        pool = discovered["vision" if is_vision else "text"]
        merged = base + [m for m in pool if m not in base]
        # Giữ tối đa 5 model :free để fallback gọn nhẹ không quá tốn thời gian
        return [m for m in merged if _is_free_openrouter_model(m)][:5]
    return list(DEFAULT_MODELS[provider])


def _invoke_single(
    provider: str,
    entry: Any,
    model: str,
    prompt: str,
    system_prompt: str,
    image_paths: Optional[Sequence[Union[str, Path]]],
    temperature: float,
    max_tokens: int,
    timeout: int,
) -> str:
    if provider == "gemini":
        return _call_gemini(entry, model, prompt, system_prompt, image_paths, temperature, max_tokens, timeout)
    if provider == "groq":
        return _call_openai_compat(
            "https://api.groq.com/openai/v1", entry, model, prompt, system_prompt, None, temperature, max_tokens, timeout
        )
    if provider == "mistral":
        return _call_openai_compat(
            "https://api.mistral.ai/v1", entry, model, prompt, system_prompt, None, temperature, max_tokens, timeout
        )
    if provider == "openrouter":
        return _call_openai_compat(
            "https://openrouter.ai/api/v1",
            entry,
            model,
            prompt,
            system_prompt,
            image_paths,
            temperature,
            max_tokens,
            timeout,
            extra_headers={"HTTP-Referer": "https://diemdoc.local", "X-Title": "DD-The-thao"},
            is_openrouter=True,
        )
    if provider == "cloudflare":
        acc_id, token = entry
        return _call_cloudflare(acc_id, token, model, prompt, system_prompt, temperature, max_tokens, timeout)
    raise ValueError(f"Nền tảng không hỗ trợ: {provider}")


def _route_request(
    prompt: str,
    system_prompt: str = "",
    image_paths: Optional[Sequence[Union[str, Path]]] = None,
    providers: Optional[Sequence[str]] = None,
    model_overrides: Optional[Dict[str, str]] = None,
    temperature: float = 0.3,
    max_tokens: int = 2048,
    timeout: int = 45,
    min_interval_sec: float = 2.2,
) -> Dict[str, Any]:
    is_vision = bool(image_paths)
    chain = list(providers or (DEFAULT_VISION_PROVIDERS if is_vision else DEFAULT_TEXT_PROVIDERS))
    pools = get_pools()
    errors: List[str] = []

    for prov in chain:
        pool = pools.get(prov)
        if not pool or len(pool) == 0:
            errors.append(f"{prov}: không có key trong .env")
            continue
        if is_vision and prov in ("groq", "mistral", "cloudflare"):
            errors.append(f"{prov}: bỏ qua cho tác vụ Vision")
            continue

        models = _models_for_provider(prov, is_vision, (model_overrides or {}).get(prov))
        skip_throttle = False
        for key_idx, entry in pool.acquire_sequence():
            key_label = mask_secret(entry[1] if prov == "cloudflare" else entry)
            for mod in models:
                try:
                    if not skip_throttle:
                        pool.throttle(min_interval_sec)
                    t0 = time.monotonic()
                    text = _invoke_single(
                        prov, entry, mod, prompt, system_prompt, image_paths, temperature, max_tokens, timeout
                    )
                    return {
                        "text": text,
                        "provider": prov,
                        "key_index": key_idx,
                        "key_masked": key_label,
                        "model": mod,
                        "latency_sec": round(time.monotonic() - t0, 2),
                        "attempts_failed": errors,
                    }
                except Exception as exc:
                    err_str = f"{prov}[#{key_idx} {key_label} | {mod}]: {str(exc)[:180]}"
                    errors.append(err_str)
                    if not _is_retryable_or_fatal_key_error(exc):
                        break
                    emsg = str(exc).lower()
                    if any(tok in emsg for tok in ("402", "subscription", "payment")):
                        skip_throttle = True
                    # Nếu lỗi theo model (404, phản hồi rỗng, hoặc upstream provider 429 trên OpenRouter) thì thử model dự phòng trên cùng key
                    if any(tok in emsg for tok in ("404", "model", "not found", "unsupported", "endpoint", "rỗng", "provider returned error")):
                        continue
                    break

    raise RuntimeError("Toàn bộ key và nền tảng đều thất bại:\n  - " + "\n  - ".join(errors))


def generate_text(
    prompt: str,
    system_prompt: str = "",
    providers: Optional[Sequence[str]] = None,
    temperature: float = 0.3,
    max_tokens: int = 2048,
    timeout: int = 45,
    min_interval_sec: float = 2.2,
) -> str:
    """Sinh/tóm tắt/viết văn bản hoặc code HTML (ưu tiên Groq -> Mistral -> Cloudflare -> OpenRouter -> Gemini)."""
    return _route_request(
        prompt=prompt,
        system_prompt=system_prompt,
        providers=providers,
        temperature=temperature,
        max_tokens=max_tokens,
        timeout=timeout,
        min_interval_sec=min_interval_sec,
    )["text"]


def generate_text_with_meta(
    prompt: str,
    system_prompt: str = "",
    providers: Optional[Sequence[str]] = None,
    temperature: float = 0.3,
    max_tokens: int = 2048,
    timeout: int = 45,
    min_interval_sec: float = 2.2,
) -> Dict[str, Any]:
    """Giống `generate_text` nhưng trả về đầy đủ metadata (provider, key_index, model, latency)."""
    return _route_request(
        prompt=prompt,
        system_prompt=system_prompt,
        providers=providers,
        temperature=temperature,
        max_tokens=max_tokens,
        timeout=timeout,
        min_interval_sec=min_interval_sec,
    )


def analyze_vision(
    prompt: str,
    image_paths: Sequence[Union[str, Path]],
    system_prompt: str = "",
    providers: Optional[Sequence[str]] = None,
    temperature: float = 0.2,
    max_tokens: int = 2048,
    timeout: int = 60,
    min_interval_sec: float = 2.2,
) -> str:
    """Phân tích/kiểm duyệt ảnh hoặc Contact Sheet (ưu tiên Gemini -> OpenRouter Vision `:free`)."""
    return _route_request(
        prompt=prompt,
        system_prompt=system_prompt,
        image_paths=image_paths,
        providers=providers,
        temperature=temperature,
        max_tokens=max_tokens,
        timeout=timeout,
        min_interval_sec=min_interval_sec,
    )["text"]


def analyze_vision_with_meta(
    prompt: str,
    image_paths: Sequence[Union[str, Path]],
    system_prompt: str = "",
    providers: Optional[Sequence[str]] = None,
    temperature: float = 0.2,
    max_tokens: int = 2048,
    timeout: int = 60,
    min_interval_sec: float = 2.2,
) -> Dict[str, Any]:
    """Giống `analyze_vision` nhưng trả về đầy đủ metadata."""
    return _route_request(
        prompt=prompt,
        system_prompt=system_prompt,
        image_paths=image_paths,
        providers=providers,
        temperature=temperature,
        max_tokens=max_tokens,
        timeout=timeout,
        min_interval_sec=min_interval_sec,
    )


def check_all_providers(test_image: Optional[Union[str, Path]] = None) -> List[Dict[str, Any]]:
    """Kiểm tra kết nối trực tiếp của tất cả 5 nền tảng (mỗi nền tảng test xoay vòng key)."""
    pools = get_pools(reload_env=True)
    results: List[Dict[str, Any]] = []
    ping_prompt = "Chỉ trả lời đúng hai chữ: SAN SANG"

    for prov in ("gemini", "groq", "mistral", "cloudflare", "openrouter"):
        pool = pools.get(prov)
        key_count = len(pool) if pool else 0
        try:
            res = generate_text_with_meta(
                ping_prompt,
                providers=[prov],
                temperature=0.0,
                max_tokens=128,
                timeout=30,
                min_interval_sec=0.5,
            )
            results.append({
                "provider": prov,
                "keys": key_count,
                "status": "PASS",
                "model": res["model"],
                "key_used": f"#{res['key_index']} ({res['key_masked']})",
                "latency_sec": res["latency_sec"],
                "reply": res["text"][:60],
            })
        except Exception as exc:
            results.append({
                "provider": prov,
                "keys": key_count,
                "status": "FAIL",
                "error": str(exc)[:260],
            })

    if test_image and Path(test_image).exists():
        try:
            vres = analyze_vision_with_meta(
                "Ảnh này có rõ chữ và bố cục sạch không? Trả lời ngắn gọn 1 câu tiếng Việt.",
                image_paths=[test_image],
                providers=["gemini", "openrouter"],
                max_tokens=256,
                timeout=45,
                min_interval_sec=0.5,
            )
            results.append({
                "provider": f"vision({vres['provider']})",
                "keys": len(pools.get(vres["provider"], [])),
                "status": "PASS",
                "model": vres["model"],
                "key_used": f"#{vres['key_index']} ({vres['key_masked']})",
                "latency_sec": vres["latency_sec"],
                "reply": vres["text"][:100],
            })
        except Exception as exc:
            results.append({
                "provider": "vision",
                "keys": 0,
                "status": "FAIL",
                "error": str(exc)[:260],
            })

    return results


def extract_json_block(text: str) -> Any:
    """Gỡ markdown code fence và trích xuất đoạn JSON ([...] hoặc {...}) đầu tiên hợp lệ."""
    import ast

    raw = (text or "").strip()
    if not raw:
        raise ValueError("Phản hồi rỗng, không có JSON")

    # Loại bỏ ```json ... ``` hoặc ``` ... ```
    if "```" in raw:
        chunks = [c.strip() for c in raw.split("```") if c.strip()]
        cleaned_chunks: List[str] = []
        for ch in chunks:
            first_nl = ch.find("\n")
            if first_nl != -1 and ch[:first_nl].strip().lower() in ("json", "javascript", "js", "python"):
                ch = ch[first_nl + 1 :].strip()
            cleaned_chunks.append(ch)
        candidates = sorted(cleaned_chunks, key=len, reverse=True) + [raw]
    else:
        candidates = [raw]

    decoder = json.JSONDecoder()
    for cand in candidates:
        for parser in (json.loads, ast.literal_eval):
            try:
                res = parser(cand)
                if isinstance(res, (dict, list)):
                    return res
            except Exception:
                pass
        for idx, ch in enumerate(cand):
            if ch in "[{":
                try:
                    obj, _ = decoder.raw_decode(cand[idx:])
                    return obj
                except Exception:
                    end_ch = "]" if ch == "[" else "}"
                    end_idx = cand.rfind(end_ch)
                    if end_idx > idx:
                        try:
                            res = ast.literal_eval(cand[idx : end_idx + 1])
                            if isinstance(res, (dict, list)):
                                return res
                        except Exception:
                            pass
                    continue
    raise ValueError(f"Không trích xuất được JSON hợp lệ từ phản hồi: {raw[:180]}")


def build_contact_sheet(
    image_paths: Sequence[Union[str, Path]],
    out_path: Optional[Union[str, Path]] = None,
    cols: int = 3,
    cell_w: int = 560,
    cell_h: int = 320,
) -> Path:
    """
    Ghép nhiều ảnh thành 1 Contact Sheet dạng lưới có nhãn `#01 <tên_file>` để kiểm duyệt bằng Vision API,
    giảm tối đa số lượt gọi API. Mặc định lưu vào `WORK/_vision_sheets/`.
    """
    from PIL import Image, ImageDraw, ImageFont, ImageOps

    valid_paths = [Path(p) for p in image_paths if p and Path(p).exists()]
    if not valid_paths:
        raise FileNotFoundError("Không có ảnh hợp lệ để ghép Contact Sheet")

    cols = max(1, min(int(cols), len(valid_paths)))
    rows = (len(valid_paths) + cols - 1) // cols
    pad = 12
    sheet_w = cols * cell_w + (cols + 1) * pad
    sheet_h = rows * cell_h + (rows + 1) * pad

    sheet = Image.new("RGB", (sheet_w, sheet_h), (14, 18, 28))
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.load_default()

    for idx, img_p in enumerate(valid_paths):
        r = idx // cols
        c = idx % cols
        x0 = pad + c * (cell_w + pad)
        y0 = pad + r * (cell_h + pad)
        try:
            with Image.open(img_p) as im:
                rgb = ImageOps.exif_transpose(im).convert("RGB")
                fitted = ImageOps.contain(rgb, (cell_w, cell_h), Image.Resampling.LANCZOS)
                px = x0 + (cell_w - fitted.width) // 2
                py = y0 + (cell_h - fitted.height) // 2
                sheet.paste(fitted, (px, py))
        except Exception:
            draw.rectangle([x0, y0, x0 + cell_w, y0 + cell_h], outline=(255, 80, 80), width=2)

        label = f"#{idx + 1:02d} {img_p.name[:34]}"
        draw.rectangle([x0, y0, min(x0 + cell_w, x0 + len(label) * 7 + 16), y0 + 22], fill=(0, 0, 0))
        draw.text((x0 + 6, y0 + 5), label, fill=(0, 229, 255), font=font)

    if out_path is None:
        sheet_dir = Path(paths.WORK) / "_vision_sheets"
        sheet_dir.mkdir(parents=True, exist_ok=True)
        out_p = sheet_dir / f"sheet_{int(time.time() * 1000)}_{len(valid_paths)}.jpg"
    else:
        out_p = Path(out_path)
        out_p.parent.mkdir(parents=True, exist_ok=True)

    sheet.save(out_p, format="JPEG", quality=88)
    return out_p
