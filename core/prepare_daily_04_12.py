# -*- coding: utf-8 -*-
"""
prepare_daily_04_12.py — Thu thập ảnh sạch HD không logo/watermark, đối chứng từng câu,
xuất kịch bản chuẩn hóa (Intro Shutter Trailer + Open-Loop Hook), 3 Thumbnail 16:9
và Contact Sheet QA cho bản tin ngày 04.12.2026.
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
from build_thumbnails_09_11 import render_thumbnails
import daily_04_12_data as d04
import prepare_daily_22_11 as p22

DAY_STR = "04.12.2026"
OUT_DIR = ROOT / "outputs" / DAY_STR

# Cắt nhẹ mép dưới nếu có logo báo góc dưới (cập nhật sau khi kiểm tra Contact Sheet)
TRIM_BOTTOM_FILES: dict[str, float] = {
    "Tin_01_1.jpg": 0.11,
    "Tin_19_2.jpg": 0.08,
    "Tin_23_2.jpg": 0.09,
    "Tin_25_3.jpg": 0.08,
}

# Bộ 3 Thumbnail 16:9 đồng nhất 100% với 3 Option Tiêu đề:
#   - Option A (cyber_split): Man Utd 39,4% nguy cơ xuống hạng, Yamal nghỉ hết năm & địa chấn Cúp Đức
#   - Option B (magazine_bento): Man Utd Opta 39,4% / Bơi Bắc Kinh 6 KLTG / Phnom Penh Crown kỳ tích ĐNÁ
#   - Option C (clash_diagonal): Frankfurt thắng Dortmund 5-2 vs Tottenham hòa phút 60 & tứ kết U17 World Cup
THUMBS_PLAN_04_12 = [
    {
        "suffix": "A",
        "style": "cyber_split",
        "badge": "BẢN TIN 04.12.2026",
        "kicker": "NGOẠI HẠNG ANH • LA LIGA • CÚP ĐỨC",
        "headline": "MU 39% RỚT HẠNG<br>YAMAL HẾT NĂM",
        "subtitle": "Opta cảnh báo Quỷ đỏ • Yamal lỡ đại chiến Man City • Frankfurt thắng 5-2 Dortmund",
        "footer_tag": "TIN NÓNG • 04.12",
        "image_file": "outputs/04.12.2026/images/Tin_02_1.jpg",
        "obj_pos": "center 20%",
        "filter": "contrast(1.06) saturate(1.1)",
    },
    {
        "suffix": "B",
        "style": "magazine_bento",
        "badge": "TOÀN CẢNH 04.12.2026",
        "kicker": "NGOẠI HẠNG ANH • BƠI THẾ GIỚI • CÚP C2",
        "headline": "MU NGUY CƠ RỚT HẠNG<br>6 KLTG BƠI • KỲ TÍCH",
        "subtitle": "Opta dự đoán MU thoát hiểm • Bơi Bắc Kinh 19 KLTG • Phnom Penh Crown vào 1/8",
        "footer_tag": "TIN NÓNG • 04.12",
        "image_file": "outputs/04.12.2026/images/Tin_02_1.jpg",
        "cards": [
            {"file": "outputs/04.12.2026/images/Tin_02_1.jpg", "tag": "OPTA: MU 39,4% RỚT HẠNG", "pos": "center 20%"},
            {"file": "outputs/04.12.2026/images/Tin_12_1.jpg", "tag": "BƠI BẮC KINH: 6 KLTG/ĐÊM", "pos": "center 25%"},
            {"file": "outputs/04.12.2026/images/Tin_17_1.jpg", "tag": "CAMPUCHIA VÀO VÒNG 1/8", "pos": "center 22%"},
        ],
        "obj_pos": "center 20%",
        "filter": "contrast(1.06) saturate(1.1)",
    },
    {
        "suffix": "C",
        "style": "clash_diagonal",
        "badge": "TÂM ĐIỂM 04.12.2026",
        "kicker": "CÚP ĐỨC • NGOẠI HẠNG ANH • U17 WORLD CUP",
        "headline": "DORTMUND THẢM BẠI 2-5<br>SPURS THOÁT THUA 1-1",
        "subtitle": "Ebnoutalib lập hat-trick hạ Dortmund • Bergvall cứu Spurs • Tứ kết U17 World Cup",
        "footer_tag": "TIN NÓNG • 04.12",
        "image_file": "outputs/04.12.2026/images/Tin_01_3.jpg",
        "right_image": "outputs/04.12.2026/images/Tin_05_1.jpg",
        "left_pos": "center 20%",
        "right_pos": "center 20%",
        "obj_pos": "center 20%",
        "filter": "contrast(1.06) saturate(1.08)",
    },
]


def main() -> None:
    p22.DAY_STR = DAY_STR
    p22.OUT_DIR = OUT_DIR
    p22.IMG_DIR = OUT_DIR / "images"
    p22.QA_DIR = OUT_DIR / "qa"
    p22.CACHE_DIR = Path(paths.WORK) / "img_cache_04_12"
    p22.data_22_11 = d04

    p22.main()

    # Bảo đảm cờ intro_mode='shutter_trailer' và open_loop=True trong intro_hook.json
    intro_p = OUT_DIR / "intro_hook.json"
    if intro_p.exists():
        intro_d = json.loads(intro_p.read_text(encoding="utf-8"))
        intro_d["intro_mode"] = d04.INTRO_DATA.get("intro_mode", "shutter_trailer")
        intro_d["open_loop"] = bool(d04.INTRO_DATA.get("open_loop", True))
        intro_p.write_text(json.dumps(intro_d, ensure_ascii=False, indent=2), encoding="utf-8")

    if TRIM_BOTTOM_FILES:
        img_dir = OUT_DIR / "images"
        qa_dir = OUT_DIR / "qa"
        plan_p = OUT_DIR / "image_plan.json"
        plan_data = json.loads(plan_p.read_text(encoding="utf-8"))
        records = plan_data.get("records", [])
        trimmed_sids = set()
        for rec in records:
            fn = rec["file_name"]
            frac = TRIM_BOTTOM_FILES.get(fn)
            if frac:
                fp = img_dir / fn
                if fp.exists():
                    with Image.open(fp) as im:
                        cropped = trim_edge_margins(im.convert("RGB"), top_frac=0.0, bottom_frac=frac)
                    cropped.save(fp, format="JPEG", quality=95, optimize=True)
                    rec["dimensions"] = f"{cropped.width}x{cropped.height} r={cropped.width / cropped.height:.2f}"
                    trimmed_sids.add(int(rec["scene_id"]))
                    print(f"[trim] Đã cắt mép dưới {int(frac * 100)}%: {fn} -> {rec['dimensions']}")

        if trimmed_sids:
            plan_p.write_text(json.dumps(plan_data, ensure_ascii=False, indent=2), encoding="utf-8")
            all_specs = {int(sp["id"]): sp for sp in [d04.INTRO_DATA] + list(d04.NEWS_SPECS)}
            by_scene = {}
            for r in records:
                by_scene.setdefault(int(r["scene_id"]), []).append(r)
            overview_records = []
            for sid, recs in sorted(by_scene.items()):
                overview_records.extend(recs[:2])
                if sid in trimmed_sids:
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
            p22.render_overview_sheet(overview_records, len(d04.NEWS_SPECS), qa_dir / "contact_overview.jpg")

    (OUT_DIR / "thumbnails_plan.json").write_text(
        json.dumps(THUMBS_PLAN_04_12, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    render_thumbnails(DAY_STR)
    print(f"[ok] Đã xuất bộ 3 thumbnail và thumbnails_plan.json cho ngày {DAY_STR}")


if __name__ == "__main__":
    main()
