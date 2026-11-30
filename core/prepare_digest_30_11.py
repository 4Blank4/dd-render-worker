# -*- coding: utf-8 -*-
"""
prepare_digest_30_11.py — Sinh cấu hình `outputs/30.11.2026/shorts/digest_specs.json`
cho Video Short Tin Nhanh 21 Tin (9:16, < 180s) ngày 30.11.2026, tích hợp Intro có câu dẫn
liên kết & khoảng nghỉ 0.75s (`intro_gap_ms: 750`) trước Tin 01.
"""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "core"))

DAY_STR = "30.11.2026"
DAY_DIR = ROOT / "outputs" / DAY_STR
IMAGES_DIR = DAY_DIR / "images"
SHORTS_DIR = DAY_DIR / "shorts"
SPEC_PATH = SHORTS_DIR / "digest_specs.json"


DIGEST_SPECS = {
    "day": DAY_STR,
    "title": "TIN NHANH THỂ THAO 30.11",
    "hide_date_chip": False,
    "out_video_name": "Short_Tin_Nhanh_21_Tin.mp4",
    "gap_ms": 200,
    "intro_gap_ms": 750,
    "seo_title": "Tin nhanh 30/11: Arsenal hòa Man City 2-2, Hải Phòng hạ Viettel 3-2 & Barca 5-1",
    "description": [
        "Điểm đọc nhanh 21 tin tức thể thao nóng nhất ngày 30/11/2026 từ V-League 2026-2027, AFC Champions League Elite, U17 World Cup 2026, Đại hội Thể thao toàn quốc 2026 tới Ngoại hạng Anh, La Liga, Bundesliga, Serie A, Formula 1 Qatar GP, Davis Cup 2026, Cờ vua Thế giới, Rugby và Quyền anh hạng nặng.",
        "Nổi bật trận đại chiến Arsenal hòa Manchester City 2-2 giữa tâm bão tranh cãi VAR, Hải Phòng thắng ngược Thể Công Viettel 3-2, Barcelona đè bẹp Deportivo 5-1 nhờ hat-trick của Raphinha, TP.HCM chạm mốc 120 HCV tại Đại hội Thể thao toàn quốc 2026, Kimi Antonelli thắng tại F1 Qatar GP và Italy vô địch Davis Cup năm thứ tư liên tiếp.",
    ],
    "fb_hook": "🔥 21 TIN THỂ THAO NÓNG NHẤT 30/11 TRONG HƠN 2 PHÚT!",
    "tiktok_caption": "Điểm nhanh 21 tin nóng thể thao 30/11: Arsenal hòa Man City 2-2 giữa bão VAR, Hải Phòng thắng kịch tính Thể Công Viettel 3-2, Barcelona đè bẹp Deportivo 5-1 bỏ xa Real Madrid 6 điểm, Kimi Antonelli thắng tại F1 Qatar GP và Italy vô địch Davis Cup lần thứ tư liên tiếp!",
    "sources_line": "📰 Nguồn tin: Thanh Niên, VnExpress, Tuổi Trẻ, Dân Trí, BBC Sport, Sky Sports, The Guardian.",
    "hashtags": [
        "#Shorts",
        "#TinNhanh",
        "#DiemDoc",
        "#DiemDocTheThao",
        "#Arsenal",
        "#ManCity",
        "#VLeague",
        "#HaiPhong",
        "#Barcelona",
        "#DaiHoiTheThaoToanQuoc2026",
    ],
    "thumb": {
        "style": "magazine_bento",
        "image": "Tin_10_1.jpg",
        "kicker": "ĐIỂM NHANH 21 TIN THỂ THAO 30.11",
        "hero_html": '<span class="hl-cyan">21 TIN NHANH!</span><br><span class="hl-white">ARSENAL 2-2 MAN CITY</span><br><span class="hl-yellow">HẢI PHÒNG 3-2 • BARCA 5-1</span>',
        "line1": "ARSENAL HÒA MAN CITY",
        "line2": "HẢI PHÒNG & BARCA THẮNG!",
        "subtitle": "BÃO VAR EMIRATES • TP.HCM 120 HCV • F1 QATAR GP",
        "badge": "21 TIN NHANH",
        "tag_a": "VN & QUỐC TẾ",
        "tag_b": "30.11.2026",
        "hero_size": "70",
        "obj_pos": "center 20%",
        "cards": [
            {"file": "Tin_10_1.jpg", "tag": "ARSENAL 2-2 MAN CITY", "pos": "center 20%"},
            {"file": "Tin_01_1.jpg", "tag": "HẢI PHÒNG HẠ VIETTEL 3-2", "pos": "center 22%"},
            {"file": "Tin_15_1.jpg", "tag": "BARCA THẮNG ĐẬM 5-1", "pos": "center 20%"},
        ],
    },
    "items": [
        # Intro — Câu dẫn liên kết + nghỉ 0.75s trước Tin 01
        {
            "id": 0,
            "is_intro": True,
            "pill_label": "MỞ ĐẦU • 30.11",
            "region": "Tổng hợp",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_10_1.jpg",
            "extra_images": ["Tin_01_1.jpg", "Tin_15_1.jpg"],
            "post_pause_sec": 0.75,
            "title": "Mở đầu & Điểm nhấn thể thao 30.11.2026",
            "digest_line": "Chào mừng quý vị đến với Điểm Đọc, điểm nhanh 21 tin thể thao nóng nhất ngày 30 tháng 11, bắt đầu ngay sau đây.",
        },
        # 9 Tin Việt Nam — Giọng Nữ Ngọc Huyền (secondary)
        {
            "id": 1,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_01_1.jpg",
            "title": "Hải Phòng thắng ngược Thể Công Viettel 3-2 tại Lạch Tray",
            "digest_line": "Tại Lạch Tray tối 29 tháng 11, Hải Phòng thắng ngược Thể Công Viettel 3-2, đẩy đội khách nối dài mạch 13 trận không thắng.",
        },
        {
            "id": 2,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_02_1.jpg",
            "title": "Thanh Hóa hạ Đồng Nai 1-0, Nam Định dẫn đầu V-League",
            "digest_line": "Thanh Hóa đánh bại đội chót bảng Đồng Nai 1-0 nhờ bàn của Saliou Guindo, trong khi Thép Xanh Nam Định giữ ngôi đầu.",
        },
        {
            "id": 3,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_03_1.jpg",
            "title": "Việt Nam áp sát Singapore trên BXH AFC, CAHN nhận thưởng hơn 27 tỷ",
            "digest_line": "Bóng đá Việt Nam chỉ còn kém hạng bảy của Singapore 0,013 điểm, còn câu lạc bộ CAHN đã tích lũy 1,05 triệu USD tiền thưởng.",
        },
        {
            "id": 4,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_04_1.jpg",
            "title": "Chu Ngọc Nguyễn Lực lọt top châu Á tại U17 World Cup 2026",
            "digest_line": "Tiền vệ Chu Ngọc Nguyễn Lực dẫn đầu châu Á về rê bóng thành công và bứt tốc tại giải U17 World Cup 2026 ở Qatar.",
        },
        {
            "id": 5,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_05_2.jpg",
            "title": "TP.HCM chạm mốc 120 HCV, Hà Nội lên 105 HCV tại Đại hội 2026",
            "digest_line": "Đoàn TP.HCM dẫn đầu Đại hội Thể thao toàn quốc với 120 huy chương vàng, nhưng Hà Nội bám sát khi đạt mốc 105 huy chương vàng.",
        },
        {
            "id": 6,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_06_1.jpg",
            "title": "Futsal nam TP.HCM thắng Hà Nội 5-2, giành HCV sau 12 năm",
            "digest_line": "Đội futsal nam TP.HCM thắng ngược Hà Nội 5-2 trong trận chung kết nghẹt thở để chấm dứt 12 năm chờ đợi huy chương vàng.",
        },
        {
            "id": 7,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_07_1.jpg",
            "title": "Cặp song sinh Thảo Vy - Thảo My đưa bóng rổ TP.HCM vào chung kết",
            "digest_line": "Cặp song sinh Trương Thảo Vy và Thảo My giúp bóng rổ nữ TP.HCM thắng Công an Nhân dân 96-31 để vào chung kết gặp Hà Nội.",
        },
        {
            "id": 8,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_08_2.jpg",
            "title": "U21 CAND và U21 Quân đội sớm vào bán kết bóng đá nam Đại hội",
            "digest_line": "U21 Công an Nhân dân thắng U21 Huế 5-1 và U21 Quân đội hạ Đắk Lắk 3-1 để sớm giành hai vé đầu tiên vào bán kết.",
        },
        {
            "id": 9,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_09_1.jpg",
            "title": "Nguyễn Thành Bảo hạ Lại Lý Huynh, giành HCV cờ nhanh đôi nam",
            "digest_line": "Kỳ thủ 48 tuổi Nguyễn Thành Bảo đánh bại Lại Lý Huynh giúp Đồng Nai đoạt huy chương vàng, còn Lý Huynh tăng lên hạng 35 Elo.",
        },
        # 12 Tin Quốc tế — Giọng Nam Minh Quân Pro (primary)
        {
            "id": 10,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_10_2.jpg",
            "title": "Arsenal hòa Man City 2-2 kịch tính tại Emirates",
            "digest_line": "Arsenal hai lần bị dẫn trước bởi Haaland và Enzo Fernández nhưng kịp gỡ hòa 2-2 trước Manchester City nhờ Havertz và Timber.",
        },
        {
            "id": 11,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_11_1.jpg",
            "title": "Man City khiếu nại bão VAR, Mikel Arteta bị cấm chỉ đạo",
            "digest_line": "Manchester City đòi giải thích ba quyết định VAR gồm pha chạm tay Gyökeres, còn huấn luyện viên Mikel Arteta bị cấm chỉ đạo một trận.",
        },
        {
            "id": 12,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_12_1.jpg",
            "title": "Liverpool hòa Everton 1-1, Barcola gây bão vì cú sút ra biên",
            "digest_line": "Jeremie Frimpong phản lưới khiến Liverpool hòa Everton 1-1 ở derby Merseyside, còn Bradley Barcola bị chế giễu vì cú sút ra biên.",
        },
        {
            "id": 13,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_13_1.jpg",
            "title": "Man Utd thoát đáy bảng nhờ Palace thua Hull City 2-3",
            "digest_line": "Manchester United giữ hạng 19 nhờ Crystal Palace thua Hull City 2-3, giữa tin đồn thượng tầng Old Trafford sắp biến động.",
        },
        {
            "id": 14,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_14_1.jpg",
            "title": "Bournemouth thắng 11 trận liền, Tottenham và Newcastle cùng thắng",
            "digest_line": "Bournemouth thắng Fulham 2-1 để nối dài chuỗi 11 trận thắng, trong khi Tottenham hạ Sunderland 2-0 và Newcastle thắng Brighton 1-0.",
        },
        {
            "id": 15,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_15_1.jpg",
            "title": "Barcelona thắng Deportivo 5-1, bỏ xa Real Madrid 6 điểm",
            "digest_line": "Raphinha lập hat-trick cùng màn tỏa sáng của Lamine Yamal giúp Barcelona đè bẹp Deportivo 5-1 và bỏ xa Real Madrid sáu điểm.",
        },
        {
            "id": 16,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_16_1.jpg",
            "title": "Dortmund thua Leverkusen 1-2, Neuer dự kiến giải nghệ, Juve thua 0-3",
            "digest_line": "Dortmund gục ngã 1-2 trước Leverkusen, thủ môn Manuel Neuer xác nhận dự kiến giải nghệ cuối mùa và Juventus thua đậm Como 0-3.",
        },
        {
            "id": 17,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_17_1.jpg",
            "title": "F1 Qatar GP: Kimi Antonelli thắng chặng 10, Russell gặp rủi ro",
            "digest_line": "Kimi Antonelli thắng áp đảo hơn 31 giây tại chặng đua Qatar giúp Mercedes về nhất nhì, khi xe của George Russell dính mảnh vỡ.",
        },
        {
            "id": 18,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_18_1.jpg",
            "title": "Italy đánh bại Tây Ban Nha của Alcaraz, vô địch Davis Cup lần thứ 4",
            "digest_line": "Lorenzo Musetti và Andrea Vavassori thắng trận đôi quyết định giúp Italy đánh bại Tây Ban Nha 2-1, vô địch Davis Cup bốn năm liền.",
        },
        {
            "id": 19,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_19_1.jpg",
            "title": "Vua cờ 2026: Javokhir Sindarov hạ Gukesh Dommaraju ở ván năm",
            "digest_line": "Kỳ thủ Javokhir Sindarov tận dụng sai lầm cạn giờ của Gukesh ở nước 31 để giành chiến thắng ván năm và dẫn trước 3-2.",
        },
        {
            "id": 20,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_20_1.jpg",
            "title": "Pháp ghi điểm giây cuối, thắng Nam Phi 40-34 vô địch Rugby",
            "digest_line": "Théo Attissogbe ghi try ở phút bù giờ cuối cùng giúp tuyển Pháp thắng nghẹt thở Nam Phi 40-34 để vô địch Nations Championship.",
        },
        {
            "id": 21,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_21_6.jpg",
            "title": "Chốt siêu đại chiến Tyson Fury - Anthony Joshua 200 triệu USD",
            "digest_line": "Sau sáu năm chờ đợi, Tyson Fury và Anthony Joshua chính thức chốt lịch thượng đài ngày 11 tháng 12 tại Cardiff với thù lao 200 triệu USD.",
        },
    ],
}


def validate_specs(cfg: dict) -> None:
    from diemdoc.tts_text import prepare

    items = cfg["items"]
    news_items = [it for it in items if not it.get("is_intro")]
    assert len(news_items) == 21, f"Expected 21 news items, got {len(news_items)}"
    total_words = 0
    seen_imgs = set()
    seen_ids = set()

    full_seo = f"{cfg['seo_title']} | Điểm Đọc #Shorts"
    if len(full_seo) > 100:
        raise AssertionError(f"SEO title too long ({len(full_seo)}): {full_seo}")

    t_img = IMAGES_DIR / cfg["thumb"]["image"]
    assert t_img.exists(), f"Missing thumb image: {t_img}"
    for c in cfg["thumb"].get("cards") or []:
        c_img = IMAGES_DIR / c["file"]
        assert c_img.exists(), f"Missing card image: {c_img}"

    for idx, it in enumerate(items, 1):
        assert it["id"] not in seen_ids, f"Duplicate ID: {it['id']}"
        seen_ids.add(it["id"])
        img_p = IMAGES_DIR / it["image_file"]
        assert img_p.exists(), f"Missing image {img_p}"
        for ex in it.get("extra_images") or []:
            assert (IMAGES_DIR / ex).exists(), f"Missing extra_image {ex}"
        if not it.get("is_intro"):
            assert it["image_file"] not in seen_imgs, f"Duplicate image in digest: {it['image_file']}"
            seen_imgs.add(it["image_file"])
        line = it["digest_line"]
        if re.search(r"\d\.\d{3}", line):
            raise AssertionError(f"Item {idx} has dot in thousand number: {line}")
        prepare(line)
        wc = len(line.split())
        total_words += wc
        tag = "INTRO" if it.get("is_intro") else f"#{it['id']:02d}"
        print(f"  [{idx:02d}] ({tag} {it['voice_gender']:3s}) {wc:2d}w | {it['image_file']:12s} | {line}")

    intro_pause = cfg.get("intro_gap_ms", 750) / 1000.0 if any(x.get("is_intro") for x in items) else 0.0
    other_gaps = max(0, len(news_items) - 1) * (cfg["gap_ms"] / 1000.0)
    est_body = total_words / 3.85 + intro_pause + other_gaps
    print(f"\nTổng số từ: {total_words} từ | Ước lượng body: ~{est_body:.1f}s (+Outro ~6.5s = ~{est_body+6.5:.1f}s < 180s)")
    print(f"SEO Title ({len(full_seo)} chars): {full_seo}")


def main() -> None:
    validate_specs(DIGEST_SPECS)
    SHORTS_DIR.mkdir(parents=True, exist_ok=True)
    SPEC_PATH.write_text(json.dumps(DIGEST_SPECS, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[ok] Đã xuất {SPEC_PATH}")


if __name__ == "__main__":
    main()
