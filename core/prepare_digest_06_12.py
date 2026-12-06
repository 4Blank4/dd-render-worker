# -*- coding: utf-8 -*-
"""
prepare_digest_06_12.py — Sinh cấu hình `outputs/06.12.2026/shorts/digest_specs.json`
cho Video Short Tin Nhanh 26 Tin (9:16, < 180s) ngày 06.12.2026:
  - Cụm tin Thế giới & Tin nóng lên ĐẦU (17 tin, giọng Nam `primary`), Việt Nam & Khu vực theo SAU (9 tin, giọng Nữ `secondary`).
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

from diemdoc.tts_text import prepare
from qa_precheck import BAD_THOUSANDS_RE, BANNED_PUBLIC_RE

DAY_STR = "06.12.2026"
DAY_DIR = ROOT / "outputs" / DAY_STR
IMAGES_DIR = DAY_DIR / "images"
SHORTS_DIR = DAY_DIR / "shorts"
SPEC_PATH = SHORTS_DIR / "digest_specs.json"


DIGEST_SPECS = {
    "day": DAY_STR,
    "title": "TIN NHANH THỂ THAO 06.12",
    "hide_date_chip": False,
    "out_video_name": "Short_Tin_Nhanh_26_Tin.mp4",
    "gap_ms": 200,
    "intro_gap_ms": 750,
    "seo_title": "Tin nhanh 06/12: CĐV Man Utd chặn xe, Chelsea thắng Liverpool 3-0, HAGL thua sốc",
    "description": [
        "Điểm đọc nhanh 26 tin tức thể thao nóng nhất ngày 06/12/2026: Hơn 100 cổ động viên Man Utd chặn xe buýt tại Carrington khiến trận gặp Coventry hoãn 95 phút trước khi thầy trò HLV Mauricio Pochettino thắng 3-1 và Bruno Fernandes chạm mốc lịch sử 76 bàn - 76 kiến tạo; Chelsea đè bẹp 10 người Liverpool 3-0 sau 21 năm chờ đợi; Man City bị Brentford cầm hòa 1-1 ở phút 88; Barcelona thắng Celta Vigo 4-1 nhờ cú đúp cán mốc 100 bàn của Raphinha.",
        "Tiếp nối bằng tâm điểm thể thao Việt Nam & khu vực: TP.Đồng Nai thắng sốc HAGL 2-0 ngay tại Pleiku đẩy Thể Công Viettel xuống đáy bảng V-League, tân binh Bắc Ninh thắng Hồng Lĩnh Hà Tĩnh 3-1, AFC cải tổ thể thức vòng loại U17 châu Á từ năm 2028, khép lại 10 trận chung kết MMA lịch sử tại Đại hội Thể thao toàn quốc 2026 cùng tấm vé chung kết PUBG Mobile thế giới của Team Flash.",
    ],
    "fb_hook": "🔥 26 TIN THỂ THAO NÓNG NHẤT 06/12: CĐV MAN UTD CHẶN XE POCHETTINO, CHELSEA HẠ LIVERPOOL 3-0 & ĐỒNG NAI ĐẨY THỂ CÔNG XUỐNG ĐÁY!",
    "tiktok_caption": "Điểm nhanh 26 tin nóng thể thao 06/12: Bão biểu tình ở Carrington hoãn trận Man Utd 95 phút, Chelsea thắng Liverpool 3-0, Man City sảy chân phút 88, Raphinha chạm mốc 100 bàn cho Barca, Đồng Nai thắng HAGL 2-0 và TP.HCM dẫn đầu Đại hội 2026 với 163 HCV!",
    "sources_line": "📰 Nguồn tin: BBC Sport, Sky Sports, The Guardian, ESPN, Thanh Niên, VnExpress, Tuổi Trẻ, Dân Trí.",
    "hashtags": [
        "#Shorts",
        "#TinNhanh",
        "#DiemDoc",
        "#DiemDocTheThao",
        "#ManUtd",
        "#Chelsea",
        "#ManCity",
        "#NgoaiHangAnh",
        "#Barcelona",
        "#VLeague",
        "#HoangAnhGiaLai",
        "#TheCongViettel",
        "#DaiHoiTheThaoToanQuoc2026",
    ],
    "thumb": {
        "style": "cyber_split",
        "image": "Tin_01_1.jpg",
        "cards": [
            {"file": "Tin_01_1.jpg", "tag": "CHẶN XE 95'", "pos": "50% 20%"},
            {"file": "Tin_04_1.jpg", "tag": "CHELSEA 3-0", "pos": "center 18%"},
            {"file": "Tin_18_1.jpg", "tag": "HAGL 0-2", "pos": "center 20%"},
        ],
        "kicker": "ĐIỂM NHANH 26 TIN THỂ THAO 06.12",
        "hero_html": '<span class="hl-cyan">26 TIN NHANH!</span><br><span class="hl-white">CĐV MAN UTD CHẶN XE</span><br><span class="hl-yellow">CHELSEA HẠ LIVERPOOL 3-0</span>',
        "line1": "CĐV MAN UTD CHẶN XE",
        "line2": "CHELSEA HẠ LIVERPOOL 3-0",
        "subtitle": "MAN CITY SẢY CHÂN PHÚT 88 • RAPHINHA 100 BÀN • HAGL THUA SỐC",
        "badge": "26 TIN NHANH",
        "tag_a": "THẾ GIỚI & VN",
        "tag_b": "06.12.2026",
        "hero_size": "70",
        "obj_pos": "50% 20%",
    },
    "items": [
        {
            "id": 0,
            "is_intro": True,
            "pill_label": "MỞ ĐẦU • 06.12",
            "region": "Tổng hợp",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_01_1.jpg",
            "extra_images": ["Tin_04_1.jpg", "Tin_18_1.jpg"],
            "post_pause_sec": 0.75,
            "news_source": "BBC SPORT / VNEXPRESS",
            "title": "Mở đầu & Điểm nhấn thể thao 06.12.2026",
            "digest_line": "Điểm Đọc tin nhanh 6 tháng 12, Ngoại hạng Anh dậy sóng vụ chặn xe Man Utd và biến động V-League.",
        },
        # ════════════════════════════════════════════════════════════════════
        # CỤM 1 (ƯU TIÊN LÊN ĐẦU): 17 TIN THẾ GIỚI — Giọng Nam (primary)
        # ════════════════════════════════════════════════════════════════════
        {
            "id": 1,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_01_4.jpg",
            "news_source": "BBC SPORT / THE GUARDIAN",
            "title": "CĐV Man Utd chặn xe buýt tại Carrington, trận gặp Coventry hoãn 95 phút",
            "digest_line": "Hơn 100 cổ động viên chặn xe buýt Man Utd tại Carrington, khiến trận gặp Coventry phải hoãn 95 phút.",
        },
        {
            "id": 2,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_02_1.jpg",
            "news_source": "SKY SPORTS / VNEXPRESS",
            "title": "Man Utd thắng Coventry 3-1, Pochettino giải cơn khát từ tháng 8",
            "digest_line": "Vượt tâm bão biểu tình, Man Utd thắng Coventry 3-1 giúp Pochettino có thắng lợi đầu tay, dứt chuỗi 11 trận.",
        },
        {
            "id": 3,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_03_1.jpg",
            "news_source": "GOAL.COM / DÂN TRÍ",
            "title": "Bruno Fernandes chạm mốc lịch sử 75 bàn và 75 kiến tạo tại Ngoại hạng Anh",
            "digest_line": "Ghi một bàn, hai kiến tạo, Bruno Fernandes đạt 76 bàn, 76 kiến tạo, gia nhập nhóm 75+75 Ngoại hạng Anh.",
        },
        {
            "id": 4,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_04_1.jpg",
            "news_source": "THE GUARDIAN / BBC SPORT",
            "title": "Barcola thẻ đỏ, Chelsea thắng đậm Liverpool 3-0 sau 21 năm",
            "digest_line": "Hơn người từ thẻ đỏ của Barcola, Chelsea hạ Liverpool 3-0 để Xabi Alonso lần đầu thắng đội cũ.",
        },
        {
            "id": 5,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_05_1.jpg",
            "news_source": "SKY SPORTS / VNEXPRESS",
            "title": "Sai lầm kép phút 88, Man City bị Brentford cầm hòa 1-1",
            "digest_line": "Sai lầm kép của Guéhi và Dias phút 88, khiến Man City để Brentford gỡ hòa 1-1 đầy tiếc nuối.",
        },
        {
            "id": 6,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_06_1.jpg",
            "news_source": "SKY SPORTS / THE GUARDIAN",
            "title": "Aston Villa ngược dòng từ thế thua 0-3 cầm hòa Crystal Palace 3-3",
            "digest_line": "Bị dẫn 0-3 tới phút 78, Aston Villa bất ngờ ghi liền ba bàn cuối trận để cầm hòa Crystal Palace 3-3.",
        },
        {
            "id": 7,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_07_1.jpg",
            "news_source": "ESPN / VNEXPRESS",
            "title": "Raphinha cán mốc 100 bàn cho Barcelona trong trận thắng Celta Vigo 4-1",
            "digest_line": "Raphinha lập cú đúp giúp Barca thắng Celta Vigo 4-1, cán mốc 100 bàn và bỏ xa Real chín điểm.",
        },
        {
            "id": 8,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_08_1.jpg",
            "news_source": "THE GUARDIAN",
            "title": "Inter Milan thoát thua không tưởng 4-4 sau khi bị Frosinone dẫn 4-1",
            "digest_line": "Bị Frosinone dẫn 4-1 sau hiệp một, Inter Milan vùng lên phút bù giờ nhờ cú đúp Esposito để hòa 4-4.",
        },
        {
            "id": 9,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_09_1.jpg",
            "news_source": "FOOTBALL ITALIA / GUARDIAN",
            "title": "Napoli thua sốc Lecce 0-1 ngay trên sân nhà",
            "digest_line": "McTominay hỏng phạt đền còn Rrahmani phản lưới, khiến Napoli thua sốc Lecce 0-1 ngay trên sân nhà.",
        },
        {
            "id": 10,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_10_1.jpg",
            "news_source": "THE GUARDIAN / BEIN SPORTS",
            "title": "Patrik Schick lập hat-trick 12 phút cuối đưa Leverkusen lên nhì bảng",
            "digest_line": "Cú hat-trick trong 12 phút cuối của Patrik Schick giúp Bayer Leverkusen thắng ngược Gladbach 3-1.",
        },
        {
            "id": 11,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_11_1.jpg",
            "news_source": "FORMULA 1 / THE GUARDIAN",
            "title": "F1 GP Abu Dhabi: Isack Hadjar giành pole đầu tiên trong sự nghiệp",
            "digest_line": "Tay đua 22 tuổi Isack Hadjar thống trị phân hạng tại Yas Marina, giành pole đầu tiên vượt qua Antonelli.",
        },
        {
            "id": 12,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_12_1.jpg",
            "news_source": "BBC SPORT / SKY SPORTS",
            "title": "Snooker UK Championship: Wu Yize lên số 1 thế giới, gặp Judd Trump",
            "digest_line": "Thắng Zhang Anda 6-4 ở bán kết UK Championship, Wu Yize lần đầu lên số một thế giới và hẹn Judd Trump.",
        },
        {
            "id": 13,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_13_1.jpg",
            "news_source": "WORLD AQUATICS / GUARDIAN",
            "title": "Léon Marchand phá kỷ lục thế giới thứ 4 tại Giải Bơi ngắn Bắc Kinh",
            "digest_line": "Đạt 3 phút 52 giây 23 ở 400 mét hỗn hợp, Léon Marchand phá kỷ lục thế giới thứ tư tại Bắc Kinh.",
        },
        {
            "id": 14,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_14_1.jpg",
            "news_source": "UFC / BBC SPORT",
            "title": "UFC Riyadh: Roman Kopylov nhận kèo gấp vẫn thắng Israel Adesanya",
            "digest_line": "Nhận kèo thay gấp, Roman Kopylov vẫn thắng điểm Israel Adesanya, đẩy cựu vương thua năm trận liền.",
        },
        {
            "id": 15,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_15_1.jpg",
            "news_source": "THE GUARDIAN / DÂN TRÍ",
            "title": "Võ sĩ quyền anh Ba Lan Janusz Magdon qua đời ở tuổi 38",
            "digest_line": "Làng võ thương tiếc võ sĩ Ba Lan Janusz Magdon qua đời ở tuổi 38 sau sự cố tại GROMDA 27.",
        },
        {
            "id": 16,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_16_1.jpg",
            "news_source": "THE GUARDIAN / SKY SPORTS",
            "title": "Tuyển nữ Anh và Cộng hòa Ireland giành vé dự World Cup nữ 2027",
            "digest_line": "Tuyển nữ Anh thắng Ukraine 3-0 còn Cộng hòa Ireland thắng Ba Lan 2-0, cùng giành vé tới World Cup nữ 2027.",
        },
        {
            "id": 17,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_17_1.jpg",
            "news_source": "SKY SPORTS / VNEXPRESS",
            "title": "Tiger Woods đánh 73 gậy vòng 3 Hero World Challenge",
            "digest_line": "Ghi ba birdie ở 10 hố cuối, Tiger Woods đánh 73 gậy vòng ba trong khi Scheffler đồng dẫn đầu.",
        },
        # ════════════════════════════════════════════════════════════════════
        # CỤM 2 (THEO SAU): 9 TIN VIỆT NAM & KHU VỰC — Giọng Nữ (secondary)
        # ════════════════════════════════════════════════════════════════════
        {
            "id": 18,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_18_1.jpg",
            "news_source": "THANH NIÊN / VNEXPRESS",
            "title": "Đồng Nai thắng HAGL 2-0 tại Pleiku, đẩy Thể Công Viettel xuống đáy bảng",
            "digest_line": "Tại V-League, TP.Đồng Nai thắng sốc HAGL 2-0 tại Pleiku, đẩy Thể Công Viettel xuống đáy bảng.",
        },
        {
            "id": 19,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_19_1.jpg",
            "news_source": "TUỔI TRẺ / DÂN TRÍ",
            "title": "Tân binh Bắc Ninh thắng Hồng Lĩnh Hà Tĩnh 3-1 trên sân Việt Yên",
            "digest_line": "Mất người sớm nhưng tân binh Bắc Ninh vẫn đánh bại Hồng Lĩnh Hà Tĩnh 3-1 để lên hạng chín.",
        },
        {
            "id": 20,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_20_1.jpg",
            "news_source": "TUỔI TRẺ / THANH NIÊN",
            "title": "Hạng nhất vòng 11: Hưng Yên giữ ngôi đầu, CAND hòa Thái Nguyên",
            "digest_line": "Ở giải hạng nhất, Hưng Yên thắng Lâm Đồng 2-1 giữ đỉnh bảng còn Công an Nhân dân bị cầm hòa.",
        },
        {
            "id": 21,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_21_1.jpg",
            "news_source": "TUỔI TRẺ",
            "title": "AFC cải tổ vòng loại U17 châu Á từ 2028, mở rộng cơ hội cho Việt Nam",
            "digest_line": "AFC chia vòng loại U17 châu Á từ 2028 về khu vực, trao bốn vé giúp U17 Việt Nam thêm thuận lợi.",
        },
        {
            "id": 22,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_22_1.jpg",
            "news_source": "THANH NIÊN / DÂN TRÍ",
            "title": "Khép lại 10 trận chung kết MMA lịch sử tại Đại hội Thể thao toàn quốc 2026",
            "digest_line": "Mười trận chung kết MMA tại Đại hội 2026 khép lại với ba vàng của Hà Nội và ngày Nghiêm Văn Ý giải nghệ.",
        },
        {
            "id": 23,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_23_1.jpg",
            "news_source": "TUỔI TRẺ / DÂN TRÍ",
            "title": "Bảng tổng sắp huy chương Đại hội 05/12: TP.HCM 163 HCV, Hải Phòng vào top 4",
            "digest_line": "TP.HCM chạm mốc 163 huy chương vàng dẫn đầu Đại hội, còn Hải Phòng đạt 48 vàng vào top bốn.",
        },
        {
            "id": 24,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_24_1.jpg",
            "news_source": "TUỔI TRẺ / THANH NIÊN",
            "title": "Xác định tứ kết bóng chuyền Đại hội 2026: Tây Ninh của Thanh Thúy gặp Ninh Bình",
            "digest_line": "Tứ kết bóng chuyền Đại hội khởi tranh hôm nay, tâm điểm là Tây Ninh của Thanh Thúy gặp Ninh Bình.",
        },
        {
            "id": 25,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_25_1.jpg",
            "news_source": "TUỔI TRẺ",
            "title": "Team Flash giành vé vào chung kết tổng PUBG Mobile thế giới 3 triệu USD",
            "digest_line": "Team Flash đứng đầu bảng Green với 119 điểm, giành vé thẳng dự chung kết PUBG Mobile thế giới.",
        },
        {
            "id": 26,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_26_1.jpg",
            "news_source": "TUỔI TRẺ",
            "title": "Taekwondo Việt Nam chia tay chuyên gia Hàn Quốc Kim Kil Tae sau 10 năm",
            "digest_line": "Sau Asiad 2026 trắng tay, Taekwondo Việt Nam chia tay HLV Kim Kil Tae, giao đội cho chuyên gia Iran.",
        },
    ],
}


def validate_specs(cfg: dict) -> None:
    items = cfg["items"]
    intro_items = [x for x in items if x.get("is_intro")]
    news_items = [x for x in items if not x.get("is_intro")]
    assert len(intro_items) == 1, "Phải có đúng 1 item Intro (is_intro=True)"
    assert len(news_items) == 26, f"Expected 26 news items, got {len(news_items)}"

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
