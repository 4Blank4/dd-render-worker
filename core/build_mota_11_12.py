# -*- coding: utf-8 -*-
"""
build_mota_11_12.py — Sinh mô tả YouTube chuẩn 2 phần `outputs/11.12.2026/mota.txt`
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

DAY_STR = "11.12.2026"
OUT_DIR = ROOT / "outputs" / DAY_STR
CHAPTERS_FILE = OUT_DIR / "_preview_v2" / "chapters_11_12.json"
FALLBACK_CHAPTERS_FILE = OUT_DIR / "chapters.json"


def _load_chapters() -> List[Tuple[str, str]]:
    for cf in (CHAPTERS_FILE, FALLBACK_CHAPTERS_FILE):
        if cf.exists():
            raw = json.loads(cf.read_text(encoding="utf-8"))
            ch = raw.get("chapters", raw) if isinstance(raw, dict) else raw
            if isinstance(ch, list) and ch:
                return [(c["time"], c["label"]) for c in ch]
    th = json.loads((OUT_DIR / "thethao.json").read_text(encoding="utf-8"))
    out: List[Tuple[str, str]] = [("00:00", "Nhập cuộc & Tâm điểm thể thao 11.12.2026")]
    for it in th:
        out.append(("00:00", it.get("title") or it.get("group") or ""))
    return out


def main() -> None:
    chapters = _load_chapters()

    # Đồng nhất 100% với bộ 3 Thumbnail A/B/C (Sentence Case, <= 100 ký tự kèm hậu tố | Điểm Đọc 11/12)
    titles_abc = [
        "AC Milan hạ Sunderland 3-0, chung kết U17 World Cup & CAHN thoát thua phút bù",
        "Man Utd sắp sang Việt Nam đấu PSG? Fury từ chối bắt tay Joshua & Sindarov vô địch",
        "Địa chấn Europa League, Juventus lên đỉnh & Quyết Chiến suýt hạ số 1 thế giới",
    ]

    intro_paragraphs = [
        (
            "Bản tin Điểm Đọc Thể Thao ngày 11/12/2026 cập nhật toàn cảnh những diễn biến nóng nhất "
            "của bóng đá và thể thao Việt Nam cùng quốc tế: AC Milan thắng đậm Sunderland 3-0 tại San Siro "
            "sau màn đổ bộ 23 năm chờ đợi, Bournemouth đứt mạch toàn thắng trước Viktoria Plzeň (2-3), "
            "Juventus thắng 5-1 để độc chiếm ngôi đầu Europa League, Ajax thua sốc Sint-Truiden 0-2, "
            "Brighton đánh rơi chiến thắng trước Monaco (2-2), xác định cặp chung kết U17 World Cup 2026 "
            "giữa Italy và Tây Ban Nha, Aston Villa gia hạn hợp đồng HLV Unai Emery tới năm 2031, "
            "FIFA dừng trao giải Hòa bình 2026, Athletic Bilbao vạch mặt Real Madrid TV, nghiên cứu MND ở cầu thủ Anh, "
            "Javokhir Sindarov đăng quang Vua cờ thứ 19, Tyson Fury từ chối bắt tay Anthony Joshua tại lễ cân nặng, "
            "McLaren kháng cáo 7,7 triệu bảng cho Lando Norris, bê bối bán độ UFC, ATP cắt giảm nội dung đánh đôi, "
            "BWF World Tour Finals ngày 2, Man Utd hẹn sang Việt Nam đấu PSG hè 2027, Công an Hà Nội hòa Svay Rieng 1-1 phút 90+1, "
            "Trần Quyết Chiến vào vòng 1/8 World Cup billiards Ai Cập, Đại hội Thể thao toàn quốc 2026, "
            "Lê Quang Liêm, tuyển cờ tướng Việt Nam vô địch tại Trung Quốc và lần đầu thành lập U23 nữ Việt Nam."
        )
    ]

    highlight_bullets = [
        "Đêm biến động Europa League & Conference League: AC Milan định đoạt chiến thắng 3-0 trước Sunderland ngay trong hiệp một ở San Siro; Bournemouth nhận thất bại đầu tiên 2-3 trước Viktoria Plzeň ngay trên sân nhà; Juventus đè bẹp Hapoel Beer-Sheva 5-1 để vươn lên độc chiếm ngôi đầu với 16 điểm; tại Conference League, Ajax thua trắng 0-2 trên sân Sint-Truiden còn Brighton dẫn 2-0 nhưng để Monaco gỡ hòa 2-2 trong hai phút.",
        "U17 World Cup 2026 & Bóng đá quốc tế: U17 Italy đánh bại U17 Pháp 3-0 để hẹn đấu U17 Tây Ban Nha (thắng luân lưu Senegal 4-2) ở chung kết ngày 13/12; Aston Villa gia hạn kỷ lục với HLV Unai Emery đến năm 2031; FIFA tạm dừng trao giải Hòa bình năm 2026 sau tranh cãi quanh Tổng thống Donald Trump; Athletic Bilbao công khai chỉ trích Real Madrid TV gây sức ép trọng tài; nghiên cứu mới trên hơn 26000 cựu cầu thủ Anh cảnh báo nguy cơ mắc bệnh thần kinh vận động MND cao gấp đôi người thường.",
        "Cờ vua, Quyền anh, F1, UFC, Tennis & Cầu lông: Kỳ thủ 21 tuổi Javokhir Sindarov hòa ván 13 trước Gukesh để trở thành Vua cờ thứ 19 với tỷ số 7,5 - 5,5; Tyson Fury nặng hơn Anthony Joshua 8 kg (122 kg vs 114 kg) và từ chối bắt tay ở lễ cân nặng trước đại chiến Cardiff; McLaren tung dữ liệu 360 độ mới kháng cáo án phạt 7,7 triệu bảng của Lando Norris; công tố viên Mỹ truy tố cựu HLV James Krause và hai võ sĩ UFC; ATP cắt giảm quỹ thưởng đánh đôi từ 20% xuống 15%; An Se-young vào bán kết BWF World Tour Finals.",
        "Thể thao Việt Nam & Khu vực: Báo Anh The Athletic tiết lộ Man Utd đạt thỏa thuận sơ bộ sang Việt Nam đá giao hữu gặp PSG vào hè 2027; Công an Hà Nội sút 35 lần và nhờ Bùi Hoàng Việt Anh gỡ hòa 1-1 phút 90+1 trước Svay Rieng; Trần Quyết Chiến dù thua ngược sát nút 39-40 trước số 1 thế giới Cho Myung-woo vẫn cùng Trần Thanh Lực vào vòng 1/8 World Cup Ai Cập; CAS sắp công bố toàn văn phán quyết vụ Malaysia nhập tịch gian lận; xác định hai cặp chung kết bóng chuyền Đại hội 2026; đoàn TP.HCM chạm mốc 196 HCV (tổng 545 huy chương); Lê Quang Liêm giành cú đúp HCV; tuyển cờ tướng Việt Nam ngược dòng thắng Quảng Tây 65-63 tại Trung Quốc; bóng đá nữ Việt Nam lần đầu thành lập đội tuyển U23.",
    ]

    hashtags = [
        "#DiemDoc",
        "#DiemDocTheThao",
        "#TinTheThao",
        "#EuropaLeague",
        "#ACMilan",
        "#Juventus",
        "#U17WorldCup",
        "#ManUtd",
        "#CongAnHaNoi",
        "#ShopeeCup",
        "#TranQuyetChien",
        "#DaiHoiTheThaoToanQuoc2026",
        "#FuryJoshua",
        "#JavokhirSindarov",
    ]

    out_path = publisher.write_mota_16x9(
        out_path=OUT_DIR / "mota.txt",
        titles_abc=titles_abc,
        video_type="daily_digest",
        day_str=DAY_STR,
        intro_paragraphs=intro_paragraphs,
        highlight_bullets=highlight_bullets,
        chapters=chapters,
        sources_line="📰 Nguồn tổng hợp & đối chiếu: Thanh Niên, Tuổi Trẻ, VnExpress, Dân Trí, Lao Động, BBC Sport, The Guardian, Sky Sports, UEFA, BWF.",
        hashtags=hashtags,
    )
    print(f"[ok] Đã xuất mô tả SEO chuẩn 2 phần: {out_path}")


if __name__ == "__main__":
    main()
