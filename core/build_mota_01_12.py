# -*- coding: utf-8 -*-
"""
build_mota_01_12.py — Sinh mô tả YouTube chuẩn 2 phần `outputs/01.12.2026/mota.txt`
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

DAY_STR = "01.12.2026"
OUT_DIR = ROOT / "outputs" / DAY_STR
CHAPTERS_FILE = OUT_DIR / "_preview_v2" / "chapters_01_12.json"


def main() -> None:
    if not CHAPTERS_FILE.exists():
        raise FileNotFoundError(f"Chưa có file chapters: {CHAPTERS_FILE}")
    raw = json.loads(CHAPTERS_FILE.read_text(encoding="utf-8"))

    chapters: List[Tuple[str, str]] = [
        (c["time"], c["label"]) for c in raw.get("chapters", [])
    ]

    # Đồng nhất 100% với bộ 3 Thumbnail A/B/C
    titles_abc = [
        "Báo động đỏ tại Man Utd, Pochettino cảnh báo nguy cơ xuống hạng",
        "Sindarov hạ Vua cờ 25 nước, Neymar cán mốc 500 bàn và CAHN đấu đại gia Nhật",
        "CAHN quyết đấu Kashiwa Reysol và Inter Miami của Messi bị loại",
    ]

    intro_paragraphs = [
        (
            "Bản tin Điểm Đọc Thể Thao ngày 01/12/2026 tổng hợp toàn cảnh những diễn biến nóng nhất "
            "của thể thao Việt Nam và thế giới: AFC Champions League Elite, V-League 2026-2027, "
            "U17 World Cup 2026, Đại hội Thể thao toàn quốc 2026, Giải Vô địch Cờ vua Thế giới, "
            "Ngoại hạng Anh, Serie A, La Liga, Bundesliga, MLS Cup Playoffs và Esports quốc tế."
        )
    ]

    highlight_bullets = [
        "Bóng đá Việt Nam & Khu vực: CLB Công an Hà Nội đối đầu á quân Nhật Bản Kashiwa Reysol lúc 17h00 hôm nay tại AFC Champions League Elite; CLB Công an TP.HCM chia tay HLV Arthur Diles sau bốn thất bại liên tiếp; siêu phẩm giật gót của Lê Sỹ Bách vào Top 10 bàn đẹp vòng bảng U17 World Cup; U17 Việt Nam đạt trung bình 109,9 km mỗi trận, chạy nhiều hơn cả Tây Ban Nha lẫn Argentina.",
        "Đại hội Thể thao toàn quốc 2026: Đoàn TP.HCM chạm mốc 133 HCV và Hà Nội bứt phá lên 116 HCV; cặp song sinh Việt kiều Thảo My - Thảo Vy giúp bóng rổ nữ TP.HCM thắng Hà Nội 86-64 giành HCV bốn kỳ liên tiếp; Trần Thị Thanh Thúy tỏa sáng đưa bóng chuyền nữ Tây Ninh thắng ngược Quân Đội 3-2; Đoàn Minh Kiệt đoạt HCV carom 3 băng; cung thủ Lộc Thị Đào giành 4 HCV và phá kỷ lục đại hội.",
        "Ngoại hạng Anh & Bóng đá Mỹ: Báo động đỏ tại Manchester United khi rơi xuống hạng 19 và HLV Mauricio Pochettino cảnh báo nguy cơ xuống hạng; Manchester City gửi khiếu nại năm tình huống trọng tài tới Pro Ref sau trận hòa Arsenal 2-2; Chelsea kiên nhẫn ủng hộ HLV Xabi Alonso; Inter Miami của Lionel Messi bị Columbus Crew loại ngay vòng 1 MLS Cup Playoffs.",
        "Bóng đá châu Âu & Thế giới: Neymar ghi cú đúp giúp Santos thắng Vitória 3-2 để vượt cột mốc 500 bàn thắng sự nghiệp; AC Milan thắng Cagliari 1-0, Atalanta vượt qua Lecce 2-1, Espanyol hòa Getafe 0-0; Cristiano Ronaldo lần đầu tập luyện cùng con trai tại Al Nassr; Mario Vuskovic tái xuất sau 4 năm án phạt doping giúp Hamburg hòa Bayern Munich 0-0.",
        "Cờ vua & Các môn khác: Javokhir Sindarov hạ Gukesh Dommaraju chỉ sau 25 nước đi ở ván 6 giải Vua cờ 2026 để nâng tỷ số lên 4-2; 8 đội đầu tiên vào vòng 1/8 U17 World Cup lộ diện; Esports Việt Nam hụt chức vô địch Free Fire thế giới dù P Esports dẫn đầu điểm số; HLV Park Hang Seo bất bại 8 trận cùng Kanchanaburi Power FC.",
    ]

    hashtags = [
        "#DiemDoc",
        "#DiemDocTheThao",
        "#TinTheThao",
        "#ManUtd",
        "#CongAnHaNoi",
        "#AFCChampionsLeague",
        "#NgoaiHangAnh",
        "#Neymar",
        "#Messi",
        "#VuaCo2026",
        "#U17WorldCup2026",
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
        sources_line="📰 Nguồn tổng hợp & đối chiếu: Thanh Niên, VnExpress, Tuổi Trẻ, Dân Trí, BBC Sport, Sky Sports, The Guardian.",
        hashtags=hashtags,
    )
    print(f"[ok] Đã xuất mô tả SEO chuẩn 2 phần: {out_path}")


if __name__ == "__main__":
    main()
