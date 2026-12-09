# -*- coding: utf-8 -*-
"""
prepare_digest_09_12.py — Sinh cấu hình `outputs/09.12.2026/shorts/digest_specs.json`
cho Video Short Tin Nhanh 22 Tin (9:16, < 180s) ngày 09.12.2026:
  - Cụm tin Thế giới & Tin nóng lên ĐẦU (14 tin, giọng Nam `primary`), Việt Nam & Khu vực theo SAU (8 tin, giọng Nữ `secondary`).
  - Intro dùng tường thẻ dọc 2 cột ngược chiều (`.intro-vwall`) + câu mở đầu ~4-5s + khoảng nghỉ 0.75s (`intro_gap_ms: 750`).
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

DAY_STR = "09.12.2026"
DAY_DIR = ROOT / "outputs" / DAY_STR
IMAGES_DIR = DAY_DIR / "images"
SHORTS_DIR = DAY_DIR / "shorts"
SPEC_PATH = SHORTS_DIR / "digest_specs.json"


DIGEST_SPECS = {
    "day": DAY_STR,
    "title": "TIN NHANH THỂ THAO 09.12",
    "hide_date_chip": False,
    "out_video_name": "Short_Tin_Nhanh_22_Tin.mp4",
    "gap_ms": 200,
    "intro_gap_ms": 750,
    "seo_title": "Tin nhanh 09/12: Barca hạ Man City, Bayern thua sốc 3-5 & TP.HCM dẫn đầu",
    "description": [
        "Điểm đọc nhanh 22 tin tức thể thao nóng nhất ngày 09/12/2026: Barcelona hạ Man City 2-1 để lên đỉnh bảng Champions League, Bayern Munich đứt mạch 40 trận bất bại sân nhà khi thua Slavia Prague 3-5, Man Utd hứng chịu 28 cú sút vẫn hòa RB Leipzig 1-1, PSG thoát thua Aston Villa phút 88 và Ronaldo trải qua trận đấu trớ trêu khi Al Nassr thắng Al Gharafa 3-1.",
        "Cùng các tin nóng thế giới và Việt Nam: Sindarov thí hậu hạ Gukesh sau 33 nước ở ván 12 Vua cờ Thế giới, Declan Rice gia hạn với Arsenal lương 350000 bảng/tuần, McLaren kháng cáo FIA đòi 7,7 triệu bảng, thương vụ NBA Las Vegas 10,5 tỷ USD; đoàn TP.HCM chạm mốc 179 HCV Đại hội 2026, Lê Quang Liêm giành vàng cờ nhanh, chốt 4 cặp bán kết bóng chuyền, Nguyễn Thành Bảo toàn thắng 3 cao thủ Trung Quốc và Phạm Quốc Thuận vào vòng loại bốn World Cup Ai Cập.",
    ],
    "fb_hook": "🔥 22 TIN THỂ THAO NÓNG NHẤT 09/12: BARCA HẠ MAN CITY, BAYERN THUA SỐC 3-5 & TP.HCM CHẠM MỐC 179 HCV!",
    "tiktok_caption": "Điểm nhanh 22 tin nóng thể thao 09/12: Barcelona đánh bại Man City 2-1, Bayern Munich thua sốc Slavia Prague 3-5, Man Utd hòa RB Leipzig 1-1, Ronaldo đen đủi ở Al Nassr, Lê Quang Liêm giành HCV Đại hội 2026 và TP.HCM chạm mốc 179 HCV.",
    "sources_line": "📰 Nguồn tin: Sky Sports, BBC Sport, The Guardian, ESPN, Tuổi Trẻ, Thanh Niên, VnExpress, Dân Trí.",
    "hashtags": [
        "#Shorts",
        "#TinNhanh",
        "#DiemDoc",
        "#DiemDocTheThao",
        "#ChampionsLeague",
        "#Barcelona",
        "#ManCity",
        "#BayernMunich",
        "#ManUtd",
        "#Ronaldo",
        "#DaiHoiTheThaoToanQuoc2026",
        "#LeQuangLiem",
    ],
    "thumb": {
        "style": "cyber_split",
        "image": "Tin_01_1.jpg",
        "cards": [
            {"file": "Tin_01_1.jpg", "tag": "BARCA 2-1 MAN CITY", "pos": "50% 18%"},
            {"file": "Tin_02_1.jpg", "tag": "BAYERN 3-5 SLAVIA", "pos": "50% 20%"},
            {"file": "Tin_15_1.jpg", "tag": "TP.HCM 179 HCV", "pos": "50% 20%"},
        ],
        "kicker": "ĐIỂM NHANH 22 TIN THỂ THAO 09.12",
        "hero_html": '<span class="hl-cyan">22 TIN NHANH!</span><br><span class="hl-white">BARCA HẠ MAN CITY</span><br><span class="hl-yellow">BAYERN THUA SỐC 3-5</span>',
        "line1": "BARCA HẠ MAN CITY",
        "line2": "BAYERN THUA SỐC 3-5",
        "subtitle": "MAN UTD HÒA HÚ VÍA • RONALDO ĐEN ĐỦI • TP.HCM CHẠM MỐC 179 HCV",
        "badge": "22 TIN NHANH",
        "tag_a": "THẾ GIỚI & VN",
        "tag_b": "09.12.2026",
        "hero_size": "70",
        "obj_pos": "50% 18%",
    },
    "items": [
        {
            "id": 0,
            "is_intro": True,
            "pill_label": "MỞ ĐẦU • 09.12",
            "hud_kicker": "ĐIỂM ĐỌC THỂ THAO",
            "hud_title": "22 TIÊU ĐIỂM THỂ THAO 09.12",
            "region": "Tổng hợp",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_01_1.jpg",
            "extra_images": ["Tin_02_1.jpg", "Tin_15_1.jpg"],
            "post_pause_sec": 0.75,
            "news_source": "SKY SPORTS / TUỔI TRẺ",
            "title": "Mở đầu & Điểm nhấn thể thao 09.12.2026",
            "digest_line": "Điểm Đọc tin nhanh 9 tháng 12, lượt sáu Champions League chấn động cùng bước bứt phá tại Đại hội 2026.",
        },
        # ════════════════════════════════════════════════════════════════════
        # CỤM 1 (ƯU TIÊN LÊN ĐẦU): 14 TIN THẾ GIỚI — Giọng Nam (primary)
        # ════════════════════════════════════════════════════════════════════
        {
            "id": 1,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "SKY SPORTS / THE GUARDIAN",
            "title": "Barcelona đánh bại Man City 2-1, vươn lên đỉnh bảng Champions League",
            "digest_line": "Barcelona hạ Man City 2-1 nhờ bàn quyết định của Raphinha, vươn lên đỉnh bảng Champions League.",
        },
        {
            "id": 2,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "THE GUARDIAN / TUỔI TRẺ",
            "title": "Địa chấn tại Munich: Bayern Munich thảm bại 3-5 trước Slavia Prague",
            "digest_line": "Bayern Munich thảm bại 3-5 trước Slavia Prague, đứt mạch 40 trận bất bại sân nhà vòng bảng từ 2013.",
        },
        {
            "id": 3,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "BBC SPORT / SKY SPORTS",
            "title": "Hứng chịu 28 cú sút, Man Utd hòa hú vía RB Leipzig tại Old Trafford",
            "digest_line": "Hứng chịu 28 cú sút và hai lần bóng dội khung gỗ, Man Utd hòa hú vía RB Leipzig 1-1.",
        },
        {
            "id": 4,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "THE GUARDIAN / VNEXPRESS",
            "title": "PSG thoát thua Aston Villa ở phút 88 nhờ pha dứt điểm trúng đích duy nhất",
            "digest_line": "PSG cầm hòa Aston Villa 1-1 ở phút 88 nhờ cú đánh đầu của Pacho, giữ vững mạch bất bại.",
        },
        {
            "id": 5,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "ESPN / VNEXPRESS",
            "title": "Ronaldo trải qua trận đấu đen đủi khó tin khi Al Nassr hạ Al Gharafa 3-1",
            "digest_line": "Al Nassr thắng Al Gharafa 3-1 trong ngày Ronaldo sút vọt xà, kiến tạo cho đối thủ và bị nẫng bàn 989.",
        },
        {
            "id": 6,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "THE GUARDIAN / FIDE",
            "title": "Sinh nhật tuổi 21 hoàn hảo: Sindarov thí hậu hạ Gukesh sau 33 nước ở ván 12",
            "digest_line": "Đúng sinh nhật tuổi 21, Sindarov thí hậu hạ Gukesh sau 33 nước để dẫn 7-5 ở chung kết Vua cờ.",
        },
        {
            "id": 7,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "BBC SPORT / THE GUARDIAN",
            "title": "Arsenal trói chân Declan Rice đến năm 2031 với mức lương 350000 bảng mỗi tuần",
            "digest_line": "Arsenal gia hạn hợp đồng với Declan Rice đến năm 2031, nâng lương lên 350000 bảng mỗi tuần.",
        },
        {
            "id": 8,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "BBC SPORT / SKY SPORTS",
            "title": "McLaren nộp đơn kháng cáo FIA đòi lại 7,7 triệu bảng vụ phạt Lando Norris",
            "digest_line": "McLaren nộp đơn kháng cáo FIA án phạt Lando Norris nhằm đòi lại vị trí thứ ba và 7,7 triệu bảng.",
        },
        {
            "id": 9,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "VNEXPRESS / SEMPREMILAN",
            "title": "HLV Ruben Amorim cân bằng kỷ lục 74 năm cùng AC Milan sau khi rời Man Utd",
            "digest_line": "Thắng Parma 1-0, Ruben Amorim đạt 10 thắng lợi sau 14 vòng Serie A, cân bằng kỷ lục 74 năm của AC Milan.",
        },
        {
            "id": 10,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "SKY SPORTS / VNEXPRESS",
            "title": "Mourinho đùa đòi huy chương của Bernardo Silva và bảo vệ Vinicius trước trận Arsenal",
            "digest_line": "Trước trận gặp Arsenal, Mourinho đùa đòi lại huy chương 2018 từ Bernardo Silva và lên tiếng bảo vệ Vinicius.",
        },
        {
            "id": 11,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "BBC SPORT / TNT SPORTS",
            "title": "Bàng hoàng vụ nữ vận động viên 20 tuổi người Ethiopia bị sát hại tại nhà riêng",
            "digest_line": "Làng điền kinh thế giới bàng hoàng trước tin nữ tuyển thủ 20 tuổi Frehiwot Gesese bị sát hại tại Ethiopia.",
        },
        {
            "id": 12,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "BBC SPORT / VNEXPRESS",
            "title": "Lionel Messi trải lòng về nỗi đau mất cha và cân nhắc giải nghệ từng năm một",
            "digest_line": "Chia sẻ trên ESPN, Lionel Messi thừa nhận nỗi đau mất cha khiến anh chỉ cân nhắc chuyện giải nghệ từng năm một.",
        },
        {
            "id": 13,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "BBC SPORT / IOC",
            "title": "Chủ tịch IOC Kirsty Coventry phản đối trừng phạt vận động viên vì chiến tranh",
            "digest_line": "Chủ tịch IOC Kirsty Coventry khẳng định vận động viên không thể bị trừng phạt hoặc tẩy chay vì xung đột chính trị.",
        },
        {
            "id": 14,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "ESPN / FORBES",
            "title": "Nữ tỷ phú thừa kế Walmart dẫn đầu thương vụ mua đội NBA Las Vegas 10,5 tỷ USD",
            "digest_line": "Nữ tỷ phú thừa kế Walmart dẫn đầu thương vụ mua suất đội bóng rổ NBA Las Vegas giá kỷ lục 10,5 tỷ USD.",
        },
        # ════════════════════════════════════════════════════════════════════
        # CỤM 2: 8 TIN VIỆT NAM & KHU VỰC — Giọng Nữ (secondary)
        # ════════════════════════════════════════════════════════════════════
        {
            "id": 15,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "news_source": "TUỔI TRẺ / VOV",
            "title": "TP.HCM chạm mốc 179 HCV, Hà Nội vượt 150 HCV và kỷ lục cử tạ liên tiếp bị phá",
            "digest_line": "Tại Đại hội 2026, đoàn TP.HCM dẫn đầu với 179 HCV, Hà Nội bám đuổi với 154 HCV cùng nhiều kỷ lục cử tạ.",
        },
        {
            "id": 16,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "news_source": "TUỔI TRẺ / THANH NIÊN",
            "title": "Xuất hiện tại Đại hội Thể thao toàn quốc, Lê Quang Liêm lập tức giành HCV",
            "digest_line": "Ra quân trong màu áo TP.HCM, Lê Quang Liêm và Nguyễn Thị Mai Hưng giành ngay HCV cờ nhanh đôi nam nữ.",
        },
        {
            "id": 17,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "news_source": "THANH NIÊN / DÂN TRÍ",
            "title": "Xác định bốn cặp bán kết bóng chuyền đầy duyên nợ giữa TP.HCM và Quân Đội",
            "digest_line": "Bán kết bóng chuyền Đại hội 2026 chứng kiến cả nam lẫn nữ TP.HCM chạm trán hai đội Quân Đội.",
        },
        {
            "id": 18,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "news_source": "THANH NIÊN / TUỔI TRẺ",
            "title": "CLB Công an TP.HCM tự tin đánh bại Tampines Rovers để chiếm ngôi đầu bảng",
            "digest_line": "Tối 9 tháng 12, CLB Công an TP.HCM quyết tâm hạ Tampines Rovers tại Singapore để độc chiếm ngôi đầu Shopee Cup.",
        },
        {
            "id": 19,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "news_source": "TUỔI TRẺ",
            "title": "Nguyễn Thành Bảo thi đấu bùng nổ, thắng cả 3 cao thủ cờ tướng Trung Quốc",
            "digest_line": "Kỳ thủ Nguyễn Thành Bảo toàn thắng cả 3 cao thủ Trung Quốc, giúp Việt Nam dẫn Quảng Tây 28-20 ở Cúp Bát Hùng.",
        },
        {
            "id": 20,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "news_source": "THANH NIÊN / THỂ THAO VH",
            "title": "Billiards World Cup Ai Cập: Phạm Quốc Thuận vào vòng loại bốn sau màn fair-play",
            "digest_line": "Cơ thủ Phạm Quốc Thuận giành ngôi nhất bảng vào vòng loại bốn World Cup Ai Cập sau trận cầu fair-play.",
        },
        {
            "id": 21,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "news_source": "TUỔI TRẺ / THANH NIÊN",
            "title": "Chỉ đá 3 trận, tiền vệ Chu Ngọc Nguyễn Lực vẫn lọt top chỉ số U17 World Cup",
            "digest_line": "Tiền vệ Chu Ngọc Nguyễn Lực lọt top rê bóng tại U17 World Cup và đã được trao cơ hội tại V-League.",
        },
        {
            "id": 22,
            "region": "Khu vực",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "news_source": "TUỔI TRẺ / VNEXPRESS",
            "title": "Bóng đá Thái Lan khốn khổ vì gánh nặng nợ nần từ Liên đoàn tới câu lạc bộ",
            "digest_line": "Bóng đá Thái Lan lao đao vì nợ nần bản quyền truyền hình, buộc cắt VAR hạng Nhì và nhiều đội nợ lương cầu thủ.",
        },
    ],
}

# Gắn ảnh đại diện `Tin_{id:02d}_1.jpg` cho từng tin chính (01–22) theo chuẩn Ken Burns `pan` cũ
for _it in DIGEST_SPECS["items"]:
    if not _it.get("is_intro"):
        _it["image_file"] = f"Tin_{int(_it['id']):02d}_1.jpg"


def validate_specs(cfg: dict) -> None:
    items = cfg["items"]
    intro_items = [x for x in items if x.get("is_intro")]
    news_items = [x for x in items if not x.get("is_intro")]
    assert len(intro_items) == 1, "Phải có đúng 1 item Intro (is_intro=True)"
    assert len(news_items) == 22, f"Expected 22 news items, got {len(news_items)}"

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
