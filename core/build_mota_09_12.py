# -*- coding: utf-8 -*-
"""
build_mota_09_12.py — Sinh mô tả YouTube chuẩn 2 phần `outputs/09.12.2026/mota.txt`
từ dữ liệu chapters thực tế và module xuất bản trung tâm `publisher.write_mota_16x9`.
Đồng nhất 100% 3 Option tiêu đề với bộ 3 Thumbnail 16:9 thiết kế riêng.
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

DAY_STR = "09.12.2026"
OUT_DIR = ROOT / "outputs" / DAY_STR
CHAPTERS_FILE = OUT_DIR / "_preview_v2" / "chapters_09_12.json"


def main() -> None:
    if CHAPTERS_FILE.exists():
        raw = json.loads(CHAPTERS_FILE.read_text(encoding="utf-8"))
        chapters: List[Tuple[str, str]] = [
            (c["time"], c["label"]) for c in raw.get("chapters", [])
        ]
    else:
        th = json.loads((OUT_DIR / "thethao.json").read_text(encoding="utf-8"))
        chapters = [("00:00", "Mở đầu bản tin thể thao 09/12")]
        for it in th:
            chapters.append(("00:00", it.get("title") or it.get("group") or ""))

    # Đồng nhất 100% với bộ 3 Thumbnail A/B/C (Sentence Case, <= 100 ký tự kèm hậu tố | Điểm Đọc 09/12)
    titles_abc = [
        "Barcelona hạ Man City, Bayern thua sốc 3-5 & TP.HCM dẫn đầu Đại hội",
        "Man City gục ngã tại Camp Nou, Bayern thủng 5 bàn & Lê Quang Liêm giành HCV",
        "Đêm sốc Champions League: Bayern thảm bại, Man Utd thoát thua & Ronaldo đen đủi",
    ]

    intro_paragraphs = [
        (
            "Bản tin Điểm Đọc Thể Thao ngày 09/12/2026 cập nhật toàn cảnh những diễn biến nóng nhất "
            "của bóng đá và thể thao Việt Nam cùng quốc tế: Barcelona đánh bại Man City tại Camp Nou, "
            "Bayern Munich thảm bại 3-5 trước Slavia Prague ngay trên sân nhà, Man Utd hòa hú vía RB Leipzig, "
            "PSG thoát thua Aston Villa phút 88, Al Nassr thắng Al Gharafa trong ngày thi đấu trớ trêu của Ronaldo, "
            "ván 12 Vua cờ Thế giới 2026, Declan Rice gia hạn với Arsenal, McLaren kháng cáo FIA, "
            "Đại hội Thể thao toàn quốc 2026, Shopee Cup, cờ tướng Cúp Bát Hùng và Billiards World Cup Ai Cập."
        )
    ]

    highlight_bullets = [
        "Đêm điên rồ lượt 6 Champions League: Barcelona hạ Man City 2-1 nhờ bàn thắng của Fermín López (34') và Raphinha (78') sau pha gỡ hòa của Haaland (73') để vươn lên đỉnh bảng với 15 điểm; Bayern Munich thiếu Kane và Musiala thảm bại 3-5 trước Slavia Prague tại Allianz Arena, đứt mạch 40 trận bất bại sân nhà từ năm 2013; Man Utd hứng chịu 28 cú sút vẫn hòa RB Leipzig 1-1; PSG giữ mạch bất bại nhờ bàn gỡ phút 88 của Willian Pacho trên sân Aston Villa.",
        "Châu Á, Cờ vua & Bóng đá Anh: Al Nassr thắng Al Gharafa 3-1 tại AFC Champions League Elite trong ngày Ronaldo bỏ lỡ cơ hội, phá bóng thành kiến tạo cho đối thủ và bị đàn em Rakan Al-Ghamdi vô tình nẫng cơ hội ghi bàn thứ 989; đúng sinh nhật tuổi 21, Javokhir Sindarov thí hậu hạ Gukesh sau 33 nước ở ván 12 Vua cờ Thế giới 2026 để dẫn 7-5; Declan Rice gia hạn với Arsenal đến 2031 nhận lương 350000 bảng/tuần; Ruben Amorim cân bằng kỷ lục 74 năm cùng AC Milan; Mourinho trêu Man City về huy chương 2018.",
        "F1, Điền kinh & Thế giới đa môn: McLaren nộp đơn kháng cáo FIA đòi lại ngôi hạng 3 và 7,7 triệu bảng vụ phạt Lando Norris; làng điền kinh bàng hoàng trước vụ nữ VĐV 20 tuổi người Ethiopia Frehiwot Gesese bị sát hại tại nhà riêng; Lionel Messi trải lòng về nỗi đau mất cha và cân nhắc giải nghệ từng năm một; Chủ tịch IOC Kirsty Coventry phản đối trừng phạt VĐV vì xung đột chính trị; tỷ phú thừa kế Walmart dẫn đầu thương vụ mua đội NBA Las Vegas giá 10,5 tỷ USD.",
        "Thể thao Việt Nam & Khu vực: Đoàn TP.HCM chạm mốc 179 HCV, Hà Nội bứt phá lên 154 HCV cùng hàng loạt kỷ lục cử tạ của Quàng Thị Tâm và Nguyễn Hữu Cường tại Đại hội Thể thao toàn quốc 2026; Lê Quang Liêm giành HCV cờ nhanh đôi nam nữ; xác định 4 cặp bán kết bóng chuyền nam nữ ngày 9/12 giữa TP.HCM, Quân Đội, Tây Ninh, Hà Nội, CAND và Ninh Bình; CLB Công an TP.HCM tự tin đấu Tampines Rovers tại Shopee Cup; Nguyễn Thành Bảo thắng cả 3 cao thủ cờ tướng Trung Quốc; Phạm Quốc Thuận vào vòng loại 4 Billiards World Cup Ai Cập.",
    ]

    hashtags = [
        "#DiemDoc",
        "#DiemDocTheThao",
        "#TinTheThao",
        "#ChampionsLeague",
        "#Barcelona",
        "#ManCity",
        "#BayernMunich",
        "#ManUtd",
        "#Ronaldo",
        "#DaiHoiTheThaoToanQuoc2026",
        "#LeQuangLiem",
        "#ShopeeCup",
    ]

    out_path = publisher.write_mota_16x9(
        out_path=OUT_DIR / "mota.txt",
        titles_abc=titles_abc,
        video_type="daily_digest",
        day_str=DAY_STR,
        intro_paragraphs=intro_paragraphs,
        highlight_bullets=highlight_bullets,
        chapters=chapters,
        sources_line="📰 Nguồn tổng hợp & đối chiếu: Thanh Niên, Tuổi Trẻ, VnExpress, Dân Trí, BBC Sport, Sky Sports, The Guardian, ESPN.",
        hashtags=hashtags,
    )
    print(f"[ok] Đã xuất mô tả SEO chuẩn 2 phần: {out_path}")


if __name__ == "__main__":
    main()
