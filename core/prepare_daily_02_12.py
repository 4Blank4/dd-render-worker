# -*- coding: utf-8 -*-
"""
prepare_daily_02_12.py — Thu thập ảnh sạch HD không logo/watermark, đối chứng từng câu,
xuất kịch bản chuẩn hóa (Intro Ribbon Wall + Open-Loop Hook), 3 Thumbnail 16:9
và Contact Sheet QA cho bản tin ngày 02.12.2026.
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
import daily_02_12_data as d02
import prepare_daily_22_11 as p22

DAY_STR = "02.12.2026"
OUT_DIR = ROOT / "outputs" / DAY_STR

# Cắt nhẹ mép dưới nếu có logo báo góc dưới (cập nhật sau khi kiểm tra Contact Sheet)
TRIM_BOTTOM_FILES: dict[str, float] = {
    "Tin_01_4.jpg": 0.08,
    "Tin_06_1.jpg": 0.10,
    "Tin_06_2.jpg": 0.10,
    "Tin_06_3.jpg": 0.10,
    "Tin_06_4.jpg": 0.10,
    "Tin_06_5.jpg": 0.10,
    "Tin_06_6.jpg": 0.10,
    "Tin_07_1.jpg": 0.10,
    "Tin_07_3.jpg": 0.10,
    "Tin_07_5.jpg": 0.08,
}

# Bộ 3 Thumbnail 16:9 đồng nhất 100% với 3 Option Tiêu đề:
#   - Option A (cyber_split): 1 sự kiện (CAHN thua đậm 0-5 trước Kashiwa Reysol)
#   - Option B (magazine_bento): 3 sự kiện (CAHN 0-5 Kashiwa / Nữ TP.HCM ăn ba / Man Utd sa thải Wilcox)
#   - Option C (clash_diagonal): 2 sự kiện (CAHN thảm bại 0-5 vs Biến động tại Man Utd)
THUMBS_PLAN_02_12 = [
    {
        "suffix": "A",
        "style": "cyber_split",
        "badge": "BẢN TIN 02.12.2026",
        "kicker": "CÚP C1 CHÂU Á • LƯỢT 6",
        "headline": "CAHN THUA ĐẬM 0-5<br>TRƯỚC KASHIWA REYSOL",
        "subtitle": "Thẻ đỏ phút 21 trên đất Nhật • HLV Polking vẫn tin cửa vào vòng 1/8",
        "footer_tag": "TIN NÓNG • 02.12",
        "image_file": "outputs/02.12.2026/images/Tin_01_1.jpg",
        "obj_pos": "center 20%",
        "filter": "contrast(1.06) saturate(1.1)",
    },
    {
        "suffix": "B",
        "style": "magazine_bento",
        "badge": "TOÀN CẢNH 02.12.2026",
        "kicker": "CÚP C1 • ĐẠI HỘI 2026 • NGOẠI HẠNG ANH",
        "headline": "CAHN THUA ĐẬM 0-5<br>TP.HCM ĐOẠT CÚ ĂN BA",
        "subtitle": "CAHN vỡ trận tại Nhật • Nữ TP.HCM thắng luân lưu 4-2 • Man Utd sa thải Wilcox",
        "footer_tag": "TIN NÓNG • 02.12",
        "image_file": "outputs/02.12.2026/images/Tin_01_1.jpg",
        "cards": [
            {"file": "outputs/02.12.2026/images/Tin_01_1.jpg", "tag": "CAHN THUA KASHIWA 0-5", "pos": "center 22%"},
            {"file": "outputs/02.12.2026/images/Tin_03_1.jpg", "tag": "NỮ TP.HCM LẬP CÚ ĂN BA", "pos": "center 20%"},
            {"file": "outputs/02.12.2026/images/Tin_12_1.jpg", "tag": "MAN UTD SA THẢI WILCOX", "pos": "center 20%"},
        ],
        "obj_pos": "center 20%",
        "filter": "contrast(1.06) saturate(1.1)",
    },
    {
        "suffix": "C",
        "style": "clash_diagonal",
        "badge": "TÂM ĐIỂM 02.12.2026",
        "kicker": "CÚP C1 CHÂU Á • NGOẠI HẠNG ANH",
        "headline": "CAHN THẢM BẠI 0-5<br>BIẾN ĐỘNG TẠI MAN UTD",
        "subtitle": "Hoàng Văn Toản thẻ đỏ phút 21 • Jason Wilcox rời ghế giữa bão khủng hoảng",
        "footer_tag": "TIN NÓNG • 02.12",
        "image_file": "outputs/02.12.2026/images/Tin_01_1.jpg",
        "right_image": "outputs/02.12.2026/images/Tin_12_1.jpg",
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
    p22.CACHE_DIR = Path(paths.WORK) / "img_cache_02_12"
    p22.data_22_11 = d02

    p22.main()

    # Bảo đảm cờ intro_mode='ribbon_wall' và open_loop=True trong intro_hook.json
    intro_p = OUT_DIR / "intro_hook.json"
    if intro_p.exists():
        intro_d = json.loads(intro_p.read_text(encoding="utf-8"))
        intro_d["intro_mode"] = d02.INTRO_DATA.get("intro_mode", "ribbon_wall")
        intro_d["open_loop"] = bool(d02.INTRO_DATA.get("open_loop", True))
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
            all_specs = {int(sp["id"]): sp for sp in [d02.INTRO_DATA] + list(d02.NEWS_SPECS)}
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
            p22.render_overview_sheet(overview_records, len(d02.NEWS_SPECS), qa_dir / "contact_overview.jpg")

    (OUT_DIR / "thumbnails_plan.json").write_text(
        json.dumps(THUMBS_PLAN_02_12, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"[ok] Đã cập nhật thumbnails_plan.json chuẩn ngày {DAY_STR}.")
    render_thumbnails(DAY_STR)


if __name__ == "__main__":
    main()
