# -*- coding: utf-8 -*-
"""
build_mota_05_12.py — Sinh mô tả YouTube chuẩn 2 phần `outputs/05.12.2026/mota.txt`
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

DAY_STR = "05.12.2026"
OUT_DIR = ROOT / "outputs" / DAY_STR
CHAPTERS_FILE = OUT_DIR / "_preview_v2" / "chapters_05_12.json"


def main() -> None:
    if CHAPTERS_FILE.exists():
        raw = json.loads(CHAPTERS_FILE.read_text(encoding="utf-8"))
        chapters: List[Tuple[str, str]] = [
            (c["time"], c["label"]) for c in raw.get("chapters", [])
        ]
    else:
        th = json.loads((OUT_DIR / "thethao.json").read_text(encoding="utf-8"))
        chapters = [("00:00", "Mở đầu bản tin thể thao 05/12")]
        for it in th:
            chapters.append(("00:00", it.get("title") or it.get("group") or ""))

    # Đồng nhất 100% với bộ 3 Thumbnail A/B/C (Sentence Case, <= 100 ký tự kèm hậu tố | Điểm Đọc 05/12)
    titles_abc = [
        "Man City nguy cơ bị trừ 60 điểm, cha con Ronaldo cùng nổ súng, tin mới thầy Kim",
        "Rò rỉ án trừ 60 điểm Man City, U17 Nhật Bản gây sốc và Ronaldo chạm mốc 988 bàn",
        "Beckham được tiến cử mua Man Utd, Roma đứt mạch bất bại và Nam Định bị cầm hòa",
    ]

    intro_paragraphs = [
        (
            "Bản tin Điểm Đọc Thể Thao ngày 05/12/2026 cập nhật toàn cảnh những diễn biến nóng nhất "
            "của bóng đá và thể thao Việt Nam cùng quốc tế: Ngoại hạng Anh, Saudi Pro League, U17 World Cup 2026, "
            "Serie A, Bundesliga, La Liga, Giải Vô địch Cờ vua Thế giới FIDE, Bơi ngắn Thế giới Bắc Kinh, "
            "Snooker UK Championship, Công thức 1 GP Abu Dhabi, Zuffa Boxing 14, Golf Hero World Challenge, "
            "V-League 2026-2027 và Đại hội Thể thao toàn quốc 2026."
        )
    ]

    highlight_bullets = [
        "Bóng đá châu Âu & Thế giới: Rò rỉ kịch bản Man City bị trừ tới 60 điểm trong vụ 115 cáo buộc tài chính; HLV Enzo Maresca yêu cầu công khai băng ghi âm VAR trận gặp Arsenal; cha con Cristiano Ronaldo cùng ghi bàn trong một ngày với cột mốc 988 bàn của CR7; U17 World Cup xác định đủ 8 đội vào tứ kết; Pochettino thừa nhận CĐV Man Utd mất niềm tin trong khi Sheringham tiến cử David Beckham mua lại CLB; Bologna thắng AS Roma 1-0; Bayern Munich thắng Paderborn 1-0; Arda Güler bùng nổ tại Real Madrid.",
        "Thể thao thế giới đa môn: Javokhir Sindarov hòa ván 9 dẫn trước Gukesh 5,5 - 3,5 giữa lúc Chủ tịch FIDE Timur Turlov bị SEC kiện; Lani Pallister lập hat-trick HCV bơi tự do tại Bắc Kinh; Judd Trump thắng Ronnie O'Sullivan 6-4 khi 3 cơ thủ Trung Quốc làm nên lịch sử tại UK Championship; Lando Norris nhanh hơn Max Verstappen ở buổi tập F1 Abu Dhabi; cựu vương Charles Martin gây bê bối cắn đối thủ tại Zuffa Boxing 14; Tiger Woods đánh 75 gậy vòng 2 Hero World Challenge.",
        "Bóng đá Việt Nam & Khu vực: Công an TP.HCM cầm hòa Thép Xanh Nam Định 1-1 ngày ra mắt HLV Phùng Thanh Phương; Công Phượng cùng CLB Đồng Nai đối đầu HAGL tại Pleiku; bóng đá Việt Nam đứng trước nguy cơ vắng AFC Champions League Elite 2 mùa liên tiếp; báo Hàn Quốc tiết lộ VFF cân nhắc gia hạn 1 năm và tách vai trò U23 cho HLV Kim Sang Sik.",
        "Đại hội Thể thao toàn quốc 2026: Đoàn TP.HCM chạm mốc 161 HCV bỏ xa Hà Nội 32 HCV; U21 Công an Nhân dân gặp U21 Quân Đội ở chung kết bóng đá nam; bóng chuyền nữ Hà Nội ngược dòng thắng Tây Ninh của Thanh Thúy 3-1; hai cua rơ 20 tuổi người Lào Cai giành 3 HCV xe đạp địa hình; môn pickleball lần đầu chính thức khởi tranh.",
    ]

    hashtags = [
        "#DiemDoc",
        "#DiemDocTheThao",
        "#TinTheThao",
        "#NgoaiHangAnh",
        "#ManCity",
        "#ManUtd",
        "#CristianoRonaldo",
        "#U17WorldCup",
        "#VLeague",
        "#KimSangSik",
        "#DaiHoiTheThaoToanQuoc2026",
        "#CoVuaTheGioi",
    ]

    out_path = publisher.write_mota_16x9(
        out_path=OUT_DIR / "mota.txt",
        titles_abc=titles_abc,
        video_type="daily_digest",
        day_str=DAY_STR,
        intro_paragraphs=intro_paragraphs,
        highlight_bullets=highlight_bullets,
        chapters=chapters,
        sources_line="📰 Nguồn tổng hợp & đối chiếu: Thanh Niên, Tuổi Trẻ, VnExpress, Dân Trí, BBC Sport, Sky Sports, The Guardian.",
        hashtags=hashtags,
    )
    print(f"[ok] Đã xuất mô tả SEO chuẩn 2 phần: {out_path}")


if __name__ == "__main__":
    main()
