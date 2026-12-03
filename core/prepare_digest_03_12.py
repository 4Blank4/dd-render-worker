# -*- coding: utf-8 -*-
"""
prepare_digest_03_12.py — Sinh cấu hình `outputs/03.12.2026/shorts/digest_specs.json`
cho Video Short Tin Nhanh 25 Tin (9:16, < 180s) ngày 03.12.2026:
  - Tuân thủ quy chuẩn mới (03.12.2026):
    1) Cụm tin Thế giới & Tin nóng lên ĐẦU (15 tin, giọng Nam), Việt Nam & Khu vực theo SAU (10 tin, giọng Nữ).
    2) Tên CLB viết chuẩn báo chí phổ thông: "Thể Công Viettel" (không dùng dấu gạch nối).
  - Tích hợp câu dẫn mở đầu (~5s) + khoảng nghỉ 0.75s (`intro_gap_ms: 750`) trước Tin 01.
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

DAY_STR = "03.12.2026"
DAY_DIR = ROOT / "outputs" / DAY_STR
IMAGES_DIR = DAY_DIR / "images"
SHORTS_DIR = DAY_DIR / "shorts"
SPEC_PATH = SHORTS_DIR / "digest_specs.json"


DIGEST_SPECS = {
    "day": DAY_STR,
    "title": "TIN NHANH THỂ THAO 03.12",
    "hide_date_chip": False,
    "out_video_name": "Short_Tin_Nhanh_25_Tin.mp4",
    "gap_ms": 200,
    "intro_gap_ms": 750,
    "seo_title": "Tin nhanh 03/12: Man Utd thua ngược, Chelsea thắng phút bù & Thể Công Viettel",
    "description": [
        "Điểm đọc nhanh 25 tin tức thể thao nóng nhất ngày 03/12/2026, mở đầu với loạt diễn biến bùng nổ tại Ngoại hạng Anh, La Liga, Al Nassr, cầu lông BWF, đua xe F1 Daytona, quyền anh, MMA, bơi lội và cờ vua thế giới.",
        "Tiếp nối bằng tâm điểm thể thao Việt Nam: Thể Công Viettel nhận thất bại 0-1 trước Persib Bandung, CLB Công an Hà Nội đối diện bài toán sinh tử ở Cúp C1 châu Á, Chủ tịch FIFA khen siêu phẩm của Sỹ Bách cùng cục diện Đại hội Thể thao toàn quốc 2026.",
    ],
    "fb_hook": "🔥 25 TIN THỂ THAO NÓNG NHẤT 03/12: MAN UTD LẬP KỶ LỤC BUỒN, CHELSEA PHÚT BÙ GIỜ & THỂ CÔNG VIETTEL!",
    "tiktok_caption": "Điểm nhanh 25 tin nóng thể thao 03/12: Man Utd thua Newcastle 1-2 lập kỷ lục tệ nhất 105 năm, Chelsea và Liverpool thắng nghẹt thở phút bù giờ, Arsenal hụt hơi, Barcelona và Real Madrid thắng đậm, nối tiếp bằng Thể Công Viettel thua 0-1, CAHN và Đại hội TDTT 2026!",
    "sources_line": "📰 Nguồn tin: BBC Sport, Sky Sports, The Guardian, VnExpress, Thanh Niên, Tuổi Trẻ, Dân Trí.",
    "hashtags": [
        "#Shorts",
        "#TinNhanh",
        "#DiemDoc",
        "#DiemDocTheThao",
        "#NgoaiHangAnh",
        "#ManUtd",
        "#Chelsea",
        "#Liverpool",
        "#Barcelona",
        "#TheCongViettel",
        "#CongAnHaNoi",
        "#DaiHoiTheThaoToanQuoc2026",
    ],
    "thumb": {
        "style": "magazine_bento",
        "image": "Tin_11_1.jpg",
        "cards": [
            {"file": "Tin_11_1.jpg", "tag": "MAN UTD 1-2", "pos": "center 20%"},
            {"file": "Tin_12_1.jpg", "tag": "CHELSEA 2-1", "pos": "center 20%"},
            {"file": "Tin_01_1.jpg", "tag": "THỂ CÔNG VIETTEL", "pos": "center 20%"},
        ],
        "kicker": "ĐIỂM NHANH 25 TIN THỂ THAO 03.12",
        "hero_html": '<span class="hl-cyan">25 TIN NHANH!</span><br><span class="hl-white">MAN UTD THUA SỐC</span><br><span class="hl-yellow">CHELSEA PHÚT BÙ</span>',
        "line1": "MAN UTD THUA SỐC",
        "line2": "CHELSEA THẮNG BÙ",
        "subtitle": "LIVERPOOL 2-1 • ARSENAL 1-1 • THỂ CÔNG VIETTEL 0-1",
        "badge": "25 TIN NHANH",
        "tag_a": "THẾ GIỚI & VN",
        "tag_b": "03.12.2026",
        "hero_size": "70",
        "obj_pos": "center 20%",
    },
    "items": [
        # Intro — Câu dẫn mở đầu (~5s) + nghỉ 0.75s trước Tin 01
        {
            "id": 0,
            "is_intro": True,
            "pill_label": "MỞ ĐẦU • 03.12",
            "region": "Tổng hợp",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_11_1.jpg",
            "extra_images": ["Tin_12_1.jpg", "Tin_01_1.jpg"],
            "post_pause_sec": 0.75,
            "news_source": "BBC SPORT / VNEXPRESS",
            "title": "Mở đầu & Điểm nhấn thể thao 03.12.2026",
            "digest_line": "Điểm Đọc tin nhanh 3 tháng 12, đêm Ngoại hạng Anh dậy sóng cùng tâm điểm bóng đá Việt Nam, bắt đầu ngay sau đây.",
        },
        # ════════════════════════════════════════════════════════════════════
        # CỤM 1 (ƯU TIÊN LÊN ĐẦU): 15 TIN THẾ GIỚI & TIN NÓNG — Giọng Nam (primary)
        # ════════════════════════════════════════════════════════════════════
        {
            "id": 1,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_11_1.jpg",
            "news_source": "BBC SPORT / SKY SPORTS",
            "title": "Man Utd thua Newcastle 1-2, Pochettino lập kỷ lục tệ nhất 105 năm",
            "digest_line": "Man Utd thua Newcastle 1-2, nối dài 11 trận không thắng khiến Pochettino lập kỷ lục khởi đầu tệ nhất 105 năm.",
        },
        {
            "id": 2,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_12_1.jpg",
            "news_source": "SKY SPORTS / THE GUARDIAN",
            "title": "Chelsea ghi hai bàn phút bù hạ Crystal Palace 2-1, cứu ghế Xabi Alonso",
            "digest_line": "Chelsea ghi liên tiếp hai bàn phút bù giờ để thắng ngược Crystal Palace 2-1, tạm giải cứu ghế cho Xabi Alonso.",
        },
        {
            "id": 3,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_13_1.jpg",
            "news_source": "BBC SPORT / SKY SPORTS",
            "title": "Tân binh 123 triệu bảng Barcola ghi bàn phút 95 giúp Liverpool thắng 2-1",
            "digest_line": "Tân binh 123 triệu bảng Bradley Barcola lập công phút 95, giúp Liverpool thắng nghẹt thở Sunderland 2-1 trên sân nhà.",
        },
        {
            "id": 4,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_14_1.jpg",
            "news_source": "THE GUARDIAN / BBC SPORT",
            "title": "Arsenal mất thắng phút 88 trước Brentford, nối dài mạch 4 trận hòa",
            "digest_line": "Đội đầu bảng Arsenal đánh rơi chiến thắng ở phút 88 trên sân Brentford, nối dài chuỗi bốn trận hòa liên tiếp.",
        },
        {
            "id": 5,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_15_1.jpg",
            "news_source": "SKY SPORTS / BBC SPORT",
            "title": "Haaland lập cột mốc 178 bàn giúp Man City thắng Leeds 2-0",
            "digest_line": "Enzo Fernández và Erling Haaland cùng ghi bàn, giúp Man City thắng Leeds United 2-0 để ngắt chuỗi khủng hoảng.",
        },
        {
            "id": 6,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_17_1.jpg",
            "news_source": "BBC FOOTBALL / DÂN TRÍ",
            "title": "Lamine Yamal tỏa sáng giúp Barcelona đánh bại Atlético Madrid 2-1",
            "digest_line": "Tại La Liga, màn tỏa sáng của Lamine Yamal cùng quả phạt đền từ Raphinha giúp Barcelona thắng Atlético Madrid 2-1.",
        },
        {
            "id": 7,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_18_1.jpg",
            "news_source": "BBC SPORT / VNEXPRESS",
            "title": "Güler rực sáng giúp Real Madrid thắng 4-0, Mourinho ví Bellingham như ngồi tù",
            "digest_line": "Thiếu Bellingham vì án treo giò, Arda Güler vẫn rực sáng giúp Real Madrid đè bẹp Real Sociedad 4-0.",
        },
        {
            "id": 8,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_16_1.jpg",
            "news_source": "SKY SPORTS / THE GUARDIAN",
            "title": "Thần đồng 17 tuổi Brian Madjo ghi bàn sau 54 giây giúp Aston Villa thắng 2-1",
            "digest_line": "Vào sân thay người, thần đồng 17 tuổi Brian Madjo ghi bàn sau 54 giây giúp Aston Villa hạ Everton 2-1.",
        },
        {
            "id": 9,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_19_1.jpg",
            "news_source": "VNEXPRESS / BBC SPORT",
            "title": "Al Nassr đề nghị hợp đồng gần 1 triệu USD/năm cho con trai Ronaldo",
            "digest_line": "Al Nassr chuẩn bị ký hợp đồng chuyên nghiệp ba năm, đãi ngộ gần 1 triệu USD mỗi năm cho con trai Ronaldo.",
        },
        {
            "id": 10,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_20_1.jpg",
            "news_source": "TUỔI TRẺ / INDIA TODAY",
            "title": "Malaysia và Lee Chong Wei dọa tẩy chay Thomas Cup 2028",
            "digest_line": "Malaysia và huyền thoại Lee Chong Wei dọa tẩy chay Thomas Cup 2028, phản đối luật cải tổ mới của BWF.",
        },
        {
            "id": 11,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_21_1.jpg",
            "news_source": "BBC SPORT / FORMULA 1",
            "title": "Max Verstappen xác nhận lần đầu dự giải đua sức bền Daytona 24 Hours",
            "digest_line": "Nhà vô địch F1 bốn lần Max Verstappen xác nhận lần đầu dự giải đua sức bền Daytona 24 Hours đầu 2027.",
        },
        {
            "id": 12,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_24_1.jpg",
            "news_source": "THE GUARDIAN / BOXINGSCENE",
            "title": "Ryan Garcia và Teófimo López chốt thỏa thuận đại chiến tháng 2/2027",
            "digest_line": "Hai ngôi sao quyền anh Mỹ Ryan Garcia và Teófimo López chốt thỏa thuận thượng đài tranh đai ngày 6 tháng 2 năm 2027.",
        },
        {
            "id": 13,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_25_1.jpg",
            "news_source": "BBC SPORT / CROATIA WEEK",
            "title": "Huyền thoại MMA Mirko Cro Cop tái xuất tuổi 52 sau gần 8 năm",
            "digest_line": "Huyền thoại MMA Mirko Cro Cop gây chấn động khi thông báo tái xuất ở tuổi 52, gần tám năm sau cơn đột quỵ.",
        },
        {
            "id": 14,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_22_1.jpg",
            "news_source": "THE GUARDIAN / SWIMSWAM",
            "title": "Giải Bơi ngắn Thế giới Bắc Kinh phá 12 kỷ lục thế giới sau 2 ngày",
            "digest_line": "Giải Bơi ngắn Thế giới tại Bắc Kinh bùng nổ với 12 kỷ lục thế giới bị phá chỉ sau hai ngày.",
        },
        {
            "id": 15,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_23_1.jpg",
            "news_source": "THE GUARDIAN / CHESSBASE",
            "title": "Vô địch Cờ vua Thế giới: Gukesh cầm hòa ván 7, Sindarov dẫn 4,5 – 2,5",
            "digest_line": "Tại chung kết Cờ vua Thế giới, đương kim vô địch Gukesh cầm hòa ván 7, tạm để Sindarov dẫn 4,5 – 2,5.",
        },
        # ════════════════════════════════════════════════════════════════════
        # CỤM 2 (THEO SAU): 10 TIN VIỆT NAM & KHU VỰC — Giọng Nữ Ngọc Huyền (secondary)
        # ════════════════════════════════════════════════════════════════════
        {
            "id": 16,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_01_1.jpg",
            "news_source": "VNEXPRESS / TUỔI TRẺ",
            "title": "Thể Công Viettel thua Persib Bandung 0-1, nối dài mạch 14 trận không thắng",
            "digest_line": "Thể Công Viettel thua Persib Bandung 0-1 trên sân Hàng Đẫy, nối dài mạch 14 trận không thắng tệ nhất lịch sử.",
        },
        {
            "id": 17,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_02_1.jpg",
            "news_source": "THANH NIÊN / TUỔI TRẺ",
            "title": "CLB Công an Hà Nội buộc thắng 2 trận cuối để dự vòng 1/8 châu Á",
            "digest_line": "Xếp hạng 11 bảng A, CLB Công an Hà Nội buộc phải thắng cả hai lượt cuối mới có hy vọng đi tiếp.",
        },
        {
            "id": 18,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_03_1.jpg",
            "news_source": "THANH NIÊN / DÂN TRÍ",
            "title": "Chủ tịch FIFA khen siêu phẩm Sỹ Bách, nghiên cứu đầu tư học viện trẻ",
            "digest_line": "Chủ tịch FIFA Infantino khen ngợi siêu phẩm của Sỹ Bách, đồng ý nghiên cứu đầu tư học viện trẻ phía Nam.",
        },
        {
            "id": 19,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_04_1.jpg",
            "news_source": "THANH NIÊN / BÁO TIN TỨC",
            "title": "FIFA và AFC đề xuất dời Asian Cup 2027 sang cuối năm",
            "digest_line": "FIFA và AFC bàn thảo đề xuất dời Asian Cup 2027 sang cuối năm, buộc tuyển Việt Nam tính lại kế hoạch.",
        },
        {
            "id": 20,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_05_1.jpg",
            "news_source": "TUỔI TRẺ",
            "title": "Đoàn TP.HCM chạm mốc 150 HCV, xây chắc ngôi đầu Đại hội",
            "digest_line": "Đến tối 2 tháng 12, đoàn TP.HCM đạt 150 huy chương vàng Đại hội Thể thao toàn quốc, hơn Hà Nội 30 vàng.",
        },
        {
            "id": 21,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_06_1.jpg",
            "news_source": "THANH NIÊN",
            "title": "Thủ môn U23 Hoa Xuân Tín đá tiền đạo, ghi bàn đưa CAND vào bán kết",
            "digest_line": "Thủ môn U23 Việt Nam Hoa Xuân Tín vào đá tiền đạo và ghi bàn, giúp Công an Nhân dân vào bán kết.",
        },
        {
            "id": 22,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_07_1.jpg",
            "news_source": "TUỔI TRẺ",
            "title": "Lý Hoàng Nam và Trịnh Linh Giang tái hợp đội Pickleball CAND",
            "digest_line": "Hai tay vợt Lý Hoàng Nam và Trịnh Linh Giang bất ngờ tái hợp trong màu áo Pickleball CAND tại Đại hội.",
        },
        {
            "id": 23,
            "region": "Khu vực",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_08_1.jpg",
            "news_source": "TUỔI TRẺ / THE STRAITS TIMES",
            "title": "Tỷ phú Shopee chi gần 39 triệu USD giúp bóng đá Singapore",
            "digest_line": "Tỷ phú Shopee Forrest Li rót gần 39 triệu USD cho bóng đá Singapore, đặt mục tiêu thu hẹp khoảng cách với Việt Nam.",
        },
        {
            "id": 24,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_09_1.jpg",
            "news_source": "THANH NIÊN",
            "title": "Frederic Caudron tái xuất World Cup Hurghada, chờ chạm trán Trần Quyết Chiến",
            "digest_line": "Thiên tài billiards Frederic Caudron tái xuất World Cup Hurghada với hạt giống số 1, chờ đối đầu Trần Quyết Chiến.",
        },
        {
            "id": 25,
            "region": "Khu vực",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_10_1.jpg",
            "news_source": "THANH NIÊN / DÂN TRÍ",
            "title": "Tâm điểm vòng 1/8 U17 World Cup: U17 Ý tái ngộ U17 Bỉ",
            "digest_line": "20 giờ tối nay, vòng 16 đội U17 World Cup khởi tranh bằng màn đại chiến giữa U17 Ý và U17 Bỉ.",
        },
    ],
}


def validate_specs(cfg: dict) -> None:
    from diemdoc.tts_text import prepare
    from qa_precheck import BAD_THOUSANDS_RE, BANNED_PUBLIC_RE

    items = cfg["items"]
    news_items = [it for it in items if not it.get("is_intro")]
    assert len(news_items) == 25, f"Expected 25 news items, got {len(news_items)}"

    # Kiểm tra quy chuẩn tên gọi mới: cấm hoàn toàn 'Thể Công - Viettel' / 'Thể công - Viettel'
    raw_dump = json.dumps(cfg, ensure_ascii=False)
    if re.search(r"Thể\s*[Cc]ông\s*-\s*Viettel", raw_dump):
        raise AssertionError("Phát hiện dấu gạch nối sai quy chuẩn trong 'Thể Công - Viettel'!")

    # Kiểm tra quy chuẩn thứ tự mới: Thế giới / Quốc tế đứng trước, Việt Nam / Khu vực đứng sau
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
    if cfg["thumb"].get("bottom_image"):
        b_img = IMAGES_DIR / cfg["thumb"]["bottom_image"]
        assert b_img.exists(), f"Missing bottom_image: {b_img}"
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
        # Kiểm tra nhịp ngắt câu TTS <= 26 từ mỗi mệnh đề liên tục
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
