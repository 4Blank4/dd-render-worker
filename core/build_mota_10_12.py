# -*- coding: utf-8 -*-
"""
build_mota_10_12.py — Sinh mô tả YouTube chuẩn 2 phần `outputs/10.12.2026/mota.txt`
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

DAY_STR = "10.12.2026"
OUT_DIR = ROOT / "outputs" / DAY_STR
CHAPTERS_FILE = OUT_DIR / "_preview_v2" / "chapters_10_12.json"
FALLBACK_CHAPTERS_FILE = OUT_DIR / "chapters.json"


def _load_chapters() -> List[Tuple[str, str]]:
    for cf in (CHAPTERS_FILE, FALLBACK_CHAPTERS_FILE):
        if cf.exists():
            raw = json.loads(cf.read_text(encoding="utf-8"))
            ch = raw.get("chapters", raw) if isinstance(raw, dict) else raw
            if isinstance(ch, list) and ch:
                return [(c["time"], c["label"]) for c in ch]
    th = json.loads((OUT_DIR / "thethao.json").read_text(encoding="utf-8"))
    out: List[Tuple[str, str]] = [("00:00", "Mở đầu bản tin thể thao 10/12")]
    for it in th:
        out.append(("00:00", it.get("title") or it.get("group") or ""))
    return out


def main() -> None:
    chapters = _load_chapters()

    # Đồng nhất 100% với bộ 3 Thumbnail A/B/C (Sentence Case, <= 100 ký tự kèm hậu tố | Điểm Đọc 10/12)
    titles_abc = [
        "Mbappé phá kỷ lục Messi hạ Arsenal, Liverpool thua sốc & Man Utd đổi chủ?",
        "Real Madrid vùi dập Arsenal, Eriksen giải nghệ & TP.HCM vượt 500 huy chương",
        "Cú sốc Champions League: Real hạ Arsenal, Liverpool gục ngã & Saudi hỏi mua M.U",
    ]

    intro_paragraphs = [
        (
            "Bản tin Điểm Đọc Thể Thao ngày 10/12/2026 cập nhật toàn cảnh những diễn biến nóng nhất "
            "của bóng đá và thể thao Việt Nam cùng quốc tế: Real Madrid đánh bại Arsenal 4-2 trong ngày "
            "Kylian Mbappé phá kỷ lục Champions League của Lionel Messi, Arsenal lập kỷ lục buồn 63 năm, "
            "Liverpool thua ngược Porto 1-2 phút 89 trong đêm tri ân cố tiền đạo Diogo Jota, Borussia Dortmund "
            "ngược dòng hạ Inter Milan phút bù giờ, nhà đầu tư Arab Saudi thăm dò mua Man Utd tới 10 tỷ USD, "
            "Christian Eriksen giải nghệ ở tuổi 34, Philippe Clement mắc ung thư tuyến tụy, họp báo Fury - Joshua, "
            "NBA Cup, BWF World Tour Finals, snooker lịch sử của Bai Yulu, Shopee Cup, Đại hội Thể thao toàn quốc 2026, "
            "Lê Quang Liêm vào Ủy ban Huấn luyện FIDE và Trần Quyết Chiến vào vòng đấu chính World Cup billiards Ai Cập."
        )
    ]

    highlight_bullets = [
        "Đêm rực lửa lượt 6 Champions League: Real Madrid thắng Arsenal 4-2 ngay tại Emirates với hiệp một bùng nổ cả 6 bàn thắng, giúp Kylian Mbappé chạm mốc 78 bàn trước tuổi 28 để vượt kỷ lục của Lionel Messi và đưa Real thành đội đầu tiên toàn thắng 6 trận vào thẳng vòng 1/8; Arsenal thủng lưới 4 bàn hiệp một sân nhà lần đầu sau 63 năm và nối dài chuỗi 6 trận không thắng; Liverpool thua ngược Porto 1-2 ở phút 89 trong đêm tri ân Diogo Jota; Borussia Dortmund hạ Inter Milan 2-1 ở phút 90+5, chốt 6 đội đầu tiên có vé đi tiếp.",
        "Biến động bóng đá Anh & Thế giới: Nhóm nhà đầu tư Arab Saudi thảo luận sơ bộ mua lại Man Utd với định giá 6,16 đến 7,7 tỷ bảng (8–10 tỷ USD), giữa lúc hàng thủ Quỷ đỏ chạm thống kê 17 trận liền thủng lưới tệ nhất 62 năm và HLV Mauricio Pochettino tìm gặp Sir Alex Ferguson xin lời khuyên; cựu tiền vệ Đan Mạch Christian Eriksen giải nghệ ở tuổi 34; HLV Norwich City Philippe Clement tạm nghỉ để điều trị ung thư tuyến tụy; hai ngôi sao Chelsea Cole Palmer và Morgan Rogers bị mời khỏi khách sạn 5 sao tại London.",
        "Quyền anh, NBA, Cầu lông, Snooker & U17 World Cup: Họp báo Fury - Joshua nổ ra khẩu chiến dữ dội tại Xứ Wales và ông trùm UFC Dana White bỏ ngang phỏng vấn với Eddie Hearn; Victor Wembanyama (35 điểm) và Jayson Tatum (33 điểm) đưa San Antonio Spurs đấu Boston Celtics tại chung kết NBA Cup 2026; Lakshya Sen hạ số 1 thế giới Kunlavut Vitidsarn tại BWF World Tour Finals; nữ cơ thủ Bai Yulu đánh bại số 1 thế giới Wu Yize tại Snooker Shoot Out; chốt lịch hai trận bán kết U17 World Cup 2026 tối 10/12.",
        "Thể thao Việt Nam & Khu vực: CLB Công an TP.HCM hòa tiếc nuối 1-1 trước Tampines Rovers dù Olaha Mạnh Đức mở tỷ số; CLB Công an Hà Nội sẵn sàng tiếp đón Svay Rieng trên sân Hàng Đẫy; TP.HCM vượt mốc 500 huy chương (190 HCV, tổng 532 chiếc) và lực sĩ Hải Phòng Trần Đình Thắng phá kỷ lục quốc gia cử đẩy 206 kg tại Đại hội Thể thao toàn quốc 2026; bóng chuyền Quân đội thắng kép TP.HCM cả nam (3-2) và nữ (3-0) vào chung kết; Công an Nhân dân đoạt 4/5 HCV pickleball giữa tranh cãi vợt sai quy định; Lê Quang Liêm vượt hơn 800 ứng viên vào Ủy ban Huấn luyện FIDE; Trần Quyết Chiến ngược dòng thắng Sam Van Etten 40-29 để hẹn đấu số 1 thế giới Cho Myung-woo; FIFA biểu dương bóng đá trẻ Việt Nam trong khi V-League báo động tiền đạo nội tịt ngòi; Bộ Tài chính đề xuất đặt cược hợp pháp Ngoại hạng Anh tới 10 triệu đồng/ngày.",
    ]

    hashtags = [
        "#DiemDoc",
        "#DiemDocTheThao",
        "#TinTheThao",
        "#ChampionsLeague",
        "#RealMadrid",
        "#Arsenal",
        "#Mbappe",
        "#Liverpool",
        "#ManUtd",
        "#ChristianEriksen",
        "#DaiHoiTheThaoToanQuoc2026",
        "#TranQuyetChien",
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
        sources_line="📰 Nguồn tổng hợp & đối chiếu: Thanh Niên, Tuổi Trẻ, VnExpress, Dân Trí, BBC Sport, Sky Sports, The Guardian, UEFA.",
        hashtags=hashtags,
    )
    print(f"[ok] Đã xuất mô tả SEO chuẩn 2 phần: {out_path}")


if __name__ == "__main__":
    main()
