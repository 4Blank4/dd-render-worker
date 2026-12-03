# -*- coding: utf-8 -*-
"""
build_mota_03_12.py — Sinh mô tả YouTube chuẩn 2 phần `outputs/03.12.2026/mota.txt`
từ dữ liệu chapters thực tế và module xuất bản trung tâm `publisher.write_mota_16x9`.
Đồng nhất 100% 3 Option tiêu đề với 3 kiểu thumbnail (Option A: 1 ảnh, Option B: 3 ảnh, Option C: 2 ảnh).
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

DAY_STR = "03.12.2026"
OUT_DIR = ROOT / "outputs" / DAY_STR
CHAPTERS_FILE = OUT_DIR / "_preview_v2" / "chapters_03_12.json"


def main() -> None:
    if CHAPTERS_FILE.exists():
        raw = json.loads(CHAPTERS_FILE.read_text(encoding="utf-8"))
        chapters: List[Tuple[str, str]] = [
            (c["time"], c["label"]) for c in raw.get("chapters", [])
        ]
    else:
        # Dự phòng tạm từ danh sách tin trước khi render có chapters chính xác
        th = json.loads((OUT_DIR / "thethao.json").read_text(encoding="utf-8"))
        chapters = [("00:00", "Mở đầu bản tin thể thao 03/12")]
        for it in th:
            chapters.append(("00:00", it.get("title") or it.get("group") or ""))

    # Đồng nhất 100% với bộ 3 Thumbnail A/B/C (Sentence Case, <= 100 ký tự kèm hậu tố | Điểm Đọc 03/12)
    titles_abc = [
        "Man Utd thua tiếp Newcastle, Pochettino lập kỷ lục tệ nhất 105 năm",
        "Man Utd rớt hạng 19, Chelsea và Liverpool thắng phút bù, Thể Công thua Cúp C2",
        "Barcelona hạ Atlético, Real Madrid thắng đậm 4-0 và đêm Ngoại hạng Anh điên rồ",
    ]

    intro_paragraphs = [
        (
            "Bản tin Điểm Đọc Thể Thao ngày 03/12/2026 tổng hợp toàn cảnh những diễn biến nóng nhất "
            "của thể thao Việt Nam và thế giới: vòng 13 Ngoại hạng Anh, vòng 23 La Liga, AFC Champions League Two, "
            "AFC Champions League Elite, Đại hội Thể thao toàn quốc 2026, U17 World Cup 2026, "
            "làng cầu lông thế giới, F1, bơi lội thế giới, cờ vua FIDE, boxing, MMA và billiards carom 3 băng."
        )
    ]

    highlight_bullets = [
        "Bóng đá Việt Nam & Châu Á: Thể Công - Viettel thua Persib Bandung 0-1 và nối dài mạch 14 trận không thắng; CLB Công an Hà Nội buộc thắng cả hai lượt cuối ở Cúp C1 châu Á; Chủ tịch FIFA khen siêu phẩm của Sỹ Bách và đồng ý nghiên cứu đầu tư học viện trẻ phía Nam; FIFA và AFC đề xuất dời Asian Cup 2027 sang cuối năm; tỷ phú Shopee chi gần 39 triệu USD giúp bóng đá Singapore lấy Việt Nam làm thước đo.",
        "Đại hội Thể thao toàn quốc 2026 & Khu vực: Đoàn TP.HCM chạm mốc 150 HCV xây chắc ngôi đầu; thủ môn U23 Hoa Xuân Tín vào đá tiền đạo ghi bàn đưa CAND vào bán kết; Lý Hoàng Nam và Trịnh Linh Giang tái hợp đội Pickleball CAND; Frederic Caudron tái xuất World Cup billiards Hurghada chờ gặp Trần Quyết Chiến; tâm điểm vòng 1/8 U17 World Cup tối nay giữa U17 Bỉ và U17 Ý.",
        "Ngoại hạng Anh & La Liga rực lửa: Man Utd thua Newcastle 1-2 khi Pochettino lập kỷ lục khởi đầu tệ nhất 105 năm; Chelsea ngược dòng hạ Crystal Palace 2-1 phút bù giờ; Bradley Barcola ghi bàn phút 95 giúp Liverpool thắng Sunderland 2-1; Arsenal hòa Brentford 1-1 phút 88; Man City thắng Leeds 2-0 với cột mốc 178 bàn của Haaland; thần đồng 17 tuổi Brian Madjo giải cứu Aston Villa; Barcelona thắng Atlético 2-1 còn Real Madrid đại thắng Real Sociedad 4-0.",
        "Thế giới đa môn: Malaysia và Lee Chong Wei dọa tẩy chay Thomas Cup 2028; Max Verstappen xác nhận đua Daytona 24 Hours 2027; giải Bơi ngắn Thế giới Bắc Kinh phá 12 kỷ lục sau hai ngày; Gukesh cầm hòa Sindarov ở ván 7 giải Vua cờ; Ryan Garcia và Teófimo López chốt lịch đại chiến; huyền thoại MMA Mirko Cro Cop tái xuất ở tuổi 52.",
    ]

    hashtags = [
        "#DiemDoc",
        "#DiemDocTheThao",
        "#TinTheThao",
        "#NgoaiHangAnh",
        "#ManUtd",
        "#Chelsea",
        "#Liverpool",
        "#LaLiga",
        "#Barcelona",
        "#RealMadrid",
        "#TheCongViettel",
        "#DaiHoiTheThaoToanQuoc2026",
    ]

    out_path = publisher.write_mota_16x9(
        out_path=OUT_DIR / "mota.txt",
        titles_abc=titles_abc,
        video_type="daily_digest",
        day_str=DAY_STR,
        intro_paragraphs=intro_paragraphs,
        highlight_bullets=highlight_bullets,
        chapters=chapters,
        sources_line="📰 Nguồn tổng hợp & đối chiếu: Thanh Niên, VnExpress, Tuổi Trẻ, Dân Trí, BBC Sport, Sky Sports, The Guardian, ESPN.",
        hashtags=hashtags,
    )
    print(f"[ok] Đã xuất mô tả SEO chuẩn 2 phần: {out_path}")


if __name__ == "__main__":
    main()
