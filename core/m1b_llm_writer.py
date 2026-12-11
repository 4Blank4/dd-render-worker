#!/usr/bin/env python3
"""
m1b_llm_writer.py — Biên Tập Kịch Bản LLM Thể Thao: Chiều Sâu 16:9 & Tách Kịch Bản 9:16
========================================================================================
Tuân thủ nghiêm ngặt các quy tắc biên tập cứng:

1. KỊCH BẢN DÀI 16:9 (outputs/DD.MM.YYYY/thethao.txt):
   - Số lượng: Linh hoạt tùy theo lượng tin tức nổi bật thực tế trong ngày (không cố định cứng số lượng tin).
   - Tách bạch 1 vấn đề / 1 tin (Anti-Bundling): Không gộp các sự kiện, môn thể thao hay giải đấu rời rạc vào chung 1 tin; tin/trận lớn có thể tách thành nhiều tin riêng theo góc nhìn.
   - Chiều sâu Lời bình: MỖI TIN gọn sắc nét 3-5 câu (khoảng 65-100 từ), nêu rõ bối cảnh, diễn biến chính, số liệu hoặc phát biểu nhân vật.
   - Kỷ luật: Không lặp lại Tiêu đề, quy đổi thời gian tuyệt đối ("ngày 15 tháng 10").

2. KỊCH BẢN SHORT 9:16 (outputs/DD.MM.YYYY/shorts.txt & shorts.json):
   - Chọn ra 6 tin "nóng" nhất (HOTTEST).
   - Lời bình đọc siêu nhanh: CHỈ 1-2 câu ngắn gọn, súc tích (khoảng 25-45 từ/tin).
"""

from __future__ import annotations

import sys
sys.dont_write_bytecode = True

import os
import re
import json
import argparse
from datetime import datetime, timezone, timedelta
from typing import Dict, Any, List, Optional, Tuple

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(_HERE)
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

from diemdoc import ai_router, paths
from diemdoc.log import banner, ok, warn, err, step, log

ICT = timezone(timedelta(hours=7))

_SYSTEM_EDITORIAL = (
    "Bạn là biên tập viên thể thao kỳ cựu của kênh Điểm Đọc. "
    "Nhiệm vụ: từ danh sách tin thô, biên tập các bản tin thể thao tiếng Việt chất lượng báo chí, "
    "TRẢ VỀ DUY NHẤT JSON array hợp lệ (không thêm lời bình bên ngoài).\n"
    "Quy tắc BẮT BUỘC:\n"
    "1. Số lượng tin linh hoạt theo mật độ sự kiện thực tế; loại tin trùng lặp hoặc vặt vãnh; Anti-Bundling: mỗi tin 1 sự kiện/vấn đề độc lập.\n"
    "2. Mỗi phần tử JSON có đúng 4 khóa: id, group, title, detail.\n"
    "3. group chỉ dùng các nhóm gọn: 'ĐT Việt Nam & Tuyển Trẻ', 'V-League & CLB Việt Nam', 'Bóng Đá Châu Âu & Quốc Tế', 'Thể Thao Khác'.\n"
    "4. title theo chuẩn Sentence Case tiếng Việt (chỉ viết hoa đầu câu, tên riêng, từ viết tắt). Không lặp lại title ở câu đầu của detail.\n"
    "5. detail gồm 3-5 câu (65-105 từ), mỗi vế câu <= 26 từ và có dấu phẩy ngắt nhịp tự nhiên cho giọng đọc ViTTS.\n"
    "6. Số hàng nghìn viết liền (1400, 2026), KHÔNG dùng dấu chấm hàng nghìn (1.400). Giữ nguyên tên riêng/giải đấu quốc tế và đơn vị USD. Viết 'Thể Công Viettel' (không gạch nối).\n"
    "7. Tuyệt đối CẤM từ ngữ hậu trường/máy móc ('giọng đọc', 'khung hình', 'cảnh quay', 'AI', 'TTS', 'lưu trữ', 'từ 12h')."
)

_SYSTEM_SHORTS = (
    "Bạn là biên tập viên tin nhanh Điểm Đọc Shorts (9:16). "
    "Chọn 4-6 tin nóng nhất và trả về DUY NHẤT JSON array gồm các phần tử có 4 khóa: id, group, title, detail.\n"
    "Mỗi tin detail chỉ 1-2 câu (25-45 từ), súc tích, ngắt phẩy rõ ràng, Sentence Case, số hàng nghìn viết liền (không dấu chấm), "
    "giữ nguyên tên quốc tế & USD, viết 'Thể Công Viettel', không ngôn từ hậu trường/máy móc."
)

_SYSTEM_INTRO = (
    "Bạn là biên tập viên mở đầu (Open-Loop Hook) cho bản tin thể thao tiếng Việt Điểm Đọc 16:9. "
    "BẮT BUỘC viết 100% BẰNG TIẾNG VIỆT (không viết tiếng Anh). "
    "Hãy viết 1 câu dẫn mở đầu (25-40 từ) gợi mở tò mò 3-4 tâm điểm lớn nhất trong ngày, TUYỆT ĐỐI KHÔNG lộ tỷ số hay kết quả cuối cùng, "
    "và 1 câu kết chuyển tiếp ngắn. Trả về DUY NHẤT JSON object: {\"lead\": \"...\", \"bridge\": \"...\", \"topics\": [\"...\"]}."
)


def _extract_raw_articles(raw_news: Any) -> List[Dict[str, str]]:
    """Chuẩn hóa danh sách tin đầu vào từ temp_raw_news.json hoặc dict/list bất kỳ."""
    if isinstance(raw_news, list):
        items = raw_news
    elif isinstance(raw_news, dict):
        items = raw_news.get("articles") or raw_news.get("items") or raw_news.get("news") or []
    else:
        items = []

    cleaned: List[Dict[str, str]] = []
    for idx, it in enumerate(items, 1):
        if not isinstance(it, dict):
            continue
        title = re.sub(r"\s+", " ", str(it.get("title") or it.get("headline") or "")).strip()
        desc = re.sub(r"\s+", " ", str(it.get("summary") or it.get("description") or it.get("content") or it.get("detail") or "")).strip()
        if not title and not desc:
            continue
        cleaned.append({
            "id": str(it.get("id") or f"art_{idx:02d}"),
            "source": str(it.get("source") or it.get("publisher") or "").strip(),
            "group": str(it.get("group") or it.get("category") or "").strip(),
            "title": title[:220],
            "summary": desc[:360],
        })
    return cleaned


def _clean_editorial_text(text: str) -> str:
    txt = re.sub(r"\s+", " ", (text or "")).strip()
    txt = re.sub(r"Thể\s+[Cc]ông\s*[-–]\s*Viettel", "Thể Công Viettel", txt)
    # Gỡ dấu chấm phân cách hàng nghìn (VD: 1.400 -> 1400), giữ nguyên ngày dd.mm.yyyy
    txt = re.sub(r"(?<!\d\.)\b(\d{1,3})\.(\d{3})\b(?!\.\d{2,4})", r"\1\2", txt)
    return txt


def _normalize_story_list(raw_items: Any, fallback_articles: List[Dict[str, str]]) -> List[Dict[str, str]]:
    out: List[Dict[str, str]] = []
    if isinstance(raw_items, list):
        for idx, it in enumerate(raw_items, 1):
            if not isinstance(it, dict):
                continue
            title = _clean_editorial_text(str(it.get("title") or ""))
            detail = _clean_editorial_text(str(it.get("detail") or it.get("summary") or it.get("script") or ""))
            if not title or not detail:
                continue
            out.append({
                "id": str(it.get("id") or f"art_{idx:02d}"),
                "group": _clean_editorial_text(str(it.get("group") or "Thể Thao Tổng Hợp")) or "Thể Thao Tổng Hợp",
                "title": title,
                "detail": detail,
            })
    if out:
        return out

    # Fallback sạch từ chính tin đầu vào (không hardcode dữ liệu mẫu ngày cũ)
    for idx, src in enumerate(fallback_articles, 1):
        title = _clean_editorial_text(src.get("title") or f"Tin thể thao #{idx}")
        detail = _clean_editorial_text(src.get("summary") or title)
        out.append({
            "id": src.get("id") or f"art_{idx:02d}",
            "group": src.get("group") or "Thể Thao Tổng Hợp",
            "title": title,
            "detail": detail,
        })
    return out


def load_raw_news(input_file: Optional[str] = None) -> Dict[str, Any]:
    """Đọc tệp tin tức thô từ WORK/temp_raw_news.json."""
    if input_file is None:
        input_file = paths.work_file("temp_raw_news.json")
    if not os.path.exists(input_file):
        raise FileNotFoundError(f"Không tìm thấy file tin tức: {input_file}. Hãy chạy m1_scraper.py trước!")
    with open(input_file, "r", encoding="utf-8") as f:
        return json.load(f)


def build_editorial_stories(
    raw_news: Dict[str, Any],
    current_date: str = "16.10.2026",
    use_llm: bool = True,
) -> List[Dict[str, str]]:
    """
    Biên tập các tin thể thao đắt giá nhất trong ngày thông qua `ai_router`
    (`Groq -> Mistral -> Cloudflare -> OpenRouter -> Gemini`).
    """
    articles = _extract_raw_articles(raw_news)
    if not articles:
        warn("m1b: Không có bài báo đầu vào trong raw_news.")
        return []

    if not use_llm:
        return _normalize_story_list([], articles)

    digest_payload = json.dumps(articles[:45], ensure_ascii=False)
    prompt = (
        f"Ngày bản tin: {current_date}.\n"
        f"Dưới đây là {len(articles[:45])} tin thô đã thu thập. Hãy chọn lọc, khử trùng lặp, "
        f"phân nhóm và biên tập thành JSON array các bản tin đạt chuẩn Điểm Đọc 16:9:\n{digest_payload}"
    )
    try:
        res = ai_router.generate_text_with_meta(
            prompt=prompt,
            system_prompt=_SYSTEM_EDITORIAL,
            temperature=0.25,
            max_tokens=4096,
            timeout=60,
        )
        parsed = ai_router.extract_json_block(res["text"])
        stories = _normalize_story_list(parsed, articles)
        ok(f"m1b LLM ({res['provider']} | {res['model']}): đã biên tập {len(stories)} bản tin.")
        return stories
    except Exception as exc:
        warn(f"m1b LLM lỗi ({str(exc)[:140]}), dùng fallback chuẩn hóa trực tiếp từ tin thô.")
        return _normalize_story_list([], articles)


def build_shorts_stories(
    raw_news: Dict[str, Any],
    current_date: str = "16.10.2026",
    editorial_stories: Optional[List[Dict[str, str]]] = None,
    use_llm: bool = True,
) -> List[Dict[str, str]]:
    """
    Chọn lọc 4-6 tin nóng nhất cho video Shorts 9:16 thông qua `ai_router`.
    Mỗi tin chỉ 1-2 câu ngắn gọn, đọc siêu nhanh (25-45 từ/tin).
    """
    source_items = editorial_stories if editorial_stories else _extract_raw_articles(raw_news)
    if not source_items:
        return []

    if not use_llm:
        return _normalize_story_list([], _extract_raw_articles(raw_news))[:6]

    compact = json.dumps(source_items[:25], ensure_ascii=False)
    prompt = (
        f"Ngày bản tin: {current_date}.\n"
        f"Chọn tối đa 6 tin nóng nhất và viết lại kịch bản 9:16 siêu gọn (25-45 từ/tin) dạng JSON array:\n{compact}"
    )
    try:
        res = ai_router.generate_text_with_meta(
            prompt=prompt,
            system_prompt=_SYSTEM_SHORTS,
            temperature=0.25,
            max_tokens=2048,
            timeout=45,
        )
        parsed = ai_router.extract_json_block(res["text"])
        shorts = _normalize_story_list(parsed, [])[:6]
        if shorts:
            ok(f"m1b Shorts LLM ({res['provider']} | {res['model']}): đã chọn {len(shorts)} tin ngắn.")
            return shorts
    except Exception as exc:
        warn(f"m1b Shorts LLM lỗi ({str(exc)[:140]}), rút gọn từ danh sách tin chính.")

    fallback: List[Dict[str, str]] = []
    for idx, it in enumerate(source_items[:6], 1):
        txt = _clean_editorial_text(str(it.get("detail") or it.get("summary") or it.get("title") or ""))
        first_two = ". ".join(re.split(r"(?<=[.!?])\s+", txt)[:2]).strip()
        fallback.append({
            "id": str(it.get("id") or f"art_{idx:02d}"),
            "group": str(it.get("group") or "Tin Nóng"),
            "title": _clean_editorial_text(str(it.get("title") or "")),
            "detail": first_two or txt,
        })
    return fallback


def generate_open_loop_intro(stories: List[Dict[str, str]], day_str: str) -> Dict[str, Any]:
    """Sinh câu mở đầu Open-Loop Hook (gieo tò mò, cấm lộ kết quả) thông qua `ai_router`."""
    titles = [f"- {s.get('title', '')}" for s in (stories or [])[:10] if s.get("title")]
    if not titles:
        return {"lead": f"Bản tin thể thao Điểm Đọc ngày {day_str} có những diễn biến đáng chú ý nào?", "bridge": "Hãy cùng điểm qua ngay sau đây.", "topics": []}
    prompt = f"Ngày {day_str}. Các tiêu đề tin nổi bật:\n" + "\n".join(titles)
    try:
        res = ai_router.generate_text_with_meta(
            prompt=prompt,
            system_prompt=_SYSTEM_INTRO,
            temperature=0.35,
            max_tokens=1536,
            timeout=45,
        )
        obj = ai_router.extract_json_block(res["text"])
        if isinstance(obj, dict) and obj.get("lead"):
            return {
                "lead": _clean_editorial_text(str(obj.get("lead"))),
                "bridge": _clean_editorial_text(str(obj.get("bridge") or "Chi tiết có trong bản tin ngay sau đây.")),
                "topics": [str(t).strip() for t in (obj.get("topics") or []) if str(t).strip()][:4],
                "provider": res["provider"],
                "model": res["model"],
            }
    except Exception as exc:
        warn(f"generate_open_loop_intro LLM fallback ({str(exc)[:100]}).")
    return {
        "lead": f"Những tâm điểm nào đang làm nóng làng thể thao trong ngày {day_str}?",
        "bridge": "Hãy cùng Điểm Đọc theo dõi toàn cảnh ngay sau đây.",
        "topics": [s.get("title", "")[:60] for s in stories[:3]],
    }


def format_thethao_txt(stories: List[Dict[str, str]]) -> str:
    """Định dạng bản thảo thethao.txt chuẩn cú pháp kiểm duyệt."""
    lines: List[str] = []
    for idx, s in enumerate(stories, 1):
        lines.append("---")
        lines.append(f"[TIN {idx:02d}] - Nhóm: {s['group']}")
        lines.append(f"ID: {s['id']}")
        lines.append(f"Tiêu đề: {s['title']}")
        lines.append(f"Chi tiết: {s['detail']}")
    lines.append("---")
    return "\n".join(lines)


def format_shorts_txt(shorts_stories: List[Dict[str, str]]) -> str:
    """Định dạng bản thảo shorts.txt chuẩn cho kịch bản video dọc 9:16."""
    lines: List[str] = []
    for idx, s in enumerate(shorts_stories, 1):
        lines.append("---")
        lines.append(f"[SHORT {idx:02d}] - Nhóm: {s['group']}")
        lines.append(f"ID: {s['id']}")
        lines.append(f"Tiêu đề: {s['title']}")
        lines.append(f"Lời bình: {s['detail']}")
    lines.append("---")
    return "\n".join(lines)


def generate_thethao_txt_file(day_str: str, output_path: Optional[str] = None) -> str:
    """Sinh file thethao.txt tại outputs/DD.MM.YYYY/thethao.txt."""
    if output_path is None:
        day_dir = paths.project_dir(day_str)
        output_path = os.path.join(day_dir, "thethao.txt")

    raw_news = load_raw_news()
    stories = build_editorial_stories(raw_news, current_date=day_str)
    content = format_thethao_txt(stories)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)

    return content


def generate_shorts_files(day_str: str, output_txt: Optional[str] = None, output_json: Optional[str] = None) -> Tuple[str, List[Dict[str, Any]]]:
    """Sinh các file shorts.txt và shorts.json cho định dạng video 9:16."""
    day_dir = paths.project_dir(day_str)
    if output_txt is None:
        output_txt = os.path.join(day_dir, "shorts.txt")
    if output_json is None:
        output_json = os.path.join(day_dir, "shorts.json")

    raw_news = load_raw_news()
    shorts_stories = build_shorts_stories(raw_news, current_date=day_str)
    txt_content = format_shorts_txt(shorts_stories)

    os.makedirs(os.path.dirname(output_txt), exist_ok=True)
    with open(output_txt, "w", encoding="utf-8") as f:
        f.write(txt_content)

    json_payload = []
    for idx, s in enumerate(shorts_stories, 1):
        json_payload.append({
            "short_id": idx,
            "id": s["id"],
            "group": s["group"],
            "title": s["title"],
            "script": s["detail"]
        })

    with open(output_json, "w", encoding="utf-8") as f:
        json.dump(json_payload, f, ensure_ascii=False, indent=2)

    return txt_content, json_payload


def main() -> None:
    parser = argparse.ArgumentParser(description="m1b — Biên tập thethao.txt & shorts.txt/json chuẩn LLM Writer")
    parser.add_argument("--day", type=str, default=None, help="Tên ngày (DD.MM.YYYY)")
    parser.add_argument("--input", type=str, default=None, help="File temp_raw_news.json")
    parser.add_argument("--out", type=str, default=None, help="File xuất thethao.txt")

    args = parser.parse_args()
    day_str = args.day or paths.get_today_dir_name()
    day_dir = paths.project_dir(day_str)
    out_path = args.out or os.path.join(day_dir, "thethao.txt")

    banner("M1B — BIÊN TẬP BẢN THẢO THỂ THAO (16:9 & 9:16)", f"Ngày {day_str}")
    step("1. Biên tập các tin thể thao chuyên sâu cho video 16:9 (thethao.txt)...")
    generate_thethao_txt_file(day_str, out_path)
    ok(f"Đã xuất bản thảo 16:9: {paths.rel_to_root(out_path)}")

    step("2. Biên tập 6 tin nóng cho video ngắn 9:16 (shorts.txt & shorts.json)...")
    generate_shorts_files(day_str)
    ok(f"Đã xuất kịch bản 9:16: {paths.rel_to_root(os.path.join(day_dir, 'shorts.txt'))} và shorts.json")


if __name__ == "__main__":
    main()
