# -*- coding: utf-8 -*-
"""
prepare_daily_03_12.py — Thu thập ảnh sạch HD không logo/watermark, đối chứng từng câu,
xuất kịch bản chuẩn hóa (Intro Coverflow 3D + Open-Loop Hook), 3 Thumbnail 16:9
và Contact Sheet QA cho bản tin ngày 03.12.2026.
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
import daily_03_12_data as d03
import prepare_daily_22_11 as p22

DAY_STR = "03.12.2026"
OUT_DIR = ROOT / "outputs" / DAY_STR

# Cắt nhẹ mép dưới nếu có logo báo góc dưới (cập nhật sau khi kiểm tra Contact Sheet)
TRIM_BOTTOM_FILES: dict[str, float] = {
    "Tin_01_3.jpg": 0.10,
    "Tin_01_4.jpg": 0.08,
    "Tin_01_6.jpg": 0.10,
    "Tin_06_1.jpg": 0.08,
    "Tin_06_4.jpg": 0.08,
    "Tin_07_3.jpg": 0.10,
    "Tin_07_6.jpg": 0.10,
}

# Bộ 3 Thumbnail 16:9 đồng nhất 100% với 3 Option Tiêu đề:
#   - Option A (cyber_split): Man Utd thua Newcastle 1-2, kỷ lục buồn 105 năm của Pochettino
#   - Option B (magazine_bento): MU rớt hạng 19 / Chelsea & Liverpool thắng phút bù / Thể Công thua Cúp C2
#   - Option C (clash_diagonal): Barcelona 2-1 Atlético vs Real Madrid 4-0 Sociedad
THUMBS_PLAN_03_12 = [
    {
        "suffix": "A",
        "style": "cyber_split",
        "badge": "BẢN TIN 03.12.2026",
        "kicker": "NGOẠI HẠNG ANH • VÒNG 13",
        "headline": "MAN UTD THUA 1-2<br>KỶ LỤC TỆ 105 NĂM",
        "subtitle": "Pochettino toàn thua 3 trận đầu • Quỷ đỏ giậm chân hạng 19 với 8 điểm",
        "footer_tag": "TIN NÓNG • 03.12",
        "image_file": "outputs/03.12.2026/images/Tin_11_1.jpg",
        "obj_pos": "center 20%",
        "filter": "contrast(1.06) saturate(1.1)",
    },
    {
        "suffix": "B",
        "style": "magazine_bento",
        "badge": "TOÀN CẢNH 03.12.2026",
        "kicker": "NGOẠI HẠNG ANH • CÚP C2 CHÂU Á",
        "headline": "MU RỚT HẠNG 19<br>CHELSEA THẮNG PHÚT BÙ",
        "subtitle": "Newcastle 2-1 Man Utd • Chelsea & Liverpool thắng phút 90+ • Thể Công thua 0-1",
        "footer_tag": "TIN NÓNG • 03.12",
        "image_file": "outputs/03.12.2026/images/Tin_11_1.jpg",
        "cards": [
            {"file": "outputs/03.12.2026/images/Tin_11_1.jpg", "tag": "MAN UTD THUA NEWCASTLE", "pos": "center 20%"},
            {"file": "outputs/03.12.2026/images/Tin_12_1.jpg", "tag": "CHELSEA THẮNG PHÚT BÙ", "pos": "center 20%"},
            {"file": "outputs/03.12.2026/images/Tin_01_1.jpg", "tag": "THỂ CÔNG THUA CÚP C2", "pos": "center 22%"},
        ],
        "obj_pos": "center 20%",
        "filter": "contrast(1.06) saturate(1.1)",
    },
    {
        "suffix": "C",
        "style": "clash_diagonal",
        "badge": "TÂM ĐIỂM 03.12.2026",
        "kicker": "LA LIGA • VÒNG 23",
        "headline": "BARCA HẠ ATLÉTICO<br>REAL ĐÈ BẸP SOCIEDAD",
        "subtitle": "Yamal nổ súng giúp Barca thắng 2-1 • Güler tỏa sáng đưa Real đại thắng 4-0",
        "footer_tag": "TIN NÓNG • 03.12",
        "image_file": "outputs/03.12.2026/images/Tin_17_1.jpg",
        "right_image": "outputs/03.12.2026/images/Tin_18_1.jpg",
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
    p22.CACHE_DIR = Path(paths.WORK) / "img_cache_03_12"
    p22.data_22_11 = d03

    p22.main()

    # Bảo đảm cờ intro_mode='coverflow_3d' và open_loop=True trong intro_hook.json
    intro_p = OUT_DIR / "intro_hook.json"
    if intro_p.exists():
        intro_d = json.loads(intro_p.read_text(encoding="utf-8"))
        intro_d["intro_mode"] = d03.INTRO_DATA.get("intro_mode", "coverflow_3d")
        intro_d["open_loop"] = bool(d03.INTRO_DATA.get("open_loop", True))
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
            all_specs = {int(sp["id"]): sp for sp in [d03.INTRO_DATA] + list(d03.NEWS_SPECS)}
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
            p22.render_overview_sheet(overview_records, len(d03.NEWS_SPECS), qa_dir / "contact_overview.jpg")

    (OUT_DIR / "thumbnails_plan.json").write_text(
        json.dumps(THUMBS_PLAN_03_12, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"[ok] Đã cập nhật thumbnails_plan.json chuẩn ngày {DAY_STR}.")
    render_thumbnails(DAY_STR)


if __name__ == "__main__":
    main()
