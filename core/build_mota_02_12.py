# -*- coding: utf-8 -*-
"""
build_mota_02_12.py — Sinh mô tả YouTube chuẩn 2 phần `outputs/02.12.2026/mota.txt`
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

DAY_STR = "02.12.2026"
OUT_DIR = ROOT / "outputs" / DAY_STR
CHAPTERS_FILE = OUT_DIR / "_preview_v2" / "chapters_02_12.json"


def main() -> None:
    if not CHAPTERS_FILE.exists():
        raise FileNotFoundError(f"Chưa có file chapters: {CHAPTERS_FILE}")
    raw = json.loads(CHAPTERS_FILE.read_text(encoding="utf-8"))

    chapters: List[Tuple[str, str]] = [
        (c["time"], c["label"]) for c in raw.get("chapters", [])
    ]

    # Đồng nhất 100% với bộ 3 Thumbnail A/B/C
    titles_abc = [
        "Công an Hà Nội thua đậm 0-5 trước Kashiwa Reysol ở Cúp C1 châu Á",
        "CAHN thua 0-5, nữ TP.HCM lập cú ăn ba và Man Utd sa thải giám đốc",
        "CAHN thảm bại ở Nhật Bản và biến động lớn tại Man Utd",
    ]

    intro_paragraphs = [
        (
            "Bản tin Điểm Đọc Thể Thao ngày 02/12/2026 tổng hợp toàn cảnh những diễn biến nóng nhất "
            "của thể thao Việt Nam và thế giới: AFC Champions League Elite, Đại hội Thể thao toàn quốc 2026, "
            "Ngoại hạng Anh, U17 World Cup 2026, vòng play-off World Cup nữ 2027, bóng chày MLB, bơi lội thế giới, "
            "cờ vua FIDE, billiards carom 3 băng và các giải đấu quốc tế."
        )
    ]

    highlight_bullets = [
        "Bóng đá Việt Nam & Châu Á: Công an Hà Nội thua Kashiwa Reysol 0-5 sau tấm thẻ đỏ phút 21 của Hoàng Văn Toản; HLV Mano Polking khẳng định CAHN vẫn nắm quyền tự quyết Top 8 trước hai lượt cuối đầu năm 2027; Nguyễn Xuân Son xếp hạng 28 Quả Bóng Vàng châu Á 2026.",
        "Đại hội Thể thao toàn quốc 2026: CLB nữ TP.HCM thắng Thái Nguyên 4-2 trên chấm luân lưu để đoạt HCV sau 8 năm và lập cú ăn ba lịch sử; U21 TP.HCM bị loại ở bảng A trong khi Quân Đội, Hà Nội, CAND và Nghệ An vào bán kết bóng đá nam; Nguyễn Thị Oanh hoàn tất hat-trick HCV, Ngần Ngọc Nghĩa và Lê Thị Cẩm Tú phá kỷ lục 200m, TP.HCM cán mốc 144 HCV; Phạm Quang Huy giành 5 HCV bắn súng; quần vợt TP.HCM thắng 5/7 HCV và bóng chuyền nữ Quân Đội ngược dòng hạ Hà Nội 3-2.",
        "Ngoại hạng Anh & Bóng đá châu Âu: Manchester United sa thải giám đốc bóng đá Jason Wilcox giữa lúc siêu máy tính dự đoán 54% nguy cơ xuống hạng; Coventry City của HLV Frank Lampard hạ Ipswich 2-0; bóng đá Anh công bố thí điểm HLV khiếu nại trọng tài từ vòng 1/8 EFL Trophy; Neymar tiết lộ từng bị buộc rời PSG vì rạn nứt với Kylian Mbappé; Xabi Alonso nhắc nhở Wesley Fofana còn José Mourinho bênh vực Jude Bellingham.",
        "Thế giới đa môn: Xác định đủ 16 đội vòng 1/8 U17 World Cup 2026 cùng vụ xô xát Croatia – Uruguay; tuyển nữ Anh thắng Ukraine 4-0 ở play-off World Cup nữ 2027; giải bóng chày MLB chính thức đình công toàn giải; kình ngư Lani Pallister phá kỷ lục thế giới 400m tự do bể ngắn; làng thể thao thế giới tưởng niệm võ sĩ Sho Sekihara và huyền thoại NFL Haloti Ngata.",
    ]

    hashtags = [
        "#DiemDoc",
        "#DiemDocTheThao",
        "#TinTheThao",
        "#CongAnHaNoi",
        "#AFCChampionsLeague",
        "#DaiHoiTheThaoToanQuoc2026",
        "#ManUtd",
        "#NgoaiHangAnh",
        "#Neymar",
        "#U17WorldCup2026",
        "#MLB",
        "#LeQuangLiem",
    ]

    out_path = publisher.write_mota_16x9(
        out_path=OUT_DIR / "mota.txt",
        titles_abc=titles_abc,
        video_type="daily_digest",
        day_str=DAY_STR,
        intro_paragraphs=intro_paragraphs,
        highlight_bullets=highlight_bullets,
        chapters=chapters,
        sources_line="📰 Nguồn tổng hợp & đối chiếu: Thanh Niên, VnExpress, Tuổi Trẻ, Dân Trí, BBC Sport, ESPN, Sky Sports, The Guardian.",
        hashtags=hashtags,
    )
    print(f"[ok] Đã xuất mô tả SEO chuẩn 2 phần: {out_path}")


if __name__ == "__main__":
    main()
