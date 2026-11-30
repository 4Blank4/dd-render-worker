# -*- coding: utf-8 -*-
"""
core/prepare_digest_weekly_30_11.py — Sinh cấu hình `outputs/Weekly-30.11.2026/shorts/digest_specs.json`
======================================================================================================
Tạo Video Short Tin Nhanh Tuần 9:16 (< 180s) cho Weekly-30.11.2026 (tuần 23–29/11/2026):
  - Tích hợp Intro + câu dẫn liên kết + khoảng nghỉ 0.75s (`intro_gap_ms: 750`, `post_pause_sec: 0.75`).
  - Điểm danh 21 tiêu điểm thể thao nổi bật nhất tuần (01–10 Việt Nam & Khu vực: Nữ Ngọc Huyền;
    11–21 Quốc tế: Nam Minh Quân Pro), đồng bộ 100% với video dài Weekly-30.11.2026.
  - Tiêu đề và Thumbnail 9:16 `magazine_bento` khác biệt hoàn toàn các Short ngày trong tuần.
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

DAY_STR = "Weekly-30.11.2026"
DAY_DIR = ROOT / "outputs" / DAY_STR
IMAGES_DIR = DAY_DIR / "images"
SHORTS_DIR = DAY_DIR / "shorts"
SPEC_PATH = SHORTS_DIR / "digest_specs.json"


DIGEST_SPECS = {
    "day": DAY_STR,
    "title": "TIN NHANH TUẦN 23–29.11",
    "hide_date_chip": False,
    "out_video_name": "Short_Tin_Nhanh_Tuan_30_11.mp4",
    "gap_ms": 190,
    "intro_gap_ms": 750,
    "seo_title": "Tin nhanh tuần 23–29/11: Real thua Alavés, MU thua 0-4 & TP.HCM 120 HCV",
    "description": [
        "Tổng hợp nhanh 21 tiêu điểm thể thao Việt Nam và thế giới nóng nhất tuần qua (23–29/11/2026, cập nhật 30/11/2026) chỉ trong chưa đầy 3 phút.",
        "Nổi bật vòng 9 V-League với màn ngược dòng của HAGL, Hà Nội FC và Hải Phòng, U17 Việt Nam khép lại hành trình World Cup 2026, TP.HCM chạm mốc 120 HCV Đại hội Thể thao toàn quốc, Real Madrid thua sốc Alavés 1-2 khi Bellingham dính thẻ đỏ, Man Utd thua Brentford 0-4, Arsenal hòa Man City 2-2, Marc Márquez giải nghệ, Antonelli thắng F1 Qatar GP và Italy vô địch Davis Cup.",
    ],
    "fb_hook": "🔥 TOÀN CẢNH 21 TIÊU ĐIỂM THỂ THAO NÓNG NHẤT TUẦN 23–29/11 TRONG CHƯA ĐẦY 3 PHÚT!",
    "tiktok_caption": "Điểm nhanh thể thao tuần 23–29/11: Real Madrid thua sốc Alavés 1-2, Man Utd thảm bại Brentford 0-4, HAGL ngược dòng 4-2, TP.HCM cán mốc 120 HCV Đại hội, Marc Márquez giải nghệ, Antonelli thắng F1 Qatar và Italy vô địch Davis Cup 4 năm liền!",
    "sources_line": "📰 Nguồn tin: Thanh Niên, VnExpress, Tuổi Trẻ, Dân Trí, BBC Sport, Sky Sports, The Guardian, ESPN.",
    "hashtags": [
        "#Shorts",
        "#TinNhanh",
        "#DiemDoc",
        "#DiemDocTheThao",
        "#TongHopTuan",
        "#RealMadrid",
        "#ManUtd",
        "#VLeague",
        "#DaiHoiTheThaoToanQuoc2026",
        "#F1QatarGP",
    ],
    "thumb": {
        "style": "magazine_bento",
        "image": "Cover_Real_Alaves.jpg",
        "kicker": "ĐIỂM NHANH 21 TIÊU ĐIỂM TUẦN 23–29/11",
        "hero_html": '<span class="hl-yellow">REAL THUA ALAVÉS 1-2</span><br><span class="hl-white">MU THUA 0-4 • 120 HCV</span>',
        "line1": "REAL THUA ALAVÉS 1-2",
        "line2": "MU THUA 0-4 • 120 HCV",
        "subtitle": "ANTONELLI F1 QATAR • ITALY VÔ ĐỊCH DAVIS CUP",
        "badge": "TIN NHANH TUẦN",
        "tag_a": "VN & QUỐC TẾ",
        "tag_b": "TUẦN 23–29/11",
        "hero_size": "70",
        "obj_pos": "center 18%",
        "cards": [
            {"file": "Cover_Real_Alaves.jpg", "tag": "REAL THUA ALAVÉS 1-2", "pos": "center 18%"},
            {"file": "Cover_MU_Brentford.jpg", "tag": "MU THUA BRENTFORD 0-4", "pos": "center 20%"},
            {"file": "Cover_Italy_DavisCup.jpg", "tag": "ITALY VÔ ĐỊCH DAVIS CUP", "pos": "center 20%"},
        ],
    },
    "items": [
        # Intro — Câu dẫn liên kết + nghỉ 0.75s trước Tin 01
        {
            "id": 0,
            "is_intro": True,
            "pill_label": "MỞ ĐẦU • TUẦN 23–29.11",
            "region": "Tổng hợp",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Cover_Real_Alaves.jpg",
            "extra_images": ["Cover_MU_Brentford.jpg", "Cover_F1_Antonelli.jpg"],
            "post_pause_sec": 0.75,
            "title": "Mở đầu & Điểm nhấn thể thao tuần 23–29/11",
            "digest_line": "Chào mừng quý vị đến với Điểm Đọc, điểm nhanh 21 tiêu điểm thể thao nóng nhất tuần qua, bắt đầu ngay sau đây.",
        },
        # 10 Tin Việt Nam & Khu vực — Giọng Nữ Ngọc Huyền (secondary)
        {
            "id": 1,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_01_3.jpg",
            "title": "V-League vòng 9: HAGL thắng 4-2, Hà Nội FC & Hải Phòng ngược dòng",
            "digest_line": "Vòng chín V-League bùng nổ: HAGL thắng Công an TP.HCM 4-2, Hà Nội FC hạ Hà Tĩnh 2-1 và Hải Phòng thắng Viettel 3-2.",
        },
        {
            "id": 2,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_02_1.jpg",
            "title": "U17 Việt Nam hòa New Zealand 3-3 và dừng bước trước Mali",
            "digest_line": "U17 Việt Nam hòa New Zealand 3-3 rồi thua Mali 0-2 ở World Cup, nhưng Sỹ Bách và Nguyễn Lực ghi dấu ấn châu Á.",
        },
        {
            "id": 3,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_03_1.jpg",
            "title": "CAHN quật ngã Vissel Kobe 3-1, áp sát Singapore trên BXH AFC",
            "digest_line": "Công an Hà Nội hạ Vissel Kobe 3-1, thu hơn 27 tỷ đồng và giúp Việt Nam chỉ còn kém Singapore 0,013 điểm AFC.",
        },
        {
            "id": 4,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_04_1.jpg",
            "title": "Bác tin đồn Quang Hải chia tay tuyển & Xuân Son được đề cử châu Á",
            "digest_line": "Huấn luyện viên Polking bác tin đồn Quang Hải rời tuyển Việt Nam, còn Nguyễn Xuân Son lọt đề cử Quả bóng vàng châu Á.",
        },
        {
            "id": 5,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_05_1.jpg",
            "title": "Đại hội Toàn quốc đến 29/11: TP.HCM chạm mốc 120 HCV",
            "digest_line": "Tính đến tối 29 tháng 11 tại Đại hội Toàn quốc, đoàn TP.HCM dẫn đầu với 120 huy chương vàng, Hà Nội đạt 105.",
        },
        {
            "id": 6,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_06_1.jpg",
            "title": "Mỹ Tiên giành 8 HCV vượt Ánh Viên, Thúy Hiền phá 5 kỷ lục",
            "digest_line": "Võ Thị Mỹ Tiên đoạt tám huy chương vàng bơi Đại hội, Ánh Viên tái xuất giành bảy vàng và Thúy Hiền phá năm kỷ lục.",
        },
        {
            "id": 7,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_07_1.jpg",
            "title": "Phạm Quang Huy đạt 4 HCV bắn súng, Thùy Linh lập hat-trick",
            "digest_line": "Xạ thủ Phạm Quang Huy đạt bốn huy chương vàng, Thùy Dung hạ Trịnh Thu Vinh và Thùy Linh vô địch cầu lông ba kỳ liền.",
        },
        {
            "id": 8,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_08_1.jpg",
            "title": "Châu Tuyết Vân giành HCV thứ 5, Lê Ngọc Sơn té xe vẫn vô địch",
            "digest_line": "Châu Tuyết Vân giành vàng Taekwondo kỳ thứ năm, cua-rơ Lê Ngọc Sơn té xe vẫn vô địch, còn Ngần Ngọc Nghĩa nhận thẻ đỏ.",
        },
        {
            "id": 9,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_09_2.jpg",
            "title": "Futsal nam TP.HCM vô địch sau 12 năm, Thảo Vy đưa bóng rổ vào chung kết",
            "digest_line": "Futsal nam TP.HCM thắng Hà Nội 5-2 giải cơn khát vàng sau 12 năm, còn chị em Thảo Vy đưa bóng rổ vào chung kết.",
        },
        {
            "id": 10,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_10_1.jpg",
            "title": "Nguyễn Thành Bảo hạ Lại Lý Huynh & Mã Minh Cẩm ngược dòng PBA Tour",
            "digest_line": "Lão tướng Nguyễn Thành Bảo thắng Lại Lý Huynh giành vàng Đại hội, còn Mã Minh Cẩm hạ cựu số một thế giới Kim Jun-tae.",
        },
        # 11 Tin Quốc tế — Giọng Nam Minh Quân Pro (primary)
        {
            "id": 11,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_11_1.jpg",
            "title": "Man Utd thua Liverpool 0-4 và thảm bại Brentford 0-4 tại Old Trafford",
            "digest_line": "Manchester United nối dài tuần ác mộng thời Pochettino khi thua Liverpool 0-4 rồi gục ngã 0-4 trước Brentford tại Old Trafford.",
        },
        {
            "id": 12,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_12_1.jpg",
            "title": "Arsenal hòa Man City 2-2 trong bão VAR & 4 CLB ép đổi chủ Man City",
            "digest_line": "Arsenal gỡ hòa Man City 2-2 khiến đội khách khiếu nại ba lỗi VAR, Arteta bị cấm chỉ đạo giữa sức ép buộc đổi chủ.",
        },
        {
            "id": 13,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_13_1.jpg",
            "title": "Chelsea thua trận thứ 3, Liverpool hòa 1-1 & Bournemouth thắng 11 trận",
            "digest_line": "Chelsea thua Forest 2-3 nối dài ba trận thất bại, Liverpool hòa Everton 1-1, trong khi Bournemouth lập chuỗi 11 chiến thắng.",
        },
        {
            "id": 14,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_14_8.jpg",
            "title": "Real Madrid thua sốc Alavés 1-2 khi Bellingham nhận thẻ đỏ",
            "digest_line": "Real Madrid thua sốc Alavés 1-2 khi Bellingham dính thẻ đỏ, giúp Barcelona thắng đậm Deportivo 5-1 bỏ xa sáu điểm.",
        },
        {
            "id": 15,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_15_1.jpg",
            "title": "Bayern thua sốc mất Kane, Neuer tính giải nghệ & Juve thua 0-3",
            "digest_line": "Bayern mất Harry Kane ba tháng và thua Lille, Manuel Neuer dự kiến giải nghệ cuối mùa, còn Juventus thua đậm Como 0-3.",
        },
        {
            "id": 16,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_16_1.jpg",
            "title": "Ronaldo có nguy cơ bị phạt & Senegal nhận lại cúp AFCON từ CAS",
            "digest_line": "Ronaldo đạt 987 bàn nhưng đối mặt án treo giò vì nhại trọng tài, còn Tòa án Thể thao trao lại cúp AFCON cho Senegal.",
        },
        {
            "id": 17,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_17_1.jpg",
            "title": "Kimi Antonelli thắng áp đảo F1 Qatar GP, Mercedes về nhất nhì",
            "digest_line": "Kimi Antonelli thắng áp đảo hơn 31 giây tại chặng đua F1 Qatar, cùng George Russell khóa chặt vị trí nhất nhì cho Mercedes.",
        },
        {
            "id": 18,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_18_1.jpg",
            "title": "Huyền thoại Marc Márquez bất ngờ tuyên bố giải nghệ MotoGP tuổi 33",
            "digest_line": "Ngay sau khi san bằng kỷ lục tám lần vô địch thế giới, Marc Márquez bất ngờ tuyên bố giải nghệ MotoGP ở tuổi 33.",
        },
        {
            "id": 19,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_19_1.jpg",
            "title": "Italy vô địch Davis Cup 4 năm liền, Sinner mổ gối lỡ Úc Mở rộng",
            "digest_line": "Italy thắng Tây Ban Nha 2-1 để vô địch Davis Cup bốn năm liền, trái ngược với tin Jannik Sinner mổ gối lỡ Úc Mở rộng.",
        },
        {
            "id": 20,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_20_1.jpg",
            "title": "Chốt siêu đại chiến Tyson Fury vs Anthony Joshua 200 triệu USD",
            "digest_line": "Sau sáu năm chờ đợi, Tyson Fury và Anthony Joshua chính thức chốt lịch thượng đài ngày 11 tháng 12 với thù lao 200 triệu USD.",
        },
        {
            "id": 21,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_21_1.jpg",
            "title": "Sindarov dẫn 3-2 Vua cờ 2026 & Pháp vô địch Rugby giây cuối",
            "digest_line": "Javokhir Sindarov hạ Gukesh ở ván năm dẫn trước 3-2 trận Vua cờ, còn Pháp thắng Nam Phi 40-34 giây cuối vô địch Rugby.",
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
        if re.search(r"(?<!\d\.)\b\d{1,3}\.\d{3}\b(?!\.\d{2,4})", line):
            raise AssertionError(f"Invalid thousands dot in item {it['id']}: {line}")
        tts_txt, _ = prepare(line)
        w = len(line.split())
        total_words += w
        tag = "INTRO" if it.get("is_intro") else f"#{it['id']:02d}"
        reg = it["region"][:7]
        g = it["voice_gender"]
        print(f"  [{idx:02d}] ({tag:5s} {g:3s} {reg:7s}) {w:2d}w | {it['image_file']} | {line}")

    intro_pause = cfg.get("intro_gap_ms", 750) / 1000.0 if any(x.get("is_intro") for x in items) else 0.0
    other_gaps = max(0, len(news_items) - 1) * (cfg["gap_ms"] / 1000.0)
    est_body = total_words / 3.85 + intro_pause + other_gaps
    print(f"\nTổng số từ: {total_words} từ | Ước lượng body: ~{est_body:.1f}s (+Outro ~6.5s = ~{est_body+6.5:.1f}s < 180s)")
    print(f"SEO Title ({len(full_seo)} chars): {full_seo}")
    assert est_body + 6.5 < 172.0, f"Too close to 180s limit! {est_body + 6.5:.1f}s"


def main() -> None:
    SHORTS_DIR.mkdir(parents=True, exist_ok=True)
    validate_specs(DIGEST_SPECS)
    SPEC_PATH.write_text(json.dumps(DIGEST_SPECS, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[ok] Đã xuất {SPEC_PATH}")


if __name__ == "__main__":
    main()
