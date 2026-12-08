# -*- coding: utf-8 -*-
"""
build_mota_08_12.py — Sinh mô tả YouTube chuẩn 2 phần `outputs/08.12.2026/mota.txt`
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

DAY_STR = "08.12.2026"
OUT_DIR = ROOT / "outputs" / DAY_STR
CHAPTERS_FILE = OUT_DIR / "_preview_v2" / "chapters_08_12.json"


def main() -> None:
    if CHAPTERS_FILE.exists():
        raw = json.loads(CHAPTERS_FILE.read_text(encoding="utf-8"))
        chapters: List[Tuple[str, str]] = [
            (c["time"], c["label"]) for c in raw.get("chapters", [])
        ]
    else:
        th = json.loads((OUT_DIR / "thethao.json").read_text(encoding="utf-8"))
        chapters = [("00:00", "Mở đầu bản tin thể thao 08/12")]
        for it in th:
            chapters.append(("00:00", it.get("title") or it.get("group") or ""))

    # Đồng nhất 100% với bộ 3 Thumbnail A/B/C (Sentence Case, <= 100 ký tự kèm hậu tố | Điểm Đọc 08/12)
    titles_abc = [
        "Lãnh đạo Man City nguy cơ bị cấm, Bezos mua cổ phần Liverpool & U17 World Cup",
        "CĐV tới nhà CEO Man Utd, âm mưu bắt cóc Mbappe & Thể Công Viettel hòa kịch tính",
        "Sóng gió hai đội thành Manchester, Tây Ban Nha ngược dòng U17 & Đại hội 2026",
    ]

    intro_paragraphs = [
        (
            "Bản tin Điểm Đọc Thể Thao ngày 08/12/2026 cập nhật toàn cảnh những diễn biến nóng nhất "
            "của bóng đá và thể thao Việt Nam cùng quốc tế: Cơ quan Quản lý Bóng đá Độc lập Anh mở hồ sơ "
            "điều tra lãnh đạo Man City, thương vụ cổ phần Liverpool, sóng gió thượng tầng tại Man Utd, "
            "bốc thăm vòng 3 Cúp FA, tứ kết U17 World Cup 2026, lượt 6 Champions League, Vua cờ Thế giới 2026, "
            "F1 hậu Abu Dhabi GP, MLB, V-League vòng 10, Shopee Cup, Billiards World Cup Ai Cập và Đại hội Thể thao toàn quốc 2026."
        )
    ]

    highlight_bullets = [
        "Bóng đá Anh rung chuyển: Cơ quan Quản lý Bóng đá Độc lập Anh (IFR) chính thức đánh giá tư cách Chủ tịch Khaldoon Al Mubarak, CEO Ferran Soriano và thành viên HĐQT Simon Pearce của Man City sau phán quyết 958 trang; liên minh có Jeff Bezos được phê duyệt mua 38% cổ phần Liverpool trị giá khoảng 2 tỷ bảng kèm quyền mua đứt; cổ động viên tìm tới nhà riêng CEO Man Utd Omar Berrada giữa tin đồn liên minh Saudi Arabia hỏi mua trị giá 10 tỷ USD; vòng 3 Cúp FA đưa Man Utd đụng Chelsea.",
        "Tứ kết U17 World Cup 2026 & Thế giới: U17 Nhật Bản áp đảo hiệp một vẫn thua U17 Pháp 0-1 bởi bàn phút 85 của Noah Loufoundou, khiến châu Á hơn 30 năm vắng bóng bán kết; ba cặp tứ kết còn lại đều định đoạt trên chấm luân lưu với tấm vé đi tiếp cho U17 Tây Ban Nha, Ý và Senegal; cảnh sát Pháp phá âm mưu bắt cóc Kylian Mbappé chỉ đạo từ nhà tù Villepinte; trước thềm lượt 6 Champions League chứng kiến Barcelona chạm trán Man City.",
        "Thể thao quốc tế đa môn: Đương kim vô địch Gukesh Dommaraju hạ Javokhir Sindarov sau 68 nước ở ván 11 Vua cờ Thế giới 2026 để rút ngắn tỷ số còn 5-6; hai cầu thủ MLB Emmanuel Clase và Luis Ortiz bị kết tội trong đường dây cá độ hơn 400000 USD; Max Verstappen bỏ chạy thử F1 và chê thẳng xe 2026; Rangers thắng Hibernian 2-1 đòi ngôi đầu Scotland giữa đêm VAR hỗn loạn.",
        "Bóng đá & Thể thao Việt Nam: Thể Công Viettel hòa tranh cãi SHB Đà Nẵng 1-1, nối dài chuỗi 15 trận không thắng dù tạm thoát đáy bảng; Quang Hải chỉ bị chuột rút giữa nỗi lo bóng đá Việt Nam sa sút điểm số AFC; CLB Công an TP.HCM sang Singapore quyết thắng Tampines Rovers; đoàn TP.HCM chạm mốc 175 HCV tại Đại hội 2026, Trần Minh Trí phá kỷ lục cử đẩy 176 kg, Thanh Thúy đưa bóng chuyền nữ Tây Ninh vào bán kết và cơ thủ Nguyễn Đình Quốc tung sê-ri 17 điểm ở World Cup Ai Cập.",
    ]

    hashtags = [
        "#DiemDoc",
        "#DiemDocTheThao",
        "#TinTheThao",
        "#ManCity",
        "#Liverpool",
        "#ManUtd",
        "#U17WorldCup2026",
        "#ChampionsLeague",
        "#VLeague",
        "#TheCongViettel",
        "#DaiHoiTheThaoToanQuoc2026",
        "#BilliardsVietNam",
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
