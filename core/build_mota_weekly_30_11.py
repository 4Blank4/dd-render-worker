#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
core/build_mota_weekly_30_11.py — Xuất Bản Mô Tả SEO Chuẩn YouTube cho Bản Tin Tuần Weekly-30.11.2026
====================================================================================================
Đọc chapters_Weekly_30_11.json từ _preview_v2/ và tạo outputs/Weekly-30.11.2026/mota.txt
qua module chuẩn core/diemdoc/publisher.py (video_type='weekly_digest').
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
DAY_STR = "Weekly-30.11.2026"
OUT_DIR = ROOT / "outputs" / DAY_STR


def main() -> None:
    chap_path = OUT_DIR / "_preview_v2" / "chapters_Weekly_30_11.json"
    data = json.loads(chap_path.read_text(encoding="utf-8"))
    chapters_raw = data.get("chapters", [])

    chapters: List[Tuple[str, str]] = []
    for i, ch in enumerate(chapters_raw):
        t = str(ch["time"]).strip()
        lbl = str(ch["label"]).strip()
        if i == 0:
            lbl = "Nhập cuộc & Tâm điểm thể thao tuần 23–29/11"
        chapters.append((t, lbl))

    titles_abc = [
        "Real Madrid thua sốc Alavés, Man Utd thua Brentford 0-4 & TP.HCM 120 HCV",
        "Bellingham thẻ đỏ, Man Utd thua 0-4, Italy vô địch Davis Cup & HAGL ngược dòng",
        "Thể thao tuần 23–29/11: Real gục ngã, Sinner lỡ Úc Mở rộng & Fury đấu Joshua",
    ]

    intro_paragraphs = [
        "Bản tin Điểm Đọc Tổng Hợp Tuần (23–29/11/2026, cập nhật 30/11/2026) điểm lại toàn cảnh 21 tiêu điểm thể thao Việt Nam và quốc tế nổi bật nhất tuần qua.",
        "Theo dõi trọn vẹn từng diễn biến từ V-League vòng 9, U17 World Cup 2026, AFC Champions League Elite, Đại hội Thể thao toàn quốc 2026 tới Ngoại hạng Anh, La Liga, Champions League, Bundesliga, Serie A, F1 Qatar GP, MotoGP, Davis Cup 2026 và Quyền anh hạng nặng.",
    ]

    highlight_bullets = [
        "V-League vòng 9 bùng nổ loạt trận ngược dòng: HAGL thắng Công an TP.HCM 4-2, Hà Nội FC 10 người hạ Hà Tĩnh 2-1, Hải Phòng thắng Thể Công Viettel 3-2 còn Nam Định hòa CAHN 0-0 giữ ngôi đầu.",
        "U17 Việt Nam hòa New Zealand 3-3 trước khi khép lại hành trình World Cup trước Mali; CAHN quật ngã Vissel Kobe 3-1 gom hơn 27 tỷ đồng, giúp Việt Nam áp sát hạng 7 của Singapore trên BXH AFC.",
        "Đại hội Thể thao toàn quốc 2026 đến hết 29/11: TP.HCM chạm mốc 120 HCV dẫn đầu, Hà Nội đạt 105 HCV; Võ Thị Mỹ Tiên giành 8 HCV vượt Ánh Viên (7 HCV), futsal nam TP.HCM giải cơn khát vàng sau 12 năm.",
        "Sân cỏ châu Âu dậy sóng: Man Utd thảm bại Brentford 0-4 tại Old Trafford ngay sau trận thua Liverpool 0-4, Arsenal hòa Man City 2-2 trong tâm bão VAR, Real Madrid thua sốc Alavés 1-2 khi Bellingham dính thẻ đỏ giúp Barca bỏ xa 6 điểm.",
        "Marc Márquez bất ngờ giải nghệ MotoGP ở tuổi 33; Kimi Antonelli thắng áp đảo F1 Qatar GP; Italy vô địch Davis Cup 4 năm liên tiếp trong khi Jannik Sinner phẫu thuật lỡ hẹn Australian Open 2027 và chốt đại chiến Fury vs Joshua 200 triệu USD.",
    ]

    sources_line = "Thanh Niên, VnExpress, Tuổi Trẻ, Dân Trí, BBC Sport, Sky Sports, The Guardian, ESPN, Formula 1, FIFA, AFC"

    hashtags = [
        "#DiemDoc",
        "#TinTheThaoTuan",
        "#TongHopTheThao",
        "#VLeague",
        "#DaiHoiTheThaoToanQuoc2026",
        "#RealMadrid",
        "#ManUtd",
        "#Arsenal",
        "#F1QatarGP",
        "#DavisCup",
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
    ok(f"Đã xuất mô tả tuần: {out_p}")


if __name__ == "__main__":
    main()
