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

DEFAULT_INTRO_BRIDGE = "Ngay sau đây, mời quý vị cùng đến với thông tin chi tiết từng diễn biến đáng chú ý."
DEFAULT_INTRO_PRE_BRIDGE_PAUSE_SEC = 0.35
DEFAULT_INTRO_POST_PAUSE_SEC = 0.75

_SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!?])(?<!\.\.\.)['\")\]»”’]*\s+")
_BRIDGE_CUE_MARKERS = (
    "ngay sau đây",
    "chi tiết từng",
    "chi tiết ngay sau đây",
    "mời quý vị cùng đến",
    "mời quý vị đến với",
    "cùng điểm qua ngay",
    "cùng bắt đầu ngay",
    "bắt đầu ngay sau đây",
)


def has_intro_bridge_sentence(text: str) -> bool:
    """Kiểm tra câu cuối của Intro đã có câu dẫn liên kết sang phần tin chi tiết hay chưa."""
    clean = (text or "").strip()
    if not clean:
        return False
    sents = [s.strip() for s in _SENTENCE_SPLIT_RE.split(clean) if s.strip()]
    if len(sents) < 2:
        return False
    last_sent = sents[-1].lower()
    return any(marker in last_sent for marker in _BRIDGE_CUE_MARKERS)


def clamp_intro_pause_sec(val: Any, default_sec: float = DEFAULT_INTRO_POST_PAUSE_SEC) -> float:
    """Giới hạn khoảng nghỉ sau Intro trong ngưỡng mượt [0.5s, 1.0s] (trừ khi tắt hẳn = 0)."""
    try:
        num = float(val)
    except (TypeError, ValueError):
        return default_sec
    if num <= 0.0:
        return 0.0
    return round(min(1.0, max(0.5, num)), 3)


def ensure_intro_bridge(intro: Dict[str, Any]) -> Dict[str, Any]:
    """
    Chuẩn hóa `intro_hook.json` (Video dài 16:9):
      - Bổ sung câu dẫn liên kết vào cuối `summary` & `voice_segments` nếu chưa có.
      - Gắn `post_pause_sec` mặc định 0.75s (nằm giữa 0.5–1.0s) để ngắt nhịp trước Tin 01.
    """
    if not isinstance(intro, dict):
        return intro
    out = copy.deepcopy(intro)

    if not out.get("disable_auto_bridge"):
        bridge_text = str(out.get("transition_text") or DEFAULT_INTRO_BRIDGE).strip()
        if bridge_text and bridge_text[-1] not in ".!?":
            bridge_text += "."

        summary = str(out.get("summary") or "").strip()
        if summary and not has_intro_bridge_sentence(summary):
            if summary[-1] not in ".!?":
                summary += "."
            out["summary"] = f"{summary} {bridge_text}"
        elif not summary and bridge_text:
            out["summary"] = bridge_text

        segs_key = "voice_segments" if "voice_segments" in out else ("segments" if "segments" in out else None)
        if segs_key and isinstance(out.get(segs_key), list) and out[segs_key]:
            segs: List[Dict[str, Any]] = out[segs_key]
            last_seg_text = str(segs[-1].get("text") or "").strip()
            if not has_intro_bridge_sentence(last_seg_text):
                prev_vp = segs[-1].get("voice_preset") or segs[-1].get("voice") or "primary"
                next_vp = "secondary" if prev_vp == "primary" else "primary"
                segs.append({
                    "voice_preset": next_vp,
                    "text": bridge_text,
                    "pre_pause_sec": float(out.get("pre_bridge_pause_sec", DEFAULT_INTRO_PRE_BRIDGE_PAUSE_SEC)),
                })

    if "post_pause_sec" in out:
        out["post_pause_sec"] = clamp_intro_pause_sec(out["post_pause_sec"])
    else:
        out["post_pause_sec"] = DEFAULT_INTRO_POST_PAUSE_SEC

    return out
