# -*- coding: utf-8 -*-
"""
build_mota_30_11.py — Sinh mô tả YouTube chuẩn 2 phần `outputs/30.11.2026/mota.txt`
từ dữ liệu chapters thực tế và module xuất bản trung tâm `publisher.write_mota_16x9`.
Đồng nhất 3 Option tiêu đề với 3 kiểu thumbnail (Option A: 1 ảnh, Option B: 3 ảnh, Option C: 2 ảnh).
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from typing import List, Tuple

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(ROOT / "core") not in sys.path:
    sys.path.insert(0, str(ROOT / "core"))

from core.diemdoc import publisher

DAY_STR = "30.11.2026"
OUT_DIR = ROOT / "outputs" / DAY_STR
CHAPTERS_FILE = OUT_DIR / "_preview_v2" / "chapters_30_11.json"


def main() -> None:
    if not CHAPTERS_FILE.exists():
        raise FileNotFoundError(f"Chưa có file chapters: {CHAPTERS_FILE}")
    raw = json.loads(CHAPTERS_FILE.read_text(encoding="utf-8"))

    chapters: List[Tuple[str, str]] = [
        (c["time"], c["label"]) for c in raw.get("chapters", [])
    ]

    # Đồng nhất 100% với bộ 3 Thumbnail A/B/C
    titles_abc = [
        "Man City đòi giải thích bão VAR sau trận hòa Arsenal 2-2 kịch tính",
        "Arsenal hòa Man City 2-2, Hải Phòng hạ Viettel 3-2 & Barca bỏ xa Real 6 điểm",
        "Arsenal hòa Man City 2-2 & Hải Phòng đẩy Thể Công Viettel chìm sâu",
    ]

    intro_paragraphs = [
        (
            "Bản tin Điểm Đọc Thể Thao ngày 30/11/2026 tổng hợp toàn cảnh những diễn biến nóng nhất "
            "của thể thao Việt Nam và thế giới: V-League 2026-2027, Đấu trường AFC Champions League Elite, "
            "U17 World Cup 2026, Đại hội Thể thao toàn quốc 2026, Ngoại hạng Anh, La Liga, Bundesliga, Serie A, "
            "Formula 1 Qatar GP, Davis Cup 2026, Giải Vô địch Cờ vua Thế giới, Rugby Nations Championship và Quyền anh hạng nặng."
        )
    ]

    highlight_bullets = [
        "Vòng 9 V-League: Hải Phòng thắng ngược Thể Công Viettel 3-2 sau hiệp một năm bàn thắng, đẩy đội bóng áo lính nối dài mạch 13 trận không thắng; Hoàng Trọng Duy Khang trở thành cầu thủ trẻ nhất ghi bàn mùa giải; Thanh Hóa hạ Đồng Nai 1-0 trong khi bóng đá Việt Nam áp sát Singapore với cách biệt 0,013 điểm trên bảng xếp hạng AFC.",
        "Đại hội Thể thao toàn quốc 2026: Đoàn TP.HCM chạm mốc 120 HCV với ngôi nhất toàn đoàn Taekwondo lần thứ ba liên tiếp, Hà Nội bứt phá lên 105 HCV; Futsal nam TP.HCM thắng Hà Nội 5-2 giải cơn khát vàng sau 12 năm; cặp song sinh Trương Thảo Vy - Thảo My đưa bóng rổ nữ vào chung kết; lão tướng Nguyễn Thành Bảo đánh bại nhà vô địch thế giới Lại Lý Huynh.",
        "Ngoại hạng Anh: Arsenal hòa Manchester City 2-2 tại Emirates giữa tâm bão tranh cãi VAR phút 90+7 khiến Man City gửi công văn khiếu nại và HLV Mikel Arteta bị cấm chỉ đạo; Liverpool hòa Everton 1-1; Manchester United thoát cảnh chót bảng nhờ Crystal Palace thua Hull City 2-3; Bournemouth lập chuỗi 11 chiến thắng liên tiếp.",
        "Bóng đá châu Âu: Barcelona thắng đậm Deportivo 5-1 nhờ cú hat-trick của Raphinha và phong độ thăng hoa của Lamine Yamal, bỏ xa Real Madrid sáu điểm; Dortmund thua Leverkusen 1-2 khi Manuel Neuer xác nhận dự kiến giải nghệ cuối mùa; Juventus nhận thẻ đỏ sớm và thua thảm Como 0-3.",
        "Thể thao thế giới: Kimi Antonelli thắng áp đảo tại Formula 1 Qatar GP trong ngày George Russell dính mảnh vỡ dưới sàn xe; Italy thắng Tây Ban Nha 2-1 để vô địch Davis Cup năm thứ tư liên tiếp; Javokhir Sindarov hạ Gukesh Dommaraju ở ván năm trận tranh ngôi Vua cờ; Pháp thắng nghẹt thở Nam Phi 40-34 tại Nations Championship; chính thức chốt đại chiến Tyson Fury - Anthony Joshua 200 triệu USD tại Cardiff.",
    ]

    hashtags = [
        "#DiemDoc",
        "#DiemDocTheThao",
        "#TinTheThao",
        "#NgoaiHangAnh",
        "#Arsenal",
        "#ManCity",
        "#VLeague",
        "#HaiPhong",
        "#Barcelona",
        "#DaiHoiTheThaoToanQuoc2026",
        "#F1QatarGP",
        "#DavisCup2026",
    ]

    out_path = publisher.write_mota_16x9(
        out_path=OUT_DIR / "mota.txt",
        titles_abc=titles_abc,
        video_type="daily_digest",
        day_str=DAY_STR,
        intro_paragraphs=intro_paragraphs,
        highlight_bullets=highlight_bullets,
        chapters=chapters,
        sources_line="📰 Nguồn tổng hợp & đối chiếu: Thanh Niên, VnExpress, Tuổi Trẻ, Dân Trí, BBC Sport, Sky Sports, The Guardian.",
        hashtags=hashtags,
    )
    print(f"[ok] Đã xuất mô tả SEO chuẩn 2 phần: {out_path}")


if __name__ == "__main__":
    main()
