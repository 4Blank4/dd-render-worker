#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
core/build_mota_weekly_07_12.py — Xuất Bản Mô Tả SEO Chuẩn YouTube cho Bản Tin Tuần Weekly-07.12.2026
====================================================================================================
Đọc chapters thực tế từ _preview_v2/ và tạo outputs/Weekly-07.12.2026/mota.txt
qua module chuẩn core/diemdoc/publisher.py (video_type='weekly_digest' -> tiền tố 'Thể thao tuần qua | ').
"""

import os
import sys

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

import json
from pathlib import Path
from typing import List, Tuple

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(_HERE)
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

from diemdoc.log import ok
from diemdoc.publisher import write_mota_16x9

ROOT = Path(_ROOT)
DAY_STR = "Weekly-07.12.2026"
OUT_DIR = ROOT / "outputs" / DAY_STR


def _find_chapters_file() -> Path:
    preview_dir = OUT_DIR / "_preview_v2"
    cand = preview_dir / "chapters_Weekly_07_12.json"
    if cand.exists():
        return cand
    found = sorted(preview_dir.glob("chapters_*.json"))
    if found:
        return found[0]
    raise FileNotFoundError(f"Không tìm thấy file chapters_*.json trong {preview_dir}")


def main() -> None:
    chap_path = _find_chapters_file()
    data = json.loads(chap_path.read_text(encoding="utf-8"))
    chapters_raw = data.get("chapters", [])

    chapters: List[Tuple[str, str]] = []
    for i, ch in enumerate(chapters_raw):
        t = str(ch["time"]).strip()
        lbl = str(ch["label"]).strip()
        if i == 0:
            lbl = "Nhập cuộc & Tâm điểm thể thao tuần 30/11–06/12"
        chapters.append((t, lbl))

    titles_abc = [
        "Man City lộ hồ sơ 958 trang, Real hụt hơi & CAHN áp sát đỉnh V-League",
        "Arsenal hòa 4 trận liền, Man Utd vượt bão & TP.HCM chạm mốc 172 HCV",
        "F1 Verstappen hạ màn kịch tính, Betis thắng 6-5 & Phạm Văn Mách vô địch",
    ]

    intro_paragraphs = [
        "Bản tin Thể thao tuần qua (30/11–06/12/2026, cập nhật 07/12/2026) điểm lại toàn cảnh 25 tiêu điểm thể thao thế giới và Việt Nam nổi bật nhất bảy ngày vừa qua cùng phần điểm nhanh các tin bên lề đáng chú ý.",
        "Theo dõi trọn vẹn từng diễn biến từ Ngoại hạng Anh, La Liga, Serie A, Bundesliga, U17 World Cup 2026, vòng loại Euro 2028, F1 GP Abu Dhabi, Bơi ngắn Thế giới Bắc Kinh, Snooker UK Championship, Vua cờ Thế giới 2026, UFC/Boxing, Golf tới V-League vòng 10, đấu trường châu Á và Đại hội Thể thao toàn quốc 2026.",
    ]

    highlight_bullets = [
        "Sân cỏ châu Âu dậy sóng: Ngoại hạng Anh công bố hồ sơ 958 trang kết luận Man City vi phạm 114/115 cáo buộc tài chính; Man Utd của Pochettino thắng Coventry 3-1 sau sự cố CĐV chặn xe buýt 95 phút; Arsenal hòa Tottenham 1-1 nối dài 4 trận hòa liền; Chelsea thắng Liverpool 3-0 sau 21 năm.",
        "La Liga, Serie A & Bundesliga: Real Madrid hòa Athletic Club 1-1 bị Barcelona bỏ xa 8 điểm dù Barca mất Lamine Yamal; Real Betis thắng Atlético Madrid 6-5 phút 90+9; Inter Milan gỡ hòa Frosinone 4-4; Patrik Schick lập hat-trick 12 phút cho Leverkusen còn Dortmund hạ Schalke 1-0.",
        "Thể thao thế giới đa môn: Max Verstappen thắng chặng hạ màn F1 GP Abu Dhabi, Kimi Antonelli & Mercedes vô địch 2026; Giải Bơi ngắn Bắc Kinh phá 32 KLTG với sự thống trị của Léon Marchand và Kate Douglass; Judd Trump vô địch Snooker UK Championship nhưng Wu Yize lên số 1 thế giới; Sindarov dẫn Gukesh 6-4 sau ván 10 Vua cờ 2026; David Benavidez thống nhất 3 đai boxing & Scottie Scheffler vô địch Hero World Challenge.",
        "Bóng đá & Thể thao Việt Nam: CAHN thắng Ninh Bình 1-0 nhưng Quang Hải chấn thương, Hà Nội FC hạ Hải Phòng 2-0 đón Văn Trường tái xuất; Thể Công Viettel xuống đáy bảng V-League; bảng tổng sắp Đại hội Thể thao toàn quốc hết 06/12 chứng kiến TP.HCM chạm mốc 172 HCV, U21 Quân Đội vô địch bóng đá nam, Phúc Huỳnh giành HCV Pickleball lịch sử và lực sĩ Phạm Văn Mách lần thứ 8 vô địch thế giới ở tuổi 50.",
    ]

    sources_line = "📰 Nguồn tổng hợp & đối chiếu: BBC Sport, The Guardian, Sky Sports, ESPN, Thanh Niên, VnExpress, Tuổi Trẻ, Dân Trí, Formula 1, FIFA, AFC."

    hashtags = [
        "#DiemDoc",
        "#TheThaoTuanQua",
        "#TinTheThaoTuan",
        "#ManCity",
        "#ManUtd",
        "#Arsenal",
        "#RealMadrid",
        "#F1AbuDhabiGP",
        "#VLeague",
        "#DaiHoiTheThaoToanQuoc2026",
        "#PhamVanMach",
    ]

    out_p = write_mota_16x9(
        out_path=OUT_DIR / "mota.txt",
        titles_abc=titles_abc,
        chapters=chapters,
        video_type="weekly_digest",
        intro_paragraphs=intro_paragraphs,
        highlight_bullets=highlight_bullets,
        sources_line=sources_line,
        hashtags=hashtags,
        day_str=DAY_STR,
    )
    ok(f"Đã xuất mô tả tuần chuẩn Form mới: {out_p}")


if __name__ == "__main__":
    main()
