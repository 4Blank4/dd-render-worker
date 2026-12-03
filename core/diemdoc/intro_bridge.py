# -*- coding: utf-8 -*-
"""
intro_bridge.py — Chuẩn hóa câu dẫn liên kết & khoảng nghỉ chuyển tiếp sau Intro
================================================================================
Đảm bảo giữa phần mở đầu (Intro) và nội dung chi tiết các bản tin luôn có:
  1. Một câu dẫn liên kết tự nhiên (giọng báo chí, không máy móc) nếu kịch bản chưa có sẵn.
  2. Khoảng nghỉ nhịp thở 0.5–1.0s (mặc định 0.75s) trước khi bước vào bản tin đầu tiên,
     áp dụng đồng bộ cho cả Video dài 16:9 (`intro_hook.json`) và Short Tin Nhanh 9:16 (`digest_specs.json`).
"""

from __future__ import annotations

import copy
import os
import re
import sys
from typing import Any, Dict, List

sys.dont_write_bytecode = True

DEFAULT_INTRO_BRIDGE = "Chuyện gì đã thực sự diễn ra, mời quý vị cùng đi ngay vào từng diễn biến chi tiết."
DEFAULT_INTRO_PRE_BRIDGE_PAUSE_SEC = 0.35
DEFAULT_INTRO_POST_PAUSE_SEC = 0.75
ALTERNATING_INTRO_MODES = ("shutter_trailer", "coverflow_3d")


def pick_daily_intro_mode(day_str: str | None = None) -> str:
    """
    Chọn luân phiên 1 trong 2 phương án Intro điện ảnh cho bản tin ngày (`shutter_trailer` hoặc `coverflow_3d`).
    Khớp xác định theo ngày (DD chẵn -> `shutter_trailer`, DD lẻ -> `coverflow_3d`).
    """
    raw = str(day_str or "").strip()
    m = re.search(r"\b(\d{1,2})[./-](\d{1,2})\b", raw)
    if m:
        day_num = int(m.group(1))
        return ALTERNATING_INTRO_MODES[day_num % 2]
    return ALTERNATING_INTRO_MODES[0]

_SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!?])(?<!\.\.\.)['\")\]»”’]*\s+")
_BRIDGE_CUE_MARKERS = (
    "ngay sau đây",
    "chi tiết từng",
    "từng diễn biến chi tiết",
    "đi ngay vào từng diễn biến",
    "đi vào chi tiết",
    "chi tiết ngay sau đây",
    "mời quý vị cùng đến",
    "mời quý vị đến với",
    "mời quý vị cùng đi",
    "cùng điểm qua ngay",
    "cùng bắt đầu ngay",
    "bắt đầu ngay sau đây",
    "sẽ có ngay sau đây",
)

# Phát hiện tỷ số lộ kết quả trực tiếp trong lời thoại Mở đầu (VD: 0-5, 4-2, 3-1, 86-64)
_SPOILER_SCORE_RE = re.compile(r"\b\d{1,3}\s*-\s*\d{1,3}\b")
# Phát hiện câu chào máy móc dài dòng đầu Intro (khuyến nghị vào thẳng nút thắt sự kiện)
_LEGACY_GREETING_RE = re.compile(r"^\s*chào\s+mừng\s+quý\s+vị\s+đến\s+với", flags=re.IGNORECASE)


def is_bridge_sentence(text: str) -> bool:
    """Kiểm tra văn bản (kể cả 1 câu đơn) có phải câu dẫn liên kết chuyển tiếp sau Intro không."""
    clean = (text or "").strip().lower()
    if not clean:
        return False
    norm_clean = clean.rstrip(".!?…\"'”) ")
    norm_default = DEFAULT_INTRO_BRIDGE.strip().lower().rstrip(".!?…\"'”) ")
    if norm_clean == norm_default:
        return True
    return any(marker in clean for marker in _BRIDGE_CUE_MARKERS)


def has_intro_bridge_sentence(text: str, allow_single_sentence: bool = False) -> bool:
    """Kiểm tra câu cuối của Intro đã có câu dẫn liên kết sang phần tin chi tiết hay chưa."""
    clean = (text or "").strip()
    if not clean:
        return False
    sents = [s.strip() for s in _SENTENCE_SPLIT_RE.split(clean) if s.strip()]
    if not sents:
        return False
    if len(sents) < 2 and not allow_single_sentence:
        return False
    return is_bridge_sentence(sents[-1])


def clamp_intro_pause_sec(val: Any, default_sec: float = DEFAULT_INTRO_POST_PAUSE_SEC) -> float:
    """Giới hạn khoảng nghỉ sau Intro trong ngưỡng mượt [0.5s, 1.0s] (trừ khi tắt hẳn = 0)."""
    try:
        num = float(val)
    except (TypeError, ValueError):
        return default_sec
    if num <= 0.0:
        return 0.0
    return round(min(1.0, max(0.5, num)), 3)


def ensure_intro_bridge(intro: Dict[str, Any], day_str: str | None = None) -> Dict[str, Any]:
    """
    Chuẩn hóa `intro_hook.json` (Video dài 16:9):
      - Bảo đảm có đúng 1 câu dẫn liên kết cuối `summary` & `voice_segments` do 1 giọng duy nhất đọc (idempotent 100%).
      - Tự động khử trùng lặp nếu dữ liệu đầu vào lỡ bị lặp 2 câu dẫn liên tiếp.
      - Gắn `post_pause_sec` mặc định 0.75s (nằm giữa 0.5–1.0s) để ngắt nhịp trước Tin 01.
      - Nếu chưa chỉ định `intro_mode` (hoặc đặt `"auto"`), tự chọn 1 trong 2 kiểu (`shutter_trailer` hoặc `coverflow_3d`).
    """
    if not isinstance(intro, dict):
        return intro
    out = copy.deepcopy(intro)

    if not out.get("disable_auto_bridge"):
        bridge_text = str(out.get("transition_text") or DEFAULT_INTRO_BRIDGE).strip()
        if bridge_text and bridge_text[-1] not in ".!?":
            bridge_text += "."

        summary = str(out.get("summary") or "").strip()
        if summary and not has_intro_bridge_sentence(summary, allow_single_sentence=False):
            if summary[-1] not in ".!?":
                summary += "."
            out["summary"] = f"{summary} {bridge_text}"
        elif not summary and bridge_text:
            out["summary"] = bridge_text

        segs_key = "voice_segments" if "voice_segments" in out else ("segments" if "segments" in out else None)
        if segs_key and isinstance(out.get(segs_key), list) and out[segs_key]:
            segs: List[Dict[str, Any]] = out[segs_key]
            # Khử trùng lặp phòng vệ: nếu 2 segment cuối đều là câu dẫn thì giữ 1 giọng duy nhất
            while (
                len(segs) >= 2
                and (segs[-1].get("is_bridge") or is_bridge_sentence(str(segs[-1].get("text") or "")))
                and (segs[-2].get("is_bridge") or is_bridge_sentence(str(segs[-2].get("text") or "")))
            ):
                segs.pop()

            last_seg_text = str(segs[-1].get("text") or "").strip()
            if segs[-1].get("is_bridge") or has_intro_bridge_sentence(last_seg_text, allow_single_sentence=True):
                segs[-1]["is_bridge"] = True
            else:
                prev_vp = segs[-1].get("voice_preset") or segs[-1].get("voice") or "primary"
                next_vp = "secondary" if prev_vp == "primary" else "primary"
                segs.append({
                    "voice_preset": next_vp,
                    "text": bridge_text,
                    "pre_pause_sec": float(out.get("pre_bridge_pause_sec", DEFAULT_INTRO_PRE_BRIDGE_PAUSE_SEC)),
                    "is_bridge": True,
                })

    if "post_pause_sec" in out:
        out["post_pause_sec"] = clamp_intro_pause_sec(out["post_pause_sec"])
    else:
        out["post_pause_sec"] = DEFAULT_INTRO_POST_PAUSE_SEC

    cur_mode = str(out.get("intro_mode") or "").strip().lower()
    if not cur_mode or cur_mode == "auto":
        out["intro_mode"] = pick_daily_intro_mode(day_str or out.get("group") or out.get("day"))
    return out


def validate_open_loop_intro(intro: Dict[str, Any]) -> List[str]:
    """
    Kiểm tra quy chuẩn Thoại Mở Đầu Open-Loop Hook (22–28s, ~60–115 từ, cấm lộ tỷ số):
    Trả về danh sách cảnh báo nếu Intro phạm lối mòn cũ (dài lê thê hoặc lộ tỷ số trận đấu).
    Bỏ qua nếu intro đánh dấu `intro_mode == "legacy"` hoặc `allow_intro_spoilers == True`.
    """
    issues: List[str] = []
    if not isinstance(intro, dict):
        return issues
    if intro.get("intro_mode") == "legacy" or intro.get("allow_intro_spoilers"):
        return issues

    summary = str(intro.get("summary") or "").strip()
    if not summary:
        return issues

    words = summary.split()
    if len(words) > 125:
        issues.append(
            f"Intro quá dài ({len(words)} từ > 125 từ). Chuẩn Open-Loop Hook cần cô đọng 65–105 từ (~22–28s) để giữ chân khán giả."
        )

    scores = _SPOILER_SCORE_RE.findall(summary)
    if scores:
        issues.append(
            f"Intro làm lộ tỷ số trực tiếp ({', '.join(scores[:3])}). Chuẩn Open-Loop Hook yêu cầu giấu tỷ số/kết quả để kéo người xem vào chi tiết."
        )

    if _LEGACY_GREETING_RE.search(summary):
        issues.append(
            "Intro mở đầu bằng câu 'Chào mừng quý vị đến với...' lối mòn. Khuyến nghị vào thẳng biến cố/nút thắt sự kiện ngay câu 1."
        )

    return issues
