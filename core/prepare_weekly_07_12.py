# -*- coding: utf-8 -*-
"""
prepare_weekly_07_12.py — Tuyển chọn & xác thực kho ảnh HD sạch (tái sử dụng kho tuần
30.11–06.12 + ảnh báo chí mới chiều–tối 06/12 & 07/12), xuất kịch bản chuẩn hóa
(Intro Coverflow 3D + Open-Loop Hook + 25 tin độc lập + Mục 26 liên kết giọng Nam -> Nữ)
và Contact Sheet QA cho Bản Tin Tuần Weekly-07.12.2026.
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

from PIL import Image
from core.diemdoc import paths
from core.diemdoc.image_curator import trim_edge_margins
import weekly_07_12_data as w07
import prepare_daily_22_11 as p22

DAY_STR = "Weekly-07.12.2026"
OUT_DIR = ROOT / "outputs" / DAY_STR

# Cắt nhẹ mép dưới nếu phát hiện logo báo góc dưới sau khi kiểm tra Contact Sheet
TRIM_BOTTOM_FILES: dict[str, float] = {
    "Tin_16_3.jpg": 0.06,
    "Tin_21_4.jpg": 0.06,
    "Tin_26_2.jpg": 0.08,
}


def main() -> None:
    p22.DAY_STR = DAY_STR
    p22.OUT_DIR = OUT_DIR
    p22.IMG_DIR = OUT_DIR / "images"
    p22.QA_DIR = OUT_DIR / "qa"
    p22.CACHE_DIR = Path(paths.WORK) / "img_cache_weekly_07_12"
    p22.data_22_11 = w07

    p22.main()

    # Bảo đảm cờ intro_mode='coverflow_3d' và open_loop=True trong intro_hook.json
    intro_p = OUT_DIR / "intro_hook.json"
    if intro_p.exists():
        intro_d = json.loads(intro_p.read_text(encoding="utf-8"))
        intro_d["intro_mode"] = w07.INTRO_DATA.get("intro_mode", "coverflow_3d")
        intro_d["open_loop"] = bool(w07.INTRO_DATA.get("open_loop", True))
        intro_p.write_text(json.dumps(intro_d, ensure_ascii=False, indent=2), encoding="utf-8")

    # Đảm bảo Mục 26 giữ trọn title_voice_preset & spoken_title trong thethao.json
    th_p = OUT_DIR / "thethao.json"
    if th_p.exists():
        th_items = json.loads(th_p.read_text(encoding="utf-8"))
        spec_by_id = {int(sp["id"]): sp for sp in w07.NEWS_SPECS}
        changed_th = False
        for it in th_items:
            sp = spec_by_id.get(int(it["id"]), {})
            for key in ("title_voice_preset", "spoken_title"):
                if sp.get(key) and it.get(key) != sp[key]:
                    it[key] = sp[key]
                    changed_th = True
        if changed_th:
            th_p.write_text(json.dumps(th_items, ensure_ascii=False, indent=2), encoding="utf-8")

    if TRIM_BOTTOM_FILES:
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
            frac = TRIM_BOTTOM_FILES.get(fn)
            if not frac or not fp.exists():
                continue
            with Image.open(fp) as im:
                cur = trim_edge_margins(im.convert("RGB"), top_frac=0.0, bottom_frac=frac)
                cur.save(fp, format="JPEG", quality=95, optimize=True)
                rec["dimensions"] = f"{cur.width}x{cur.height} r={cur.width / cur.height:.2f}"
                updated_sids.add(sid)
                print(f"[trim] Đã cắt mép dưới {int(frac * 100)}%: {fn}", flush=True)

        if updated_sids:
            plan_p.write_text(json.dumps(plan_data, ensure_ascii=False, indent=2), encoding="utf-8")
            all_specs = {int(sp["id"]): sp for sp in [w07.INTRO_DATA] + list(w07.NEWS_SPECS)}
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
                    sheet_title = sp.get("group") or "MỞ ĐẦU BẢN TIN TUẦN" if is_intro else sp["title"]
                    p22.render_scene_contact_sheet(
                        sid, sheet_title, sp.get("news_source") or sp.get("source") or "",
                        f"{vp} ({vname})", [{**r, "is_fallback": False} for r in recs], qa_dir / sheet_name,
                    )
            p22.render_overview_sheet(overview_records, len(w07.NEWS_SPECS), qa_dir / "contact_overview.jpg")
            print(f"[qa] Đã cập nhật lại Contact Sheet cho cảnh {sorted(updated_sids)} (Trim).", flush=True)


if __name__ == "__main__":
    main()
