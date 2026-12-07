# -*- coding: utf-8 -*-
"""
prepare_digest_weekly_07_12.py — Sinh cấu hình `outputs/Weekly-07.12.2026/shorts/digest_specs.json`
cho Video Short Tin Nhanh Tuần 25 Tin (9:16, < 180s) Weekly-07.12.2026:
  - Mở đầu Open-Loop 3–5 giây (is_intro=True, post_pause_sec=0.75) hiển thị tường thẻ lướt dọc 9:16.
  - Cụm tin Thế giới & Tin nóng lên ĐẦU (01–15, giọng Nam `primary`), Việt Nam & Khu vực theo SAU (16–25, giọng Nữ `secondary`).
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

DAY_STR = "Weekly-07.12.2026"
DAY_DIR = ROOT / "outputs" / DAY_STR
IMAGES_DIR = DAY_DIR / "images"
SHORTS_DIR = DAY_DIR / "shorts"
SPEC_PATH = SHORTS_DIR / "digest_specs.json"


DIGEST_SPECS = {
    "day": DAY_STR,
    "title": "THỂ THAO TUẦN QUA 07.12",
    "date_chip": "TUẦN 30.11 – 06.12",
    "hide_date_chip": False,
    "out_video_name": "Short_Tin_Nhanh_Tuan_07_12.mp4",
    "gap_ms": 200,
    "intro_gap_ms": 750,
    "seo_title": "Thể thao tuần qua | Hồ sơ 958 trang Man City, F1 hạ màn & TP.HCM 172 HCV",
    "description": [
        "Điểm nhanh 25 tiêu điểm thể thao thế giới và Việt Nam nóng nhất tuần qua (30/11–06/12/2026): Ngoại hạng Anh công bố toàn văn phán quyết 958 trang vụ 115 cáo buộc của Man City với 114 vi phạm và nguy cơ trừ tới 60 điểm; Man Utd hỗn loạn vì CĐV chặn xe buýt 95 phút trước trận gặp Coventry; Arsenal hòa 4 trận liên tiếp vẫn giữ ngôi đầu; Chelsea thắng Liverpool 3-0; Real Betis hạ Atlético Madrid 6-5 trong trận cầu 11 bàn; Max Verstappen thắng chặng hạ màn F1 Abu Dhabi còn Mercedes vô địch đội đua.",
        "Tâm điểm thể thao Việt Nam & khu vực: Vòng 10 V-League với thắng lợi của Công an Hà Nội và Hà Nội FC trong khi Thể Công Viettel xuống đáy bảng; đoàn TP.HCM dẫn đầu Đại hội Thể thao toàn quốc 2026 với 172 HCV; U21 Quân Đội cùng nữ TP.HCM đoạt HCV bóng đá; Phúc Huỳnh giành vàng Pickleball lịch sử và lực sĩ Phạm Văn Mách lần thứ 8 vô địch thế giới ở tuổi 50.",
    ],
    "fb_hook": "🔥 25 TIÊU ĐIỂM THỂ THAO TUẦN QUA: HỒ SƠ 958 TRANG MAN CITY, F1 HẠ MÀN NGẠT THỞ & ĐOÀN TP.HCM CHẠM MỐC 172 HCV!",
    "tiktok_caption": "Điểm nhanh 25 tin thể thao nóng nhất tuần qua: Ngoại hạng Anh công bố phán quyết 958 trang vụ Man City, Real Betis thắng Atlético Madrid 6-5 ở phút bù giờ thứ chín, Max Verstappen thắng chặng cuối F1 2026, đoàn TP.HCM bứt phá 172 HCV Đại hội và Phạm Văn Mách vô địch thế giới lần 8 ở tuổi 50!",
    "sources_line": "📰 Nguồn tin: BBC Sport, Sky Sports, The Guardian, ESPN, Formula 1, World Aquatics, FIDE, Thanh Niên, Tuổi Trẻ, VnExpress, Dân Trí.",
    "hashtags": [
        "#Shorts",
        "#DiemDoc",
        "#DiemDocTheThao",
        "#TheThaoTuanQua",
        "#TinNhanh",
        "#ManCity",
        "#ManUtd",
        "#NgoaiHangAnh",
        "#F12026",
        "#VLeague",
        "#DaiHoiTheThaoToanQuoc2026",
        "#PhamVanMach",
    ],
    "thumb": {
        "style": "cyber_split",
        "image": "Tin_01_1.jpg",
        "cards": [
            {"file": "Tin_01_1.jpg", "tag": "958 TRANG", "pos": "50% 22%"},
            {"file": "Tin_11_1.jpg", "tag": "F1 HẠ MÀN", "pos": "50% 35%"},
            {"file": "Tin_19_2.jpg", "tag": "172 HCV", "pos": "50% 22%"},
        ],
        "kicker": "THỂ THAO TUẦN QUA • 25 TIN NÓNG",
        "hero_html": '<span class="hl-cyan">25 TIN TUẦN QUA!</span><br><span class="hl-white">HỒ SƠ 958 TRANG MAN CITY</span><br><span class="hl-yellow">F1 HẠ MÀN &amp; 172 HCV</span>',
        "line1": "HỒ SƠ 958 TRANG MAN CITY",
        "line2": "F1 HẠ MÀN & TP.HCM 172 HCV",
        "subtitle": "ARSENAL HÒA 4 TRẬN • BETIS 6-5 ATLETICO • PHẠM VĂN MÁCH VÔ ĐỊCH",
        "badge": "25 TIN TUẦN",
        "tag_a": "THẾ GIỚI & VN",
        "tag_b": "30.11–06.12",
        "hero_size": "68",
        "obj_pos": "50% 22%",
    },
    "items": [
        {
            "id": 0,
            "is_intro": True,
            "pill_label": "MỞ ĐẦU • TIN TUẦN",
            "hud_kicker": "ĐIỂM ĐỌC THỂ THAO",
            "hud_title": "25 TIÊU ĐIỂM TUẦN QUA",
            "region": "Tổng hợp",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_01_1.jpg",
            "extra_images": ["Tin_11_1.jpg", "Tin_19_2.jpg"],
            "post_pause_sec": 0.75,
            "news_source": "TỔNG HỢP QUỐC TẾ & VIỆT NAM",
            "credit": "Reuters / Sky Sports / Tuổi Trẻ",
            "title": "Điểm nhanh 25 tiêu điểm thể thao thế giới & Việt Nam tuần qua",
            "digest_line": "Điểm nhanh 25 tiêu điểm thể thao thế giới và Việt Nam tuần qua ngay sau đây.",
        },
        {
            "id": 1,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_01_1.jpg",
            "news_source": "BBC SPORT / THE GUARDIAN",
            "credit": "Reuters / PA",
            "title": "Hồ sơ 958 trang vụ Man City: Kết luận 114 vi phạm & nguy cơ trừ 60 điểm",
            "digest_line": "Ngoại hạng Anh công bố hồ sơ 958 trang, kết luận Man City vi phạm 114 cáo buộc, nguy cơ trừ 60 điểm.",
        },
        {
            "id": 2,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_02_1.jpg",
            "news_source": "BBC SPORT / SKY SPORTS",
            "credit": "AP / Getty Images",
            "title": "Man Utd: Kỷ lục tệ 105 năm, CĐV chặn xe 95 phút & thắng Coventry 3-1",
            "digest_line": "Man Utd trải qua tuần bão tố: kỷ lục tệ 105 năm, cổ động viên chặn xe 95 phút trước trận Coventry.",
        },
        {
            "id": 3,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_03_1.jpg",
            "news_source": "SKY SPORTS / BBC SPORT",
            "credit": "Sky Sports",
            "title": "Arsenal hòa 4 trận liên tiếp vẫn dẫn đầu, Man City hòa Brentford 1-1",
            "digest_line": "Arsenal hòa trận thứ tư liên tiếp 1-1 trước Tottenham nhưng vẫn dẫn đầu, Man City bị Brentford gỡ phút 88.",
        },
        {
            "id": 4,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_04_1.jpg",
            "news_source": "THE GUARDIAN / BBC SPORT",
            "credit": "Reuters / The Guardian",
            "title": "Chelsea đè bẹp Liverpool 3-0 giải cứu Xabi Alonso, Sunderland hạ Newcastle",
            "digest_line": "Chelsea đè bẹp Liverpool 3-0 giải cứu Xabi Alonso, trong khi Sunderland thắng 1-0 trên sân kình địch Newcastle.",
        },
        {
            "id": 5,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_05_1.jpg",
            "news_source": "ESPN / DÂN TRÍ",
            "credit": "AP / AFP",
            "title": "Real Madrid hòa Athletic Club 1-1, bị Barcelona bỏ xa 8 điểm",
            "digest_line": "Real Madrid hòa Athletic Club 1-1 sau thẻ đỏ của Tchouaméni, bị Barcelona nới rộng cách biệt tám điểm.",
        },
        {
            "id": 6,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_06_1.jpg",
            "news_source": "THE GUARDIAN / ESPN",
            "credit": "AFP / UEFA",
            "title": "Trận cầu 11 bàn điên rồ: Real Betis hạ Atlético Madrid 6-5 phút 90+9",
            "digest_line": "La Liga bùng nổ trận cầu 11 bàn khi Real Betis hạ Atlético Madrid 6-5 ở phút bù giờ chín.",
        },
        {
            "id": 7,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_07_1.jpg",
            "news_source": "THE GUARDIAN / BEIN SPORTS",
            "credit": "Reuters / EPA",
            "title": "Inter Milan hòa Frosinone 4-4, Dortmund vượt Bayern dẫn đầu Bundesliga",
            "digest_line": "Inter Milan hòa ngoạn mục Frosinone 4-4 dù thua 1-4, Dortmund thắng derby 1-0 vượt Bayern Munich dẫn đầu Bundesliga.",
        },
        {
            "id": 8,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_08_1.jpg",
            "news_source": "FIFA / THANH NIÊN",
            "credit": "FIFA",
            "title": "Chốt 4 cặp tứ kết U17 World Cup 2026: Nhật Bản gặp Pháp, Ý đại chiến Brazil",
            "digest_line": "U17 World Cup xác định bốn cặp tứ kết: Nhật Bản gặp Pháp, Ý đụng Brazil, Tây Ban Nha gặp Argentina.",
        },
        {
            "id": 9,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_09_1.jpg",
            "news_source": "UEFA / THE GUARDIAN",
            "credit": "The Guardian / Reuters",
            "title": "Bốc thăm vòng loại Euro 2028; tuyển nữ Anh và CH Ireland dự World Cup 2027",
            "digest_line": "Bốc thăm Euro 2028 hoàn tất tại Belfast, tuyển nữ Anh và Cộng hòa Ireland đoạt vé World Cup 2027.",
        },
        {
            "id": 10,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_10_1.jpg",
            "news_source": "VNEXPRESS / REUTERS",
            "credit": "Reuters / Al Nassr",
            "title": "Cristiano Ronaldo chạm mốc 988 bàn thắng trong tuần tập luyện cùng con trai",
            "digest_line": "Cristiano Ronaldo cán mốc 988 bàn sự nghiệp ngay trong tuần đầu tiên tập luyện và cùng con trai ghi bàn.",
        },
        {
            "id": 11,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_11_1.jpg",
            "news_source": "FORMULA 1 / SKY SPORTS",
            "credit": "Sky Sports / The Guardian",
            "title": "F1 GP Abu Dhabi: Verstappen thắng vòng áp chót, Mercedes vô địch mùa 2026",
            "digest_line": "Max Verstappen vượt Piastri vòng áp chót vô địch Abu Dhabi, khép lại mùa F1 với ngôi vương cho Mercedes.",
        },
        {
            "id": 12,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_12_1.jpg",
            "news_source": "WORLD AQUATICS / THE GUARDIAN",
            "credit": "The Guardian / Getty Images",
            "title": "Giải Bơi ngắn Thế giới Bắc Kinh phá vỡ 32 kỷ lục thế giới",
            "digest_line": "Giải Bơi ngắn Thế giới Bắc Kinh phá 32 kỷ lục, vinh danh vận động viên xuất sắc Kate Douglass và Marchand.",
        },
        {
            "id": 13,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_13_1.jpg",
            "news_source": "BBC SPORT / SKY SPORTS",
            "credit": "Sky Sports / PA",
            "title": "UK Championship 2026: Judd Trump hạ Wu Yize 10-6 vô địch lần thứ ba",
            "digest_line": "Judd Trump hạ Wu Yize 10-6 vô địch UK Championship lần ba, nhưng cơ thủ Trung Quốc lên số một thế giới.",
        },
        {
            "id": 14,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_14_1.jpg",
            "news_source": "FIDE / THE GUARDIAN",
            "credit": "The Guardian / FIDE",
            "title": "Vua cờ 2026: Sindarov dẫn Gukesh 6-4 giữa bão kiện Chủ tịch FIDE gần 4 tỷ USD",
            "digest_line": "Sindarov dẫn Gukesh 6-4 sau 10 ván Vua cờ, giữa lúc Chủ tịch FIDE vướng kiện gần bốn tỷ USD.",
        },
        {
            "id": 15,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_15_1.jpg",
            "news_source": "THE GUARDIAN / SKY SPORTS",
            "credit": "The Guardian / Sky Sports",
            "title": "Adesanya thua trận thứ 5 ở UFC, Benavidez thống nhất 3 đai & Scheffler vô địch",
            "digest_line": "Adesanya thua năm trận liên tiếp tại UFC Riyadh, Benavidez thống nhất ba đai, Scheffler vô địch giải Tiger Woods.",
        },
        {
            "id": 16,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_16_1.jpg",
            "news_source": "THANH NIÊN / VNEXPRESS",
            "credit": "Ninh Bình FC / Minh Tú",
            "title": "Vòng 10 V-League: CAHN thắng Ninh Bình, Hà Nội FC hạ Hải Phòng",
            "digest_line": "Công an Hà Nội thắng Ninh Bình 1-0, Quang Hải chấn thương, Hà Nội hạ Hải Phòng, Thể Công Viettel chót bảng.",
        },
        {
            "id": 17,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_17_1.jpg",
            "news_source": "THANH NIÊN / TUỔI TRẺ",
            "credit": "AFC / VnExpress",
            "title": "Bóng đá Việt Nam nguy cơ mất suất Cúp C1 châu Á sau tuần trắng tay",
            "digest_line": "Bóng đá Việt Nam nguy cơ mất suất Cúp C1 châu Á khi Công an Hà Nội thua 0-5, Thể Công Viettel bị loại.",
        },
        {
            "id": 18,
            "region": "Khu vực",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_18_1.jpg",
            "news_source": "THANH NIÊN / DÂN TRÍ",
            "credit": "VFF / Tiến Tuấn",
            "title": "AFC mở rộng suất U17 châu Á & tiết lộ mời Việt Nam đồng đăng cai World Cup",
            "digest_line": "AFC mở rộng suất U17 châu Á cho Đông Nam Á, lộ kế hoạch mời Việt Nam đồng đăng cai World Cup.",
        },
        {
            "id": 19,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_19_2.jpg",
            "news_source": "TUỔI TRẺ / THANH NIÊN",
            "credit": "Quý Lượng / Tuổi Trẻ",
            "title": "Đại hội TDTT toàn quốc 2026: Đoàn TP.HCM chạm mốc 172 HCV, Hà Nội 142 HCV",
            "digest_line": "Hết 6 tháng 12, đoàn TP.HCM dẫn đầu Đại hội với 172 HCV, bỏ xa Hà Nội đạt 142 HCV.",
        },
        {
            "id": 20,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_20_1.jpg",
            "news_source": "THANH NIÊN / DÂN TRÍ",
            "credit": "Thể Công Viettel FC / Thanh Niên",
            "title": "U21 Quân Đội đoạt HCV bóng đá nam; Huỳnh Như giúp nữ TP.HCM ăn ba",
            "digest_line": "Thủ môn Đức Duy cản bốn luân lưu đưa U21 Quân Đội vô địch Đại hội, nữ TP.HCM lập cú ăn ba.",
        },
        {
            "id": 21,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_21_1.jpg",
            "news_source": "THANH NIÊN / TUỔI TRẺ",
            "credit": "Liên đoàn Pickleball VN / Đức Đồng",
            "title": "Phúc Huỳnh giành HCV Pickleball lịch sử; Quách Thị Lan giải nghệ sau 16 năm",
            "digest_line": "Phúc Huỳnh thắng ngược Lý Hoàng Nam đoạt HCV Pickleball lịch sử, trong tuần điền kinh Quách Thị Lan giải nghệ.",
        },
        {
            "id": 22,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_22_1.jpg",
            "news_source": "TUỔI TRẺ / THANH NIÊN",
            "credit": "Đức Khuê / HVF",
            "title": "Chị em Thảo My - Thảo Vy lập cú đúp vàng bóng rổ; bóng chuyền nữ TP.HCM vào bán kết",
            "digest_line": "Chị em Thảo My, Thảo Vy lập cú đúp vàng bóng rổ, bóng chuyền nữ TP.HCM lần đầu vào bán kết.",
        },
        {
            "id": 23,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_23_1.jpg",
            "news_source": "THANH NIÊN / DÂN TRÍ",
            "credit": "Thanh Niên / Quang Vũ",
            "title": "Khép lại 10 trận chung kết MMA lịch sử tại Đại hội; Phạm Quang Huy 5 HCV bắn súng",
            "digest_line": "Đại hội khép lại 10 trận chung kết MMA với Hà Nội nhất đoàn, xạ thủ Phạm Quang Huy giành năm HCV.",
        },
        {
            "id": 24,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_24_1.jpg",
            "news_source": "TUỔI TRẺ / VNEXPRESS",
            "credit": "WBPF Vietnam / BTC",
            "title": "Tuổi 50 kỳ tích: Phạm Văn Mách vô địch thế giới lần 8; Nguyên Thanh top 5 Marathon",
            "digest_line": "Ở tuổi 50, lực sĩ Phạm Văn Mách vô địch thế giới lần tám, Nguyên Thanh top năm Marathon TP.HCM.",
        },
        {
            "id": 25,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_25_1.jpg",
            "news_source": "TUỔI TRẺ / THANH NIÊN",
            "credit": "Tuổi Trẻ / FIDE",
            "title": "Team Flash vào chung kết PUBG Mobile thế giới, Quang Liêm Top 15 & Taekwondo thay tướng",
            "digest_line": "Team Flash vào chung kết PUBG Mobile thế giới ba triệu USD, Lê Quang Liêm Top 15, Taekwondo thay tướng.",
        },
    ],
}


def validate_specs(cfg: dict) -> None:
    items = cfg["items"]
    intro_items = [x for x in items if x.get("is_intro")]
    news_items = [x for x in items if not x.get("is_intro")]
    assert len(intro_items) == 1, "Phải có đúng 1 item Intro (is_intro=True)"
    assert len(news_items) == 25, f"Expected 25 news items, got {len(news_items)}"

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
