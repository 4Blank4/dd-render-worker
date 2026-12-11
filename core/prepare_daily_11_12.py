# -*- coding: utf-8 -*-
"""
prepare_daily_11_12.py — Thu thập ảnh sạch HD không logo/watermark, xuất kịch bản chuẩn hóa
(Intro Shutter Trailer + Open-Loop Hook) và Contact Sheet QA cho bản tin ngày 11.12.2026.
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(ROOT / "core") not in sys.path:
    sys.path.insert(0, str(ROOT / "core"))

from PIL import Image, ImageOps
from core.diemdoc import paths
from core.diemdoc.image_curator import trim_edge_margins
import daily_11_12_data as d11
import prepare_daily_22_11 as p22

DAY_STR = "11.12.2026"
OUT_DIR = ROOT / "outputs" / DAY_STR

# Cắt nhẹ mép dưới nếu phát hiện logo báo góc dưới sau khi kiểm tra Contact Sheet
TRIM_BOTTOM_FILES: dict[str, float] = {
    "Tin_17_1.jpg": 0.09,
    "Tin_17_2.jpg": 0.09,
    "Tin_17_3.jpg": 0.09,
    "Tin_17_4.jpg": 0.09,
    "Tin_17_5.jpg": 0.09,
    "Tin_19_1.jpg": 0.09,
    "Tin_25_1.jpg": 0.09,
    "Tin_25_2.jpg": 0.09,
    "Tin_25_3.jpg": 0.09,
    "Tin_25_4.jpg": 0.09,
    "Tin_27_1.jpg": 0.09,
}

# Áp dụng Memorial Grayscale nếu có tin tưởng niệm riêng
GRAYSCALE_SCENES: set[int] = set()


def main() -> None:
    p22.DAY_STR = DAY_STR
    p22.OUT_DIR = OUT_DIR
    p22.IMG_DIR = OUT_DIR / "images"
    p22.QA_DIR = OUT_DIR / "qa"
    p22.CACHE_DIR = Path(paths.WORK) / "img_cache_11_12"
    p22.data_22_11 = d11

    p22.main()

    # Bảo đảm cờ intro_mode='shutter_trailer' và open_loop=True trong intro_hook.json
    intro_p = OUT_DIR / "intro_hook.json"
    if intro_p.exists():
        intro_d = json.loads(intro_p.read_text(encoding="utf-8"))
        intro_d["intro_mode"] = d11.INTRO_DATA.get("intro_mode", "shutter_trailer")
        intro_d["open_loop"] = bool(d11.INTRO_DATA.get("open_loop", True))
        intro_p.write_text(json.dumps(intro_d, ensure_ascii=False, indent=2), encoding="utf-8")

    img_dir = OUT_DIR / "images"
    qa_dir = OUT_DIR / "qa"
    plan_p = OUT_DIR / "image_plan.json"
    plan_data = json.loads(plan_p.read_text(encoding="utf-8"))
    records = plan_data.get("records", [])
    updated_sids: set[int] = set()

    for rec in records:
        sid = int(rec["scene_id"])
        fn = rec["file_name"]
        fp = img_dir / fn
        if not fp.exists():
            continue

        changed = False
        frac = TRIM_BOTTOM_FILES.get(fn)
        with Image.open(fp) as im:
            cur = im.convert("RGB")
            if frac:
                cur = trim_edge_margins(cur, top_frac=0.0, bottom_frac=frac)
                print(f"[trim] Đã cắt mép dưới {int(frac * 100)}%: {fn}", flush=True)
                changed = True
            if sid in GRAYSCALE_SCENES:
                cur = ImageOps.grayscale(cur).convert("RGB")
                changed = True
            if changed:
                cur.save(fp, format="JPEG", quality=95, optimize=True)
                rec["dimensions"] = f"{cur.width}x{cur.height} r={cur.width / cur.height:.2f}"
                updated_sids.add(sid)

    if updated_sids:
        plan_p.write_text(json.dumps(plan_data, ensure_ascii=False, indent=2), encoding="utf-8")
        all_specs = {int(sp["id"]): sp for sp in [d11.INTRO_DATA] + list(d11.NEWS_SPECS)}
        by_scene: dict[int, list] = {}
        for r in records:
            by_scene.setdefault(int(r["scene_id"]), []).append(r)
        overview_records = []
        for sid, recs in sorted(by_scene.items()):
            overview_records.extend(recs[:2])
            if sid in updated_sids:
                sp = all_specs[sid]
                is_intro = sid == 0
                vp = sp.get("voice_preset") or ("mixed" if is_intro else ("primary" if sid % 2 == 1 else "secondary"))
                vname, _ = p22.VOICE_INFO.get(vp, ("Minh Quân Pro", "male"))
                sheet_name = "contact_scene_00_intro.jpg" if is_intro else f"contact_scene_{sid:02d}.jpg"
                sheet_title = sp.get("group") or "MỞ ĐẦU BẢN TIN" if is_intro else sp["title"]
                p22.render_scene_contact_sheet(
                    sid, sheet_title, sp.get("news_source") or sp.get("source") or "",
                    f"{vp} ({vname})", [{**r, "is_fallback": False} for r in recs], qa_dir / sheet_name,
                )
        p22.render_overview_sheet(overview_records, len(d11.NEWS_SPECS), qa_dir / "contact_overview.jpg")
        print(f"[qa] Đã cập nhật lại Contact Sheet cho cảnh {sorted(updated_sids)} (Grayscale/Trim).", flush=True)


if __name__ == "__main__":
    main()
