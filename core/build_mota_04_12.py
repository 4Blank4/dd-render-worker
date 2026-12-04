# -*- coding: utf-8 -*-
"""
build_mota_04_12.py — Sinh mô tả YouTube chuẩn 2 phần `outputs/04.12.2026/mota.txt`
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

DAY_STR = "04.12.2026"
OUT_DIR = ROOT / "outputs" / DAY_STR
CHAPTERS_FILE = OUT_DIR / "_preview_v2" / "chapters_04_12.json"


def main() -> None:
    if CHAPTERS_FILE.exists():
        raw = json.loads(CHAPTERS_FILE.read_text(encoding="utf-8"))
        chapters: List[Tuple[str, str]] = [
            (c["time"], c["label"]) for c in raw.get("chapters", [])
        ]
    else:
        th = json.loads((OUT_DIR / "thethao.json").read_text(encoding="utf-8"))
        chapters = [("00:00", "Mở đầu bản tin thể thao 04/12")]
        for it in th:
            chapters.append(("00:00", it.get("title") or it.get("group") or ""))

    # Đồng nhất 100% với bộ 3 Thumbnail A/B/C (Sentence Case, <= 100 ký tự kèm hậu tố | Điểm Đọc 04/12)
    titles_abc = [
        "MU đối mặt 39,4% nguy cơ xuống hạng, Yamal nghỉ hết năm và địa chấn Cúp Đức",
        "Siêu máy tính dự đoán MU thoát hiểm, 6 kỷ lục thế giới bơi lội và kỳ tích ĐNÁ",
        "Dortmund thảm bại 2-5, Tottenham thoát thua phút 60 và bước ngoặt U17 World Cup",
    ]

    intro_paragraphs = [
        (
            "Bản tin Điểm Đọc Thể Thao ngày 04/12/2026 cập nhật toàn cảnh những diễn biến nóng nhất "
            "của bóng đá và thể thao Việt Nam cùng quốc tế: Ngoại hạng Anh, Cúp Quốc gia Đức, "
            "Cúp Quốc gia Ý, La Liga, U17 World Cup 2026, Cúp C2 châu Á, Đại hội Thể thao toàn quốc 2026, "
            "Giải Bơi ngắn Thế giới Bắc Kinh, Cờ vua Thế giới FIDE, Golf, Snooker UK Championship và NBA."
        )
    ]

    highlight_bullets = [
        "Bóng đá châu Âu & U17 World Cup: Eintracht Frankfurt thắng đậm Borussia Dortmund 5-2 nhờ cú hat-trick của Younes Ebnoutalib; siêu máy tính Opta dự đoán Man Utd có 39,42% nguy cơ xuống hạng giữa căng thẳng giữa HLV Pochettino và Bruno Fernandes; Lamine Yamal chấn thương nghỉ hết năm 2026; Tottenham hòa Fulham 1-1 phút 60; Ban trọng tài Anh thừa nhận hai sai sót lớn; xác định bốn đội đầu tiên vào tứ kết U17 World Cup gồm Argentina, Brazil, Ý và Tây Ban Nha.",
        "Thể thao thế giới đa môn: Giải Bơi ngắn Thế giới Bắc Kinh phá thêm sáu kỷ lục thế giới trong đêm thứ ba; Javokhir Sindarov dẫn trước D. Gukesh 5,0 - 3,0 sau ván 8 Cờ vua Thế giới; Tiger Woods đánh 77 gậy ngày tái xuất sau 867 ngày; Judd Trump thắng 6-2 hẹn đấu Ronnie O'Sullivan ở tứ kết UK Championship; Sacramento Kings sa thải HLV Doug Christie sau khởi đầu 2-19.",
        "Bóng đá Việt Nam & Khu vực: Phnom Penh Crown tạo cột mốc lịch sử cho Campuchia tại Cúp C2 châu Á; FIFA công bố hai tuyển thủ U17 Việt Nam đạt tốc độ 33,8 km/h; Hàn Quốc bổ nhiệm HLV Roberto Moreno chạm trán tuyển Việt Nam ở Asian Cup 2027; HLV Park Hang-seo gửi thư cho Madam Pang thúc đẩy đưa VAR vào Thai League 2.",
        "Đại hội Thể thao toàn quốc 2026: Đoàn TP.HCM chạm mốc 154 huy chương vàng bỏ xa Hà Nội 29 huy chương vàng; bóng chuyền nữ TP.HCM thắng sốc Ninh Bình 3-1; tượng đài điền kinh Quách Thị Lan giải nghệ sau 16 năm; MMA Việt Nam lần đầu tranh 10 bộ huy chương Đại hội toàn quốc.",
    ]

    hashtags = [
        "#DiemDoc",
        "#DiemDocTheThao",
        "#TinTheThao",
        "#NgoaiHangAnh",
        "#ManUtd",
        "#Barcelona",
        "#Dortmund",
        "#Tottenham",
        "#U17WorldCup",
        "#U17VietNam",
        "#DaiHoiTheThaoToanQuoc2026",
        "#BoiLoiTheGioi",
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
