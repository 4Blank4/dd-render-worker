# -*- coding: utf-8 -*-
"""
build_mota_12_12.py — Sinh mô tả YouTube chuẩn 2 phần `outputs/12.12.2026/mota.txt`
từ dữ liệu chapters thực tế và module xuất bản trung tâm `publisher.write_mota_16x9`.
Đồng nhất 100% 3 Option tiêu đề với bộ 3 Thumbnail 16:9 thiết kế riêng.
Mô tả gộp gọn mở đầu + điểm nhấn, không lặp lại dài dòng.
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

DAY_STR = "12.12.2026"
OUT_DIR = ROOT / "outputs" / DAY_STR
CHAPTERS_FILE = OUT_DIR / "_preview_v2" / "chapters_12_12.json"
FALLBACK_CHAPTERS_FILE = OUT_DIR / "chapters.json"


def _load_chapters() -> List[Tuple[str, str]]:
    for cf in (CHAPTERS_FILE, FALLBACK_CHAPTERS_FILE):
        if cf.exists():
            raw = json.loads(cf.read_text(encoding="utf-8"))
            ch = raw.get("chapters", raw) if isinstance(raw, dict) else raw
            if isinstance(ch, list) and ch:
                return [(c["time"], c["label"]) for c in ch]
    th = json.loads((OUT_DIR / "thethao.json").read_text(encoding="utf-8"))
    out: List[Tuple[str, str]] = [("00:00", "Nhập cuộc & Tâm điểm thể thao 12.12.2026")]
    for it in th:
        out.append(("00:00", it.get("title") or it.get("group") or ""))
    return out


def main() -> None:
    chapters = _load_chapters()

    # Đồng nhất 100% với bộ 3 Thumbnail A/B/C (Sentence Case, <= 100 ký tự kèm hậu tố | Điểm Đọc 12/12)
    titles_abc = [
        "Bão điều tra Man City, Netflix thâu tóm World Cup & mốc 24 năm của TP.HCM",
        "Sốc An Se-young đứt mạch thắng, Man City bị siết hồ sơ & billiards VN vào bán kết",
        "VFF gia hạn HLV Kim Sang-sik, derby Thủ đô rực lửa & địa chấn cầu lông thế giới",
    ]

    # Gộp gọn mở đầu + điểm nhấn (không lặp lại dài dòng)
    intro_paragraphs = [
        "Bản tin Điểm Đọc Thể Thao ngày 12/12/2026 tổng hợp những diễn biến nóng nhất của bóng đá và thể thao trong nước cùng quốc tế:",
    ]

    highlight_bullets = [
        "Bóng đá quốc tế & bản quyền: Cơ quan giám sát kiểm toán Anh điều tra BDO LLP vụ Man City (nguy cơ trừ 42–207 điểm) cùng hồ sơ 54 sự kiện; Netflix thâu tóm bản quyền World Cup 2030 & 2034 tại Mỹ giá gần 4 tỷ USD; bốc thăm World Cup nữ 2027 (Philippines cùng bảng Mỹ); Ngoại hạng Anh hẹp kỷ lục 5 điểm từ hạng 3 đến hạng 10; Onana cứu thua 88% trái ngược Man Utd hạng 19; Hugo Lloris giải nghệ ở tuổi 39; AFC hoãn bốc thăm vòng loại World Cup 2030.",
        "Thể thao thế giới: Số 1 thế giới An Se-young thua Wang Zhiyi 0-2, đứt mạch 57 trận thắng tại BWF World Tour Finals; Wang Manyu thua ngược Hina Hayata 3-4 ở WTT Finals; Ilia Malinin lập kỷ lục thế giới 29,26 điểm; Martin Bakole hạ knock-out Deontay Wilder hiệp 3 tại Cardiff.",
        "Đại hội Thể thao toàn quốc 2026: Đoàn TP.HCM giành ngôi nhất toàn đoàn sau 24 năm với 197 HCV (554 huy chương) và mưa kỷ lục điền kinh, bơi lội; bóng chuyền nam Công an Nhân dân ngược dòng thắng Quân đội 3-2 giành HCV lịch sử; nữ Quân đội thắng Hà Nội 3-1 bảo vệ ngôi hậu; VĐV TDDC Nguyễn Phước Hải chấn thương nặng ở chung kết nhảy chống.",
        "Billiards & Bóng đá Việt Nam: Trần Thanh Lực ngược dòng thắng Eddy Merckx 50-41, hẹn Trần Quyết Chiến tạo bán kết toàn Việt Nam ở World Cup Ai Cập; VFF đạt thỏa thuận gia hạn HLV Kim Sang-sik tới năm 2028; Hà Nội FC thắng đậm Thể Công Viettel 3-0 và Nam Định hạ SLNA 2-0 ở vòng 11 V-League; FIFA duyệt thêm 3 trọng tài Việt Nam năm 2027.",
    ]

    hashtags = [
        "#DiemDoc",
        "#DiemDocTheThao",
        "#TinTheThao",
        "#ManCity",
        "#NgoaiHangAnh",
        "#WorldCup",
        "#AnSeYoung",
        "#DaiHoiTheThaoToanQuoc2026",
        "#TPHCM",
        "#KimSangSik",
        "#VLeague",
        "#HaNoiFC",
        "#TranQuyetChien",
        "#TranThanhLuc",
    ]

    out_path = publisher.write_mota_16x9(
        out_path=OUT_DIR / "mota.txt",
        titles_abc=titles_abc,
        video_type="daily_digest",
        day_str=DAY_STR,
        intro_paragraphs=intro_paragraphs,
        highlight_bullets=highlight_bullets,
        chapters=chapters,
        sources_line="📰 Nguồn tổng hợp & đối chiếu: Thanh Niên, Tuổi Trẻ, VnExpress, Dân Trí, BBC Sport, Sky Sports, The Guardian, BWF, WTT.",
        hashtags=hashtags,
    )
    print(f"[ok] Đã xuất mô tả SEO chuẩn 2 phần gọn sạch: {out_path}")


if __name__ == "__main__":
    main()
