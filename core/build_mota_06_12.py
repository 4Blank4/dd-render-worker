# -*- coding: utf-8 -*-
"""
build_mota_06_12.py — Sinh mô tả YouTube chuẩn 2 phần `outputs/06.12.2026/mota.txt`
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

DAY_STR = "06.12.2026"
OUT_DIR = ROOT / "outputs" / DAY_STR
CHAPTERS_FILE = OUT_DIR / "_preview_v2" / "chapters_06_12.json"


def main() -> None:
    if CHAPTERS_FILE.exists():
        raw = json.loads(CHAPTERS_FILE.read_text(encoding="utf-8"))
        chapters: List[Tuple[str, str]] = [
            (c["time"], c["label"]) for c in raw.get("chapters", [])
        ]
    else:
        th = json.loads((OUT_DIR / "thethao.json").read_text(encoding="utf-8"))
        chapters = [("00:00", "Mở đầu bản tin thể thao 06/12")]
        for it in th:
            chapters.append(("00:00", it.get("title") or it.get("group") or ""))

    # Đồng nhất 100% với bộ 3 Thumbnail A/B/C (Sentence Case, <= 100 ký tự kèm hậu tố | Điểm Đọc 06/12)
    titles_abc = [
        "CĐV Man Utd chặn xe Pochettino, Chelsea thắng Liverpool 3-0, HAGL thua sốc",
        "Bão biểu tình ở Carrington, Chelsea vùi dập Liverpool, biến động đáy bảng V-League",
        "Man Utd vượt bão biểu tình, Man City sảy chân phút 88, Thể Công rơi xuống đáy bảng",
    ]

    intro_paragraphs = [
        (
            "Bản tin Điểm Đọc Thể Thao ngày 06/12/2026 tổng hợp toàn cảnh những diễn biến nóng nhất "
            "của bóng đá và thể thao Việt Nam cùng quốc tế: Ngoại hạng Anh vòng 14, La Liga, Serie A, Bundesliga, "
            "Công thức 1 GP Abu Dhabi, Snooker UK Championship, Bơi ngắn Thế giới Bắc Kinh, UFC Riyadh, "
            "Vòng loại World Cup nữ 2027, Golf Hero World Challenge, V-League 2026-2027, Giải hạng nhất quốc gia "
            "và Đại hội Thể thao toàn quốc 2026."
        )
    ]

    highlight_bullets = [
        "Ngoại hạng Anh vòng 14 bùng nổ kịch tính: Hơn 100 CĐV Man Utd chặn xe buýt tại Carrington khiến trận gặp Coventry hoãn 95 phút, trước khi thầy trò HLV Mauricio Pochettino thắng 3-1 và Bruno Fernandes chạm mốc lịch sử 76 bàn - 76 kiến tạo; Chelsea đè bẹp 10 người Liverpool 3-0 sau 21 năm chờ đợi; Man City bị Brentford cầm hòa 1-1 đúng mốc 87 phút 49 giây; Aston Villa ngược dòng gỡ hòa Crystal Palace 3-3 từ thế thua 0-3.",
        "Bóng đá châu Âu & Thế giới: Raphinha cán mốc 100 bàn cho Barcelona trong chiến thắng Celta Vigo 4-1; Inter Milan gỡ hòa 4-4 sau khi bị Frosinone dẫn 4-1; Napoli thua sốc Lecce 0-1; Patrik Schick lập hat-trick 12 phút cuối đưa Bayer Leverkusen lên nhì bảng Bundesliga; tuyển nữ Anh và Cộng hòa Ireland giành vé dự World Cup nữ 2027.",
        "Thể thao quốc tế đa môn: Tay đua trẻ Isack Hadjar giành pole đầu tiên tại F1 GP Abu Dhabi; Wu Yize vươn lên số 1 thế giới gặp Judd Trump ở chung kết Snooker UK Championship; Léon Marchand phá kỷ lục thế giới thứ 4 tại Bắc Kinh; Roman Kopylov bất ngờ đánh bại Israel Adesanya ở UFC Riyadh; làng võ thương tiếc võ sĩ Janusz Magdon qua đời ở tuổi 38; Tiger Woods đánh 73 gậy vòng 3 Hero World Challenge.",
        "Bóng đá & Thể thao Việt Nam: TP.Đồng Nai thắng sốc HAGL 2-0 tại Pleiku, đẩy Thể Công Viettel xuống đáy bảng V-League; tân binh Bắc Ninh thắng Hồng Lĩnh Hà Tĩnh 3-1; AFC cải tổ vòng loại U17 châu Á từ năm 2028 mở cơ hội cho U17 Việt Nam; khép lại 10 trận chung kết MMA lịch sử tại Đại hội 2026 và đoàn TP.HCM chạm mốc 163 HCV; Team Flash giành vé vào chung kết tổng PUBG Mobile thế giới.",
    ]

    hashtags = [
        "#DiemDoc",
        "#DiemDocTheThao",
        "#TinTheThao",
        "#NgoaiHangAnh",
        "#ManUtd",
        "#Chelsea",
        "#ManCity",
        "#Barcelona",
        "#VLeague",
        "#HoangAnhGiaLai",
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
        sources_line="📰 Nguồn tổng hợp & đối chiếu: Thanh Niên, Tuổi Trẻ, VnExpress, Dân Trí, BBC Sport, Sky Sports, The Guardian.",
        hashtags=hashtags,
    )
    print(f"[ok] Đã xuất mô tả SEO chuẩn 2 phần: {out_path}")


if __name__ == "__main__":
    main()
