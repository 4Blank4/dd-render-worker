# -*- coding: utf-8 -*-
"""
prepare_digest_10_12.py — Sinh cấu hình `outputs/10.12.2026/shorts/digest_specs.json`
cho Video Short Tin Nhanh 24 Tin (9:16, < 180s) ngày 10.12.2026:
  - Cụm tin Thế giới & Tin nóng lên ĐẦU (14 tin, giọng Nam `primary`), Việt Nam & Khu vực theo SAU (10 tin, giọng Nữ `secondary`).
  - Intro dùng tường thẻ dọc 2 cột ngược chiều (`.intro-vwall`) + câu mở đầu ~4s + khoảng nghỉ 0.75s (`intro_gap_ms: 750`).
  - Phần nội dung từng tin dùng chuẩn Ken Burns `pan` (1 ảnh đại diện rõ nét/tin).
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

from diemdoc.tts_text import prepare
from qa_precheck import BAD_THOUSANDS_RE, BANNED_PUBLIC_RE

DAY_STR = "10.12.2026"
DAY_DIR = ROOT / "outputs" / DAY_STR
IMAGES_DIR = DAY_DIR / "images"
SHORTS_DIR = DAY_DIR / "shorts"
SPEC_PATH = SHORTS_DIR / "digest_specs.json"


DIGEST_SPECS = {
    "day": DAY_STR,
    "title": "TIN NHANH THỂ THAO 10.12",
    "hide_date_chip": False,
    "out_video_name": "Short_Tin_Nhanh_24_Tin.mp4",
    "gap_ms": 200,
    "intro_gap_ms": 750,
    "seo_title": "Tin nhanh 10/12: Mbappé hạ Arsenal, Liverpool thua sốc & Man Utd đổi chủ?",
    "description": [
        "Điểm đọc nhanh 24 tin tức thể thao nóng nhất ngày 10/12/2026: Real Madrid đánh bại Arsenal 4-2 giúp Kylian Mbappé phá kỷ lục Champions League của Messi, Arsenal chạm kỷ lục buồn 63 năm, Liverpool thua ngược Porto 1-2 phút 89 trong đêm tri ân Diogo Jota, Dortmund thắng Inter 2-1 phút bù giờ và nhà đầu tư Arab Saudi thăm dò mua Man Utd giá tới 10 tỷ USD.",
        "Cùng các tin nóng thế giới và Việt Nam: Christian Eriksen giải nghệ tuổi 34, Philippe Clement mắc ung thư tuyến tụy, họp báo Fury - Joshua, Spurs gặp Celtics chung kết NBA Cup, Bai Yulu thắng số 1 thế giới snooker; Công an TP.HCM hòa Tampines Rovers 1-1, TP.HCM vượt 500 huy chương cùng kỷ lục cử đẩy 206 kg của Trần Đình Thắng, Quân đội vào chung kết bóng chuyền nam nữ, Lê Quang Liêm vào Ủy ban Huấn luyện FIDE và Trần Quyết Chiến vào vòng đấu chính World Cup billiards Ai Cập.",
    ],
    "fb_hook": "🔥 24 TIN THỂ THAO NÓNG NHẤT 10/12: MBAPPÉ PHÁ KỶ LỤC MESSI HẠ ARSENAL, LIVERPOOL THUA PHÚT 89 & MAN UTD ĐỔI CHỦ?",
    "tiktok_caption": "Điểm nhanh 24 tin nóng thể thao 10/12: Real Madrid thắng Arsenal 4-2, Liverpool thua ngược Porto 1-2, Arab Saudi hỏi mua Man Utd tới 10 tỷ USD, Eriksen giải nghệ, TP.HCM vượt 500 huy chương Đại hội 2026 và Trần Quyết Chiến vào vòng chính World Cup Ai Cập.",
    "sources_line": "📰 Nguồn tin: Sky Sports, BBC Sport, The Guardian, UEFA, Tuổi Trẻ, Thanh Niên, VnExpress, Dân Trí.",
    "hashtags": [
        "#Shorts",
        "#TinNhanh",
        "#DiemDoc",
        "#DiemDocTheThao",
        "#ChampionsLeague",
        "#RealMadrid",
        "#Arsenal",
        "#Mbappe",
        "#Liverpool",
        "#ManUtd",
        "#DaiHoiTheThaoToanQuoc2026",
        "#TranQuyetChien",
    ],
    "thumb": {
        "style": "cyber_split",
        "image": "Tin_01_1.jpg",
        "cards": [
            {"file": "Tin_01_1.jpg", "tag": "REAL 4-2 ARSENAL", "pos": "50% 18%"},
            {"file": "Tin_03_1.jpg", "tag": "LIV 1-2 PORTO", "pos": "50% 20%"},
            {"file": "Tin_05_1.jpg", "tag": "MAN UTD 10 TỶ USD", "pos": "50% 22%"},
        ],
        "kicker": "ĐIỂM NHANH 24 TIN THỂ THAO 10.12",
        "hero_html": '<span class="hl-cyan">24 TIN NHANH!</span><br><span class="hl-white">MBAPPÉ HẠ ARSENAL</span><br><span class="hl-yellow">LIVERPOOL THUA SỐC</span>',
        "line1": "MBAPPÉ HẠ ARSENAL",
        "line2": "LIVERPOOL THUA SỐC",
        "subtitle": "REAL THẮNG 4-2 • PORTO HẠ LIVERPOOL PHÚT 89 • SAUDI HỎI MUA MAN UTD",
        "badge": "24 TIN NHANH",
        "tag_a": "THẾ GIỚI & VN",
        "tag_b": "10.12.2026",
        "hero_size": "70",
        "obj_pos": "50% 18%",
    },
    "items": [
        {
            "id": 0,
            "is_intro": True,
            "pill_label": "MỞ ĐẦU • 10.12",
            "hud_kicker": "ĐIỂM ĐỌC THỂ THAO",
            "hud_title": "24 TIÊU ĐIỂM THỂ THAO 10.12",
            "region": "Tổng hợp",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_01_1.jpg",
            "extra_images": ["Tin_03_1.jpg", "Tin_17_1.jpg"],
            "post_pause_sec": 0.75,
            "news_source": "SKY SPORTS / TUỔI TRẺ",
            "title": "Mở đầu & Điểm nhấn thể thao 10.12.2026",
            "digest_line": "Điểm Đọc tin nhanh 10 tháng 12, đêm rực lửa Champions League cùng những kỷ lục mới tại Đại hội 2026.",
        },
        # ════════════════════════════════════════════════════════════════════
        # CỤM 1 (ƯU TIÊN LÊN ĐẦU): 14 TIN THẾ GIỚI — Giọng Nam (primary)
        # ════════════════════════════════════════════════════════════════════
        {
            "id": 1,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "SKY SPORTS / BBC SPORT",
            "title": "Real Madrid hạ Arsenal 4-2, Mbappé phá kỷ lục ghi bàn của Messi",
            "digest_line": "Real Madrid thắng Arsenal 4-2, giúp Mbappé chạm 78 bàn vượt kỷ lục của Messi và vào thẳng vòng 1/8.",
        },
        {
            "id": 2,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "BBC SPORT / THE GUARDIAN",
            "title": "Thủng lưới 4 bàn trong hiệp một, Arsenal chạm kỷ lục buồn 63 năm",
            "digest_line": "Arsenal lần đầu sau 63 năm thủng bốn bàn hiệp một sân nhà, nối dài chuỗi sáu trận không thắng.",
        },
        {
            "id": 3,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "THE GUARDIAN / BBC SPORT",
            "title": "Liverpool thua ngược Porto phút 89 trong đêm tri ân cố tiền đạo Diogo Jota",
            "digest_line": "Trong đêm tri ân Diogo Jota tại Anfield, Liverpool để Porto thắng ngược 2-1 ở phút 89.",
        },
        {
            "id": 4,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "UEFA / SKY SPORTS",
            "title": "Dortmund hạ Inter Milan phút bù giờ và xác định 6 đội đầu tiên giành vé đi tiếp",
            "digest_line": "Dortmund thắng Inter Milan 2-1 ở phút bù giờ thứ năm, chốt sáu đội đầu tiên vượt vòng bảng.",
        },
        {
            "id": 5,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "THE TELEGRAPH / VNEXPRESS",
            "title": "Nhà đầu tư Arab Saudi thăm dò mua lại Man Utd với mức giá tới 10 tỷ USD",
            "digest_line": "Nhóm nhà đầu tư Arab Saudi thăm dò mua lại Man Utd với định giá lên tới 10 tỷ USD.",
        },
        {
            "id": 6,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "THE GUARDIAN / VNEXPRESS",
            "title": "Hàng thủ Man Utd chạm mốc tệ nhất 62 năm, HLV Pochettino tìm gặp Sir Alex",
            "digest_line": "Hàng thủ Man Utd chạm mốc 17 trận liền thủng lưới, khiến Pochettino tìm gặp Sir Alex xin lời khuyên.",
        },
        {
            "id": 7,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "BBC SPORT / TUỔI TRẺ",
            "title": "Christian Eriksen chính thức giải nghệ ở tuổi 34 sau hai lần biến cố tim mạch",
            "digest_line": "Tiền vệ Christian Eriksen tuyên bố giải nghệ ở tuổi 34 sau hai lần gặp biến cố tim mạch.",
        },
        {
            "id": 8,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "BBC SPORT / SKY SPORTS",
            "title": "HLV trưởng Norwich City Philippe Clement tạm nghỉ vì mắc ung thư tuyến tụy",
            "digest_line": "HLV Philippe Clement của Norwich City phải tạm nghỉ công tác để điều trị bệnh ung thư tuyến tụy.",
        },
        {
            "id": 9,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "SKY SPORTS / BBC SPORT",
            "title": "Họp báo hỗn loạn trước đại chiến Fury gặp Joshua và màn cúp máy của Dana White",
            "digest_line": "Họp báo Fury gặp Joshua nổ ra khẩu chiến, trong lúc Dana White bỏ ngang phỏng vấn với Eddie Hearn.",
        },
        {
            "id": 10,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "THE SUN / DÂN TRÍ",
            "title": "Hai ngôi sao Chelsea bị mời khỏi khách sạn 5 sao tại London vì dắt theo 12 cô gái",
            "digest_line": "Hai ngôi sao Chelsea là Cole Palmer và Morgan Rogers bị cảnh sát mời khỏi khách sạn năm sao.",
        },
        {
            "id": 11,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "NBC SPORTS",
            "title": "Wembanyama và Jayson Tatum đưa Spurs đối đầu Celtics tại chung kết NBA Cup 2026",
            "digest_line": "Wembanyama ghi 35 điểm còn Tatum ghi 33 điểm, đưa Spurs gặp Celtics tại chung kết NBA Cup.",
        },
        {
            "id": 12,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "BWF / SPORTSLINE",
            "title": "Khởi tranh BWF World Tour Finals 2026: Số một thế giới nhận cú sốc ngày ra quân",
            "digest_line": "Tại BWF World Tour Finals, Lakshya Sen gây sốc khi thắng số một thế giới Kunlavut trong 35 phút.",
        },
        {
            "id": 13,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "SKY SPORTS / BBC SPORT",
            "title": "Nữ cơ thủ Bai Yulu làm nên lịch sử khi đánh bại số một thế giới Wu Yize",
            "digest_line": "Nữ cơ thủ Bai Yulu lập kỳ tích lịch sử khi thắng số một thế giới Wu Yize tại Snooker Shoot Out.",
        },
        {
            "id": 14,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "THANH NIÊN / DÂN TRÍ",
            "title": "Đại diện châu Phi thách thức ba ông lớn châu Âu ở bán kết U17 World Cup 2026",
            "digest_line": "Bán kết U17 World Cup tối 10 tháng 12 chứng kiến Tây Ban Nha gặp Senegal và Pháp đấu Ý.",
        },
        # ════════════════════════════════════════════════════════════════════
        # CỤM 2: 10 TIN VIỆT NAM & KHU VỰC — Giọng Nữ (secondary)
        # ════════════════════════════════════════════════════════════════════
        {
            "id": 15,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "news_source": "THANH NIÊN / VNEXPRESS",
            "title": "Olaha Mạnh Đức ghi bàn, CLB Công an TP.HCM vẫn hòa tiếc nuối tại Singapore",
            "digest_line": "Olaha Mạnh Đức mở tỷ số nhưng Công an TP.HCM vẫn bị Tampines Rovers gỡ hòa 1-1 ở Shopee Cup.",
        },
        {
            "id": 16,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "news_source": "THANH NIÊN / TUỔI TRẺ",
            "title": "CLB Công an Hà Nội hướng tới chiến thắng trước Svay Rieng trên sân Hàng Đẫy tối 10/12",
            "digest_line": "Công an Hà Nội quyết tâm thắng Svay Rieng tối 10 tháng 12 và bỏ ngỏ khả năng Quang Hải ra sân.",
        },
        {
            "id": 17,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "news_source": "TUỔI TRẺ / BÁO HẢI PHÒNG",
            "title": "TP.HCM vượt 500 huy chương, lực sĩ Hải Phòng phá kỷ lục quốc gia mức tạ 206 kg",
            "digest_line": "TP.HCM vượt 532 huy chương dẫn đầu Đại hội 2026, còn lực sĩ Trần Đình Thắng phá kỷ lục 206 kg.",
        },
        {
            "id": 18,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "news_source": "THANH NIÊN / DÂN TRÍ",
            "title": "Bóng chuyền Quân đội thắng kép cả nam và nữ trước chủ nhà TP.HCM để vào chung kết",
            "digest_line": "Bóng chuyền Quân đội thắng TP.HCM cả nữ 3-0 và nam 3-2 để cùng giành vé vào chung kết.",
        },
        {
            "id": 19,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "news_source": "THANH NIÊN / DÂN TRÍ",
            "title": "Đoàn Công an Nhân dân giành 4 trên 5 HCV pickleball giữa tranh cãi vợt sai quy định",
            "digest_line": "Công an Nhân dân giành bốn trên năm HCV pickleball, giữa tranh cãi án xử thua đôi nữ Hải Phòng.",
        },
        {
            "id": 20,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "news_source": "TUỔI TRẺ / FIDE",
            "title": "Vượt hơn 800 ứng viên, Lê Quang Liêm được FIDE bổ nhiệm vào Ủy ban Huấn luyện",
            "digest_line": "Vượt hơn 800 ứng viên, Lê Quang Liêm được FIDE bổ nhiệm vào Ủy ban Huấn luyện thế giới.",
        },
        {
            "id": 21,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "news_source": "THANH NIÊN / LAO ĐỘNG",
            "title": "Trần Quyết Chiến ngược dòng thắng người khổng lồ Hà Lan, hẹn đấu số 1 thế giới",
            "digest_line": "Trần Quyết Chiến ngược dòng thắng Sam Van Etten 40-29, vào vòng chính World Cup Ai Cập gặp Cho Myung-woo.",
        },
        {
            "id": 22,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "news_source": "TUỔI TRẺ / THANH NIÊN",
            "title": "FIFA biểu dương bóng đá trẻ Việt Nam, báo Indonesia khen ngợi nền móng nhân sự",
            "digest_line": "FIFA biểu dương U17 Việt Nam, còn báo Indonesia khen bóng đá Việt Nam hưởng lợi từ lứa trẻ.",
        },
        {
            "id": 23,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "news_source": "THANH NIÊN",
            "title": "Báo động hàng công đội tuyển Việt Nam khi tiền đạo nội vắng bóng ở top ghi bàn V-League",
            "digest_line": "Sau mười vòng V-League, chưa có tiền đạo nội nào của đội tuyển Việt Nam lọt top mười ghi bàn.",
        },
        {
            "id": 24,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "news_source": "THANH NIÊN / DÂN TRÍ",
            "title": "Đề xuất đặt cược hợp pháp Ngoại hạng Anh tại Việt Nam với hạn mức 10 triệu đồng mỗi ngày",
            "digest_line": "Bộ Tài chính đề xuất mở đặt cược hợp pháp Ngoại hạng Anh qua internet tối đa 10 triệu đồng mỗi ngày.",
        },
    ],
}

# Gắn ảnh đại diện `Tin_{id:02d}_1.jpg` cho từng tin chính (01–24) theo chuẩn Ken Burns `pan` cũ
for _it in DIGEST_SPECS["items"]:
    if not _it.get("is_intro"):
        _it["image_file"] = f"Tin_{int(_it['id']):02d}_1.jpg"


def validate_specs(cfg: dict) -> None:
    items = cfg["items"]
    intro_items = [x for x in items if x.get("is_intro")]
    news_items = [x for x in items if not x.get("is_intro")]
    assert len(intro_items) == 1, "Phải có đúng 1 item Intro (is_intro=True)"
    assert len(news_items) == 24, f"Expected 24 news items, got {len(news_items)}"

    raw_dump = json.dumps(cfg, ensure_ascii=False)
    if re.search(r"Thể\s*[Cc]ông\s*-\s*Viettel", raw_dump):
        raise AssertionError("Phát hiện dấu gạch nối sai quy chuẩn trong 'Thể Công - Viettel'!")

    seen_vn = False
    for it in news_items:
        reg = it.get("region", "")
        if reg in ("Việt Nam", "Khu vực"):
            seen_vn = True
        elif seen_vn and reg == "Quốc tế":
            raise AssertionError(f"Vi phạm thứ tự: Tin Quốc tế '{it['title']}' nằm sau tin Việt Nam/Khu vực!")

    total_words = 0
    seen_imgs = set()
    seen_ids = set()

    full_seo = f"{cfg['seo_title']} | Điểm Đọc #Shorts"
    if len(full_seo) > 100:
        raise AssertionError(f"SEO title too long ({len(full_seo)}): {full_seo}")

    m_ban_seo = BANNED_PUBLIC_RE.search(full_seo + " " + " ".join(cfg.get("description", [])))
    if m_ban_seo:
        raise AssertionError(f"Từ ngữ cấm trong SEO metadata: '{m_ban_seo.group(0)}'")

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
        ex_list = it.get("extra_images") or []
        for ex in ex_list:
            assert (IMAGES_DIR / ex).exists(), f"Missing extra_image {ex}"
        if not it.get("is_intro"):
            assert it["image_file"] not in seen_imgs, f"Duplicate lead image in digest: {it['image_file']}"
            seen_imgs.add(it["image_file"])
        line = it["digest_line"]
        if BAD_THOUSANDS_RE.search(line):
            raise AssertionError(f"Item {idx} has dot in thousand number: {line}")
        m_ban = BANNED_PUBLIC_RE.search(line + " " + it["title"])
        if m_ban:
            raise AssertionError(f"Item {idx} contains banned word: '{m_ban.group(0)}'")
        for cl in re.split(r"[,;.:—\-]+", line):
            cl_w = len(cl.split())
            if cl_w > 26:
                raise AssertionError(f"Item {idx} clause too long ({cl_w}w > 26w): '{cl}'")
        prepare(line)
        wc = len(line.split())
        total_words += wc
        n_imgs = 1 + len(ex_list)
        tag = "INTRO" if it.get("is_intro") else f"#{it['id']:02d}"
        print(f"  [{idx:02d}] ({tag} {it['voice_gender']:3s} | {n_imgs} ảnh) {wc:2d}w | {it['image_file']:12s} | {line}")

    intro_pause = cfg.get("intro_gap_ms", 750) / 1000.0 if any(x.get("is_intro") for x in items) else 0.0
    other_gaps = max(0, len(news_items) - 1) * (cfg["gap_ms"] / 1000.0)
    est_body = total_words / 3.85 + intro_pause + other_gaps
    print(f"\nTổng số từ: {total_words} từ | Ước lượng body: ~{est_body:.1f}s (+Outro ~6.5s = ~{est_body+6.5:.1f}s < 180s)")
    print(f"SEO Title ({len(full_seo)} chars): {full_seo}")
    assert est_body + 6.5 < 175.0, f"Ước lượng quá sát ngưỡng 180s: {est_body+6.5:.1f}s"


def main() -> None:
    validate_specs(DIGEST_SPECS)
    SHORTS_DIR.mkdir(parents=True, exist_ok=True)
    SPEC_PATH.write_text(json.dumps(DIGEST_SPECS, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[ok] Đã xuất {SPEC_PATH}")


if __name__ == "__main__":
    main()
