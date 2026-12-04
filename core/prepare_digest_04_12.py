# -*- coding: utf-8 -*-
"""
prepare_digest_04_12.py — Sinh cấu hình `outputs/04.12.2026/shorts/digest_specs.json`
cho Video Short Tin Nhanh 24 Tin (9:16, < 180s) ngày 04.12.2026:
  - Cụm tin Thế giới & Tin nóng lên ĐẦU (16 tin, giọng Nam `primary`), Việt Nam & Khu vực theo SAU (8 tin, giọng Nữ `secondary`).
  - Tích hợp câu dẫn mở đầu Open-Loop (~5s) + khoảng nghỉ 0.75s (`intro_gap_ms: 750`) trước Tin 01.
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

DAY_STR = "04.12.2026"
DAY_DIR = ROOT / "outputs" / DAY_STR
IMAGES_DIR = DAY_DIR / "images"
SHORTS_DIR = DAY_DIR / "shorts"
SPEC_PATH = SHORTS_DIR / "digest_specs.json"


DIGEST_SPECS = {
    "day": DAY_STR,
    "title": "TIN NHANH THỂ THAO 04.12",
    "hide_date_chip": False,
    "out_video_name": "Short_Tin_Nhanh_24_Tin.mp4",
    "gap_ms": 200,
    "intro_gap_ms": 750,
    "seo_title": "Tin nhanh 04/12: MU 39,4% xuống hạng, Yamal nghỉ hết năm và địa chấn Cúp Đức",
    "description": [
        "Điểm đọc nhanh 24 tin tức thể thao nóng nhất ngày 04/12/2026: Eintracht Frankfurt vùi dập Borussia Dortmund 5-2 tại Cúp Quốc gia Đức, siêu máy tính Opta cảnh báo Man Utd đối mặt 39,42% nguy cơ xuống hạng giữa căng thẳng Pochettino và Bruno Fernandes, Lamine Yamal nghỉ hết năm 2026, Tottenham hòa Fulham 1-1 cùng 6 kỷ lục thế giới mới tại Giải Bơi ngắn Bắc Kinh.",
        "Tiếp nối bằng tâm điểm thể thao Việt Nam & khu vực: Phnom Penh Crown tạo kỳ tích lịch sử cho Campuchia ở Cúp C2 châu Á, hai tuyển thủ U17 Việt Nam đạt tốc độ 33,8 km/h từ dữ liệu FIFA, Hàn Quốc bổ nhiệm HLV Roberto Moreno và diễn biến Đại hội Thể thao toàn quốc 2026.",
    ],
    "fb_hook": "🔥 24 TIN THỂ THAO NÓNG NHẤT 04/12: MU 39,4% NGUY CƠ XUỐNG HẠNG, YAMAL NGHỈ HẾT NĂM & FRANKFURT 5-2 DORTMUND!",
    "tiktok_caption": "Điểm nhanh 24 tin nóng thể thao 04/12: Siêu máy tính Opta cảnh báo MU 39,42% nguy cơ xuống hạng, nội bộ MU căng thẳng, Lamine Yamal chấn thương nghỉ hết năm, Frankfurt thắng Dortmund 5-2, Tottenham hòa 1-1, cùng U17 Việt Nam đạt tốc độ 33,8 km/h!",
    "sources_line": "📰 Nguồn tin: BBC Sport, Sky Sports, The Guardian, ESPN, Thanh Niên, VnExpress, Tuổi Trẻ, Dân Trí.",
    "hashtags": [
        "#Shorts",
        "#TinNhanh",
        "#DiemDoc",
        "#DiemDocTheThao",
        "#ManUtd",
        "#Barcelona",
        "#LamineYamal",
        "#Dortmund",
        "#NgoaiHangAnh",
        "#U17WorldCup",
        "#U17VietNam",
        "#DaiHoiTheThaoToanQuoc2026",
    ],
    "thumb": {
        "style": "cyber_split",
        "image": "Tin_03_2.jpg",
        "cards": [
            {"file": "Tin_03_2.jpg", "tag": "MU 39,4%", "pos": "52% 20%"},
            {"file": "Tin_04_2.jpg", "tag": "YAMAL", "pos": "center 22%"},
            {"file": "Tin_01_4.jpg", "tag": "5-2 DORTMUND", "pos": "40% 18%"},
        ],
        "kicker": "ĐIỂM NHANH 24 TIN THỂ THAO 04.12",
        "hero_html": '<span class="hl-cyan">24 TIN NHANH!</span><br><span class="hl-white">MU 39,4% XUỐNG HẠNG</span><br><span class="hl-yellow">YAMAL NGHỈ HẾT NĂM</span>',
        "line1": "MU 39,4% XUỐNG HẠNG",
        "line2": "YAMAL NGHỈ HẾT NĂM",
        "subtitle": "FRANKFURT 5-2 DORTMUND • TOTTENHAM 1-1 • U17 VIỆT NAM",
        "badge": "24 TIN NHANH",
        "tag_a": "THẾ GIỚI & VN",
        "tag_b": "04.12.2026",
        "hero_size": "70",
        "obj_pos": "52% 20%",
    },
    "items": [
        {
            "id": 0,
            "is_intro": True,
            "pill_label": "MỞ ĐẦU • 04.12",
            "region": "Tổng hợp",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_03_2.jpg",
            "extra_images": ["Tin_04_2.jpg", "Tin_01_4.jpg"],
            "post_pause_sec": 0.75,
            "news_source": "BBC SPORT / VNEXPRESS",
            "title": "Mở đầu & Điểm nhấn thể thao 04.12.2026",
            "digest_line": "Điểm Đọc tin nhanh 4 tháng 12, Ngoại hạng Anh dậy sóng với cảnh báo rớt hạng của MU cùng tin thể thao Việt Nam ngay sau đây.",
        },
        # ════════════════════════════════════════════════════════════════════
        # CỤM 1 (ƯU TIÊN LÊN ĐẦU): 16 TIN THẾ GIỚI — Giọng Nam (primary)
        # ════════════════════════════════════════════════════════════════════
        {
            "id": 1,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_01_4.jpg",
            "news_source": "BUNDESLIGA / BEIN SPORTS",
            "title": "Eintracht Frankfurt thắng Borussia Dortmund 5-2 vào tứ kết Cúp Đức",
            "digest_line": "Eintracht Frankfurt vùi dập Borussia Dortmund 5-2, nhờ cú hat-trick của Ebnoutalib để vào tứ kết Cúp Quốc gia Đức.",
        },
        {
            "id": 2,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_02_1.jpg",
            "news_source": "DÂN TRÍ / OPTA",
            "title": "Siêu máy tính Opta dự đoán Man Utd có 39,42% nguy cơ xuống hạng",
            "digest_line": "Siêu máy tính Opta cảnh báo Man Utd chịu 39,42% nguy cơ xuống hạng, nhưng vẫn dự đoán họ trụ lại thứ 17.",
        },
        {
            "id": 3,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_03_2.jpg",
            "news_source": "TUỔI TRẺ / DAILY EXPRESS",
            "title": "Nội bộ Man Utd căng thẳng giữa HLV Pochettino và Bruno Fernandes",
            "digest_line": "Nội bộ Old Trafford rúng động vì căng thẳng giữa HLV Pochettino và đội trưởng Bruno Fernandes, kèm tin bán Rashford.",
        },
        {
            "id": 4,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_04_2.jpg",
            "news_source": "BBC SPORT / SI",
            "title": "Lamine Yamal chấn thương gân kheo, nghỉ hết năm 2026",
            "digest_line": "Ngôi sao trẻ Lamine Yamal dính chấn thương gân kheo, phải nghỉ thi đấu hết năm 2026 và lỡ đại chiến Manchester City.",
        },
        {
            "id": 5,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_05_1.jpg",
            "news_source": "BBC SPORT / SKY SPORTS",
            "title": "Tottenham hòa Fulham 1-1 nhờ bàn gỡ phút 60 của Lucas Bergvall",
            "digest_line": "Tottenham thoát thua trên sân nhà khi hòa Fulham 1-1, nhờ pha dứt điểm đổi hướng phút 60 của Lucas Bergvall.",
        },
        {
            "id": 6,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_06_1.jpg",
            "news_source": "BBC FOOTBALL / VNEXPRESS",
            "title": "Ban trọng tài Anh thừa nhận hai sai sót lớn tại Ngoại hạng Anh",
            "digest_line": "Ban trọng tài Anh thừa nhận hai sai sót lớn, ở trận Arsenal gặp Man City và chiến thắng của Liverpool.",
        },
        {
            "id": 7,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_07_3.jpg",
            "news_source": "THANH NIÊN / DÂN TRÍ",
            "title": "Argentina, Brazil, Ý và Tây Ban Nha vào tứ kết U17 World Cup",
            "digest_line": "Bốn cái tên đầu tiên vào tứ kết U17 World Cup 2026 gọi tên Argentina, Brazil, tuyển Ý và Tây Ban Nha.",
        },
        {
            "id": 8,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_08_1.jpg",
            "news_source": "BEIN SPORTS / LIVESCORES",
            "title": "Juventus thắng Sassuolo 2-1 vào tứ kết Cúp Quốc gia Ý",
            "digest_line": "Juventus vượt qua Sassuolo với tỷ số 2-1, để giành tấm vé bước vào vòng tứ kết Cúp Quốc gia Ý.",
        },
        {
            "id": 9,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_09_1.jpg",
            "news_source": "TUỔI TRẺ",
            "title": "Barcelona hưởng lợi bản quyền khi Real Madrid bị cắt sóng tại Trung Quốc",
            "digest_line": "Barcelona hưởng lợi lớn về bản quyền tại Trung Quốc, sau khi các trận của Real Madrid bị cắt sóng.",
        },
        {
            "id": 10,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_10_1.jpg",
            "news_source": "VNEXPRESS",
            "title": "Cướp đột nhập biệt thự hành hung cựu tiền đạo Roberto Soldado",
            "digest_line": "Bốn tên cướp bịt mặt đột nhập biệt thự tại Valencia, hành hung cựu tiền đạo Tây Ban Nha Roberto Soldado.",
        },
        {
            "id": 11,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_11_1.jpg",
            "news_source": "THE GUARDIAN SPORT",
            "title": "Quan chức FIFA từng phản đối khoản chi thuế 4 triệu USD cho Infantino",
            "digest_line": "Tài liệu nội bộ tiết lộ quan chức cấp cao FIFA từng phản đối khoản thanh toán thuế 4 triệu USD cho Gianni Infantino.",
        },
        {
            "id": 12,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_12_4.jpg",
            "news_source": "THE GUARDIAN / CBC",
            "title": "Giải Bơi ngắn Bắc Kinh phá thêm 6 kỷ lục thế giới trong đêm thứ ba",
            "digest_line": "Giải Bơi ngắn Thế giới Bắc Kinh phá thêm 6 kỷ lục thế giới, nâng tổng số kỷ lục sau ba ngày lên 19.",
        },
        {
            "id": 13,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_13_1.jpg",
            "news_source": "THE GUARDIAN / FIDE",
            "title": "Javokhir Sindarov dẫn trước D. Gukesh 5-3 tại Cờ vua Thế giới",
            "digest_line": "Hòa ván tám Cờ vua Thế giới 2026, kỳ thủ Javokhir Sindarov giữ cách biệt 5-3 trước đương kim vô địch D. Gukesh.",
        },
        {
            "id": 14,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_14_1.jpg",
            "news_source": "BBC SPORT / SKY SPORTS",
            "title": "Tiger Woods đánh 77 gậy ngày tái xuất sau 867 ngày nghỉ thi đấu",
            "digest_line": "Huyền thoại Tiger Woods đánh 77 gậy trong ngày tái xuất tại Hero World Challenge, sau đúng 867 ngày vắng bóng.",
        },
        {
            "id": 15,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_15_1.jpg",
            "news_source": "BBC SPORT / SKY SPORTS",
            "title": "Judd Trump thắng 6-2 hẹn đấu Ronnie O'Sullivan ở tứ kết UK Championship",
            "digest_line": "Tại Snooker UK Championship, Judd Trump thắng thuyết phục 6-2 để hẹn đại chiến với Ronnie O'Sullivan ở tứ kết.",
        },
        {
            "id": 16,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_16_1.jpg",
            "news_source": "ESPN",
            "title": "Sacramento Kings sa thải HLV Doug Christie sau khởi đầu 2-19",
            "digest_line": "Giải bóng rổ NBA rúng động khi Sacramento Kings sa thải HLV Doug Christie, sau khởi đầu tệ hại 2 thắng 19 thua.",
        },
        # ════════════════════════════════════════════════════════════════════
        # CỤM 2: 8 TIN VIỆT NAM & KHU VỰC — Giọng Nữ (secondary)
        # ════════════════════════════════════════════════════════════════════
        {
            "id": 17,
            "region": "Khu vực",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_17_2.jpg",
            "news_source": "TUỔI TRẺ",
            "title": "Phnom Penh Crown làm nên lịch sử cho Campuchia tại Cúp C2 châu Á",
            "digest_line": "Phnom Penh Crown tạo kỳ tích cho bóng đá Campuchia, khi giành vé vào vòng 1/8 Cúp C2 châu Á.",
        },
        {
            "id": 18,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_18_1.jpg",
            "news_source": "TUỔI TRẺ",
            "title": "Hai tuyển thủ U17 Việt Nam đạt tốc độ 33,8 km/h theo FIFA",
            "digest_line": "Dữ liệu FIFA ghi nhận hai tuyển thủ U17 Việt Nam đạt tốc độ 33,8 km/h, tiệm cận nhóm nhanh nhất World Cup.",
        },
        {
            "id": 19,
            "region": "Khu vực",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_19_1.jpg",
            "news_source": "DÂN TRÍ",
            "title": "Hàn Quốc bổ nhiệm HLV Roberto Moreno chạm trán tuyển Việt Nam",
            "digest_line": "Liên đoàn Bóng đá Hàn Quốc bổ nhiệm HLV Roberto Moreno, người sẽ chạm trán tuyển Việt Nam tại Asian Cup 2027.",
        },
        {
            "id": 20,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_20_1.jpg",
            "news_source": "TUỔI TRẺ",
            "title": "Đoàn TP.HCM chạm mốc 154 HCV tại Đại hội Thể thao toàn quốc 2026",
            "digest_line": "Trên bảng tổng sắp Đại hội Thể thao toàn quốc 2026, đoàn TP.HCM bứt phá chạm mốc 154 huy chương vàng.",
        },
        {
            "id": 21,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_21_1.jpg",
            "news_source": "TUỔI TRẺ / THỂ THAO VĂN HÓA",
            "title": "Bóng chuyền nữ TP.HCM thắng sốc Ninh Bình 3-1 ở Đại hội toàn quốc",
            "digest_line": "Bóng chuyền nữ TP.HCM tạo địa chấn tại Đại hội toàn quốc, khi đánh bại ứng viên vô địch Ninh Bình 3-1.",
        },
        {
            "id": 22,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_22_1.jpg",
            "news_source": "VNEXPRESS",
            "title": "Tượng đài điền kinh Quách Thị Lan giải nghệ sau 16 năm",
            "digest_line": "Tượng đài điền kinh Quách Thị Lan chính thức giải nghệ, khép lại 16 năm thi đấu đỉnh cao với nhiều cột mốc vàng.",
        },
        {
            "id": 23,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_23_1.jpg",
            "news_source": "TUỔI TRẺ",
            "title": "MMA Việt Nam lần đầu tranh 10 bộ huy chương Đại hội toàn quốc",
            "digest_line": "83 võ sĩ MMA Việt Nam bước vào tranh tài 10 bộ huy chương, đánh dấu lần đầu tiên môn này góp mặt Đại hội.",
        },
        {
            "id": 24,
            "region": "Khu vực",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_24_1.jpg",
            "news_source": "THANH NIÊN / DÂN TRÍ",
            "title": "HLV Park Hang-seo gửi thư cho Madam Pang thúc đẩy VAR ở Thai League 2",
            "digest_line": "HLV Park Hang-seo gửi thư riêng tới Chủ tịch Madam Pang, thúc đẩy việc đưa công nghệ VAR vào Thai League 2.",
        },
    ],
}


def validate_specs(cfg: dict) -> None:
    from diemdoc.tts_text import prepare
    from qa_precheck import BAD_THOUSANDS_RE, BANNED_PUBLIC_RE

    items = cfg["items"]
    news_items = [it for it in items if not it.get("is_intro")]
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
        for ex in it.get("extra_images") or []:
            assert (IMAGES_DIR / ex).exists(), f"Missing extra_image {ex}"
        if not it.get("is_intro"):
            assert it["image_file"] not in seen_imgs, f"Duplicate image in digest: {it['image_file']}"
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
        tag = "INTRO" if it.get("is_intro") else f"#{it['id']:02d}"
        print(f"  [{idx:02d}] ({tag} {it['voice_gender']:3s} | {it['region']:8s}) {wc:2d}w | {it['image_file']:12s} | {line}")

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
