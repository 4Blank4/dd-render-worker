#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
core/qa_precheck.py — Bộ Kiểm Duyệt Tự Động Trước Khi Render (Auto-QA Gate)
==========================================================================
Quét nhanh (< 2 giây) toàn bộ dữ liệu ngày `outputs/<DD.MM.YYYY>/` trước khi chạy TTS/Render:
  1. Kiểm tra ngôn từ máy móc / hậu trường bị cấm (AGENTS.md 5.1) trong kịch bản, thumbnail & mota.txt.
  2. Kiểm tra chuẩn số tiếng Việt (không dùng dấu chấm phân cách hàng nghìn kiểu 1.400).
  3. Kiểm tra toàn bộ ảnh trong image_plan.json: tồn tại, kích thước HD (>= 800x450, W/H >= 1.18), chống trùng hash cùng cảnh.
  4. Kiểm tra độ dài từng dòng tiêu đề trên thumbnails_plan.json (<= 21 ký tự/dòng chống tràn) & tiêu đề SEO <= 100 ký tự.
"""

from __future__ import annotations

import os
import sys

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

import argparse
import json
import re
from pathlib import Path
from typing import Any, Dict, List, Tuple

from PIL import Image

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(_HERE)
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

from diemdoc import ai_router
from diemdoc.intro_bridge import validate_open_loop_intro
from diemdoc.log import banner, log, ok, warn
from diemdoc.weekly_coverage import audit_weekly_local_coverage, resolve_weekly_dates

ROOT = Path(_ROOT)

BANNED_PUBLIC_RE = re.compile(
    r"(?:giọng\s+đọc|giọng\s+(?:nam|nữ)|cảnh\s+quay|khung\s+hình|hiệu\s+ứng\s+(?:hình\s+ảnh|hiển\s+thị)"
    r"|thời\s+gian\s+tạo\s+video|thước\s+phim\s+phân\s+tích|minh\s+quân\s+pro|ngọc\s+huyền"
    r"|\[(?:nam|nữ|nu|tin\s*\d+)\]"
    r"|\((?:mẫu\s*\d+|mau\s*\d+)\)"
    r"|từ\s+12\s*(?:giờ|h)(?:\s*trưa)?)",
    flags=re.IGNORECASE,
)

# Số kiểu 1.400, 32.000 (tránh bắt nhầm ngày dd.mm.yyyy)
BAD_THOUSANDS_RE = re.compile(r"(?<!\d\.)\b\d{1,3}\.\d{3}\b(?!\.\d{2,4})")
MAX_CLAUSE_WORDS_NO_PAUSE = 28
MAX_SENTENCE_WORDS_PACING = 48
_SENT_SPLIT_PACING_RE = re.compile(r"(?<=[.!?])(?<!\.\.\.)['\")\]»”’]*\s+")
_CLAUSE_PUNCT_RE = re.compile(r"[,;:\u2014]+")


def validate_tts_pacing(text: str) -> List[str]:
    """
    Kiểm tra nhịp ngắt câu & dấu phẩy để tránh ViTTS tự khựng giữa từ ghép (AGENTS.md 5.1):
      - Cảnh báo nếu một câu quá dài (> 48 từ) mà không tách câu.
      - Cảnh báo nếu một vế không có dấu phẩy/chấm phẩy (>, 28 từ liên tục).
    """
    issues: List[str] = []
    clean = (text or "").strip()
    if not clean:
        return issues
    for idx, sent in enumerate(_SENT_SPLIT_PACING_RE.split(clean), 1):
        sent = sent.strip()
        if not sent:
            continue
        w_cnt = len(sent.split())
        if w_cnt > MAX_SENTENCE_WORDS_PACING:
            issues.append(
                f"câu {idx} dài {w_cnt} từ (>{MAX_SENTENCE_WORDS_PACING}), nên chèn dấu phẩy hoặc tách 2 câu ngắn"
            )
        for clause in _CLAUSE_PUNCT_RE.split(sent):
            cl = clause.strip()
            if cl and len(cl.split()) > MAX_CLAUSE_WORDS_NO_PAUSE:
                issues.append(
                    f"câu {idx} có vế liền {len(cl.split())} từ chưa có dấu phẩy (>{MAX_CLAUSE_WORDS_NO_PAUSE}): '{cl[:45]}...'"
                )
                break
    return issues


def _ahash(img: Image.Image) -> int:
    g = img.convert("L").resize((8, 8), Image.Resampling.LANCZOS)
    px = list(g.tobytes())
    avg = sum(px) / len(px)
    bits = 0
    for i, v in enumerate(px):
        if v >= avg:
            bits |= 1 << i
    return bits


def _hamming(a: int, b: int) -> int:
    return (a ^ b).bit_count()


def _strip_html(s: str) -> str:
    return re.sub(r"<[^>]+>", "", s or "").strip()


WEEK_RANGE_TOKEN_RE = re.compile(r"\b(\d{1,2})\s*[–\-]\s*(\d{1,2})\s*[/.]\s*(\d{1,2})\b")


def _check_wrong_week_range(txt: str, w_info: Dict[str, Any]) -> Optional[str]:
    """Bắt lỗi ghi khoảng tuần sai (ví dụ 18–23/11 hoặc 18–22/11 thay vì 16–22/11 Thứ Hai -> Chủ Nhật)."""
    mon = w_info["monday_date"]
    sun = w_info["sunday_date"]
    upd = w_info["update_date"]
    valid_months = {mon.month, sun.month, upd.month}
    for m in WEEK_RANGE_TOKEN_RE.finditer(txt or ""):
        ds, de, mo = int(m.group(1)), int(m.group(2)), int(m.group(3))
        if mo not in valid_months:
            continue
        # Sai 1: gộp ngày cập nhật (VD 23) làm cuối khoảng tuần (16–23/11, 17–23/11, 18–23/11)
        if de == upd.day and ds < upd.day and ds >= (upd.day - 10):
            return m.group(0)
        # Sai 2: bắt đầu từ Thứ Ba..Thứ Bảy tuần trước thay vì Thứ Hai (VD 17–22/11, 18–22/11)
        if de == sun.day and mon.month == sun.month and mon.day < ds < sun.day:
            return m.group(0)
    return None


def run_qa(day_str: str, run_vision: bool = False) -> Tuple[int, int]:
    day_dir = ROOT / "outputs" / day_str
    if not day_dir.exists():
        print(f"[FAIL] Không tìm thấy thư mục: {day_dir}")
        return 1, 0

    banner(f"AUTO-QA PRECHECK — NGÀY {day_str}")
    errors = 0
    warnings = 0

    is_weekly = os.path.basename(day_str.rstrip("/")).lower().startswith("weekly-")
    w_info = resolve_weekly_dates(day_str) if is_weekly else None
    if is_weekly:
        cov = audit_weekly_local_coverage(day_str, ROOT / "outputs")
        ok(
            f"Khung tuần chuẩn: {cov['week_range_slash']} "
            f"(00:01 {cov['monday_date'].strftime('%d/%m')} -> 23:59 {cov['sunday_date'].strftime('%d/%m')}) "
            f"| Ngày cập nhật: {cov['update_str_slash']} | Date-chip: {cov['date_chip']}"
        )
        if cov["internet_fetch_windows"]:
            wins = "; ".join(f"{w['from']} -> {w['to']}" for w in cov["internet_fetch_windows"])
            log(f"Độ phủ bản tin ngày local còn thiếu khoảng: {wins} (cần cào/bổ sung Internet khi tổng hợp mới)")
        else:
            ok("Độ phủ bản tin ngày local: Đầy đủ 7/7 ngày (Thứ Hai -> Chủ Nhật).")

    # 1. Kiểm tra văn bản kịch bản (intro_hook.json + thethao.json)
    for fname in ("intro_hook.json", "thethao.json"):
        p = day_dir / fname
        if not p.exists():
            continue
        data = json.loads(p.read_text(encoding="utf-8"))
        entries = data if isinstance(data, list) else [data]
        for idx, item in enumerate(entries, 1):
            label = f"{fname}#{item.get('id', idx)}"
            for field in ("title", "summary"):
                txt = str(item.get(field) or "")
                m_bad = BANNED_PUBLIC_RE.search(txt)
                if m_bad:
                    print(f"[FAIL] {label}.{field} chứa cụm từ máy móc/cấm: '{m_bad.group(0)}'")
                    errors += 1
                m_num = BAD_THOUSANDS_RE.search(txt)
                if m_num:
                    print(f"[WARN] {label}.{field} có dấu chấm hàng nghìn (ViTTS dễ đọc nhầm): '{m_num.group(0)}'")
                    warnings += 1
                if w_info:
                    bad_wk = _check_wrong_week_range(txt, w_info)
                    if bad_wk:
                        print(f"[FAIL] {label}.{field} ghi sai khoảng tuần '{bad_wk}' (phải là {w_info['week_range_slash']})")
                        errors += 1
            if fname == "intro_hook.json" and ("intro_mode" in item or item.get("open_loop")):
                for iss in validate_open_loop_intro(item):
                    print(f"[WARN] {label} (Open-Loop Hook): {iss}")
                    warnings += 1
            sum_txt = str(item.get("summary") or "")
            for p_iss in validate_tts_pacing(sum_txt):
                print(f"[WARN] {label}.summary (Nhịp ngắt TTS): {p_iss}")
                warnings += 1

    # 2. Kiểm tra ảnh trong image_plan.json
    plan_p = day_dir / "image_plan.json"
    img_dir = day_dir / "images"
    if plan_p.exists():
        records = json.loads(plan_p.read_text(encoding="utf-8")).get("records", [])
        scene_hashes: Dict[int, List[Tuple[str, int]]] = {}
        missing_cnt = 0
        lowres_cnt = 0
        dup_cnt = 0
        for rec in records:
            fn = rec.get("file_name", "")
            sc_id = int(rec.get("scene_id", 0))
            fp = img_dir / fn
            if not fp.exists():
                print(f"[FAIL] Thiếu file ảnh: {fn} (scene {sc_id})")
                missing_cnt += 1
                errors += 1
                continue
            with Image.open(fp) as im:
                w, h = im.size
                ratio = w / max(1, h)
                if w < 800 or h < 450 or ratio < 1.15:
                    print(f"[WARN] Ảnh dưới chuẩn HD ngang: {fn} ({w}x{h}, r={ratio:.2f})")
                    lowres_cnt += 1
                    warnings += 1
                hv = _ahash(im)
                prev_list = scene_hashes.setdefault(sc_id, [])
                if prev_list and _hamming(hv, prev_list[-1][1]) <= 4:
                    print(f"[FAIL] Ảnh trùng lặp liên tiếp (Adjacent Duplicate) trong Scene {sc_id:02d}: {fn} == {prev_list[-1][0]}")
                    errors += 1
                    dup_cnt += 1
                else:
                    for prev_fn, prev_h in prev_list[:-1]:
                        if _hamming(hv, prev_h) <= 4:
                            dup_cnt += 1
                            break
                prev_list.append((fn, hv))
        ok(f"Ảnh image_plan.json: {len(records)} ảnh | thiếu={missing_cnt} | thấp={lowres_cnt} | xen kẽ hợp lệ={dup_cnt}")

    # 3. Kiểm tra thumbnails_plan.json
    tp = day_dir / "thumbnails_plan.json"
    if tp.exists():
        t_items = json.loads(tp.read_text(encoding="utf-8"))
        for it in t_items:
            suf = it.get("suffix", "?")
            for fld in ("badge", "kicker", "headline", "subtitle"):
                raw = str(it.get(fld) or "")
                plain = _strip_html(raw)
                m_bad = BANNED_PUBLIC_RE.search(plain)
                if m_bad:
                    print(f"[FAIL] Thumbnail {suf}.{fld} chứa cụm từ cấm: '{m_bad.group(0)}'")
                    errors += 1
            hl_lines = [_strip_html(seg) for seg in str(it.get("headline") or "").split("<br>")]
            for li, ln in enumerate(hl_lines, 1):
                if len(ln) > 21:
                    print(f"[WARN] Thumbnail {suf} dòng {li} dài {len(ln)} ký tự (>21, dễ tràn dòng): '{ln}'")
                    warnings += 1
        ok(f"Đã kiểm tra {len(t_items)} cấu hình thumbnail 16:9.")

    # 4. Kiểm tra mota.txt & shorts/*_mota.txt
    mota_files: List[Path] = []
    if (day_dir / "mota.txt").exists():
        mota_files.append(day_dir / "mota.txt")
    if (day_dir / "shorts").exists():
        mota_files.extend(sorted((day_dir / "shorts").glob("*_mota.txt")))

    for mf in mota_files:
        txt = mf.read_text(encoding="utf-8")
        m_bad = BANNED_PUBLIC_RE.search(txt)
        if m_bad:
            print(f"[FAIL] {mf.name} chứa cụm từ máy móc/cấm: '{m_bad.group(0)}'")
            errors += 1
        if w_info:
            bad_wk = _check_wrong_week_range(txt, w_info)
            if bad_wk:
                print(f"[FAIL] {mf.name} ghi sai khoảng tuần '{bad_wk}' (phải là {w_info['week_range_slash']}, cập nhật {w_info['update_str_slash']})")
                errors += 1
        for line in txt.splitlines():
            if line.startswith("Option "):
                title_part = line.split(":", 1)[1].strip()
                if len(title_part) > 100:
                    print(f"[FAIL] {mf.name} tiêu đề vượt 100 ký tự ({len(title_part)}): {title_part}")
                    errors += 1
                if is_weekly:
                    has_brand = bool(
                        re.match(r"^Thể\s+thao\s+tuần\s+qua\s*\|", title_part, re.IGNORECASE)
                        or re.search(r"\|\s*Điểm\s*Đọc(?:\s+Tuần)?\s*$", title_part)
                    )
                    if not has_brand:
                        print(f"[WARN] {mf.name} tiêu đề tuần chưa có tiền tố 'Thể thao tuần qua | ...': {title_part}")
                        warnings += 1
                elif not re.search(r"\|\s*Điểm\s*Đọc(?:\s+Tuần|\s+\d{1,2}/\d{1,2})?\s*$", title_part):
                    print(f"[WARN] {mf.name} tiêu đề chưa có hậu tố chuẩn '| Điểm Đọc ...': {title_part}")
                    warnings += 1
        if mf.name.endswith("_mota.txt"):
            for req_sec in ("[1. YOUTUBE SHORTS", "[2. FACEBOOK REELS", "[3. TIKTOK"):
                if req_sec not in txt:
                    print(f"[WARN] {mf.name} thiếu khối mô tả đa nền tảng '{req_sec}'")
                    warnings += 1
        ok(f"Đã kiểm tra mô tả SEO: {mf.name}")

    if run_vision:
        qa_dir = day_dir / "qa"
        sheets: List[Path] = []
        if qa_dir.exists():
            for pat in ("thumbnails_preview_*.jpg", "contact_overview.jpg", "contact_scene_*.jpg"):
                for p in sorted(qa_dir.glob(pat)):
                    if p not in sheets:
                        sheets.append(p)
        selected_sheets = sheets[:3]
        if not selected_sheets:
            log("[VISION-QA] Không tìm thấy Contact Sheet nào trong qa/ để chấm.")
        else:
            for sp in selected_sheets:
                try:
                    vres = ai_router.analyze_vision_with_meta(
                        prompt=(
                            "Kiểm tra nhanh bảng Contact Sheet này: chữ có rõ ràng và không bị đè/cắt khung không, "
                            "ảnh có watermark báo/stock hay lỗi cắt mặt không? "
                            "Trả lời ĐÚNG 1 CÂU DUY NHẤT BẰNG TIẾNG VIỆT (tối đa 30 từ, không xuống dòng, không liệt kê), "
                            "nếu có lỗi nghiêm trọng mới mở đầu bằng 'CẢNH BÁO:'."
                        ),
                        image_paths=[sp],
                        temperature=0.1,
                        max_tokens=600,
                        timeout=45,
                    )
                    reply = vres["text"].strip()
                    tag = f"[VISION-QA | {vres['provider']} | {vres['model']}] {sp.name}"
                    if reply.upper().startswith("CẢNH BÁO"):
                        warn(f"{tag} -> {reply}")
                        warnings += 1
                    else:
                        ok(f"{tag} -> {reply}")
                except Exception as exc:
                    warn(f"[VISION-QA] Lỗi kiểm tra {sp.name}: {str(exc)[:140]}")
                    warnings += 1

    print("-" * 70)
    if errors == 0:
        ok(f"AUTO-QA HOÀN TẤT: 0 lỗi nghiêm trọng | {warnings} cảnh báo nhẹ.")
    else:
        warn(f"AUTO-QA PHÁT HIỆN: {errors} lỗi nghiêm trọng | {warnings} cảnh báo.")
    return errors, warnings


def main() -> None:
    parser = argparse.ArgumentParser(description="Chạy Auto-QA Precheck cho dữ liệu bản tin ngày")
    parser.add_argument("--day", required=True, help="Ngày định dạng DD.MM.YYYY (VD: 19.11.2026)")
    parser.add_argument("--vision", action="store_true", help="Chạy kiểm duyệt Contact Sheet trong qa/ qua ai_router")
    args = parser.parse_args()
    errs, _ = run_qa(args.day, run_vision=args.vision)
    sys.exit(1 if errs > 0 else 0)


if __name__ == "__main__":
    main()
