# -*- coding: utf-8 -*-
"""
prepare_digest_02_12.py — Sinh cấu hình `outputs/02.12.2026/shorts/digest_specs.json`
cho Video Short Tin Nhanh 23 Tin (9:16, < 180s) ngày 02.12.2026, tích hợp câu dẫn
ngắn gọn (~4s) vào nội dung + khoảng nghỉ 0.75s (`intro_gap_ms: 750`) trước Tin 01.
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

DAY_STR = "02.12.2026"
DAY_DIR = ROOT / "outputs" / DAY_STR
IMAGES_DIR = DAY_DIR / "images"
SHORTS_DIR = DAY_DIR / "shorts"
SPEC_PATH = SHORTS_DIR / "digest_specs.json"


DIGEST_SPECS = {
    "day": DAY_STR,
    "title": "TIN NHANH THỂ THAO 02.12",
    "hide_date_chip": False,
    "out_video_name": "Short_Tin_Nhanh_23_Tin.mp4",
    "gap_ms": 200,
    "intro_gap_ms": 750,
    "seo_title": "Tin nhanh 02/12: CAHN thua 0-5 Kashiwa, nữ TP.HCM ăn ba & MU sa thải Wilcox",
    "description": [
        "Điểm đọc nhanh 23 tin tức thể thao nóng nhất ngày 02/12/2026 từ AFC Champions League Elite, Đại hội Thể thao toàn quốc 2026, Ngoại hạng Anh, U17 World Cup 2026, vòng play-off World Cup nữ 2027 tới bóng chày MLB và bơi lội thế giới.",
        "Nổi bật thất bại 0-5 của Công an Hà Nội trên sân Kashiwa Reysol sau thẻ đỏ phút 21, câu lạc bộ nữ TP.HCM thắng luân lưu 4-2 lập cú ăn ba lịch sử, Manchester United sa thải giám đốc bóng đá Jason Wilcox giữa cảnh báo xuống hạng, Neymar hé lộ góc khuất với Mbappé tại PSG và kình ngư Lani Pallister phá kỷ lục thế giới.",
    ],
    "fb_hook": "🔥 23 TIN THỂ THAO NÓNG NHẤT 02/12 TRONG HƠN 2 PHÚT!",
    "tiktok_caption": "Điểm nhanh 23 tin nóng thể thao 02/12: CAHN thua đậm Kashiwa 0-5, nữ TP.HCM lập cú ăn ba lịch sử, Man Utd sa thải Jason Wilcox giữa bão rớt hạng, Neymar tiết lộ lý do rời PSG và giải bóng chày MLB đình công toàn giải!",
    "sources_line": "📰 Nguồn tin: Thanh Niên, VnExpress, Tuổi Trẻ, Dân Trí, BBC Sport, ESPN, Sky Sports, The Guardian.",
    "hashtags": [
        "#Shorts",
        "#TinNhanh",
        "#DiemDoc",
        "#DiemDocTheThao",
        "#CongAnHaNoi",
        "#AFCChampionsLeague",
        "#DaiHoiTheThaoToanQuoc2026",
        "#ManUtd",
        "#Neymar",
        "#U17WorldCup2026",
        "#MLB",
    ],
    "thumb": {
        "style": "magazine_bento",
        "image": "Tin_01_1.jpg",
        "kicker": "ĐIỂM NHANH 23 TIN THỂ THAO 02.12",
        "hero_html": '<span class="hl-cyan">23 TIN NHANH!</span><br><span class="hl-white">CAHN THUA ĐẬM 0-5</span><br><span class="hl-yellow">NỮ TP.HCM • MAN UTD</span>',
        "line1": "CAHN THUA ĐẬM 0-5",
        "line2": "NỮ TP.HCM • MAN UTD",
        "subtitle": "NỮ TP.HCM ĂN BA • WILCOX RỜI MU • NEYMAR HÉ LỘ PSG",
        "badge": "23 TIN NHANH",
        "tag_a": "VN & QUỐC TẾ",
        "tag_b": "02.12.2026",
        "hero_size": "70",
        "obj_pos": "center 20%",
        "cards": [
            {"file": "Tin_01_1.jpg", "tag": "CAHN THUA KASHIWA 0-5", "pos": "center 20%"},
            {"file": "Tin_03_1.jpg", "tag": "NỮ TP.HCM CÚ ĂN BA", "pos": "center 20%"},
            {"file": "Tin_12_1.jpg", "tag": "MAN UTD SA THẢI WILCOX", "pos": "center 20%"},
        ],
    },
    "items": [
        # Intro — Câu dẫn ngắn gọn (~4s) + nghỉ 0.75s trước Tin 01
        {
            "id": 0,
            "is_intro": True,
            "pill_label": "MỞ ĐẦU • 02.12",
            "region": "Tổng hợp",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_01_1.jpg",
            "extra_images": ["Tin_03_1.jpg", "Tin_12_1.jpg"],
            "post_pause_sec": 0.75,
            "title": "Mở đầu & Điểm nhấn thể thao 02.12.2026",
            "digest_line": "Điểm Đọc tổng hợp 23 tin thể thao nóng nhất ngày 2 tháng 12, bắt đầu ngay sau đây.",
        },
        # 11 Tin Việt Nam & Châu Á — Giọng Nữ Ngọc Huyền (secondary)
        {
            "id": 1,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_01_1.jpg",
            "title": "CAHN thảm bại 0-5 trên sân Kashiwa Reysol",
            "digest_line": "Công an Hà Nội thua Kashiwa Reysol 0-5 tại Cúp C1 châu Á sau thẻ đỏ trực tiếp phút 21 của Hoàng Văn Toản.",
        },
        {
            "id": 2,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_02_1.jpg",
            "title": "HLV Mano Polking tin CAHN còn quyền tự quyết Top 8",
            "digest_line": "Huấn luyện viên Mano Polking khẳng định Công an Hà Nội vẫn tự quyết vé vào vòng 1/8 khi Bắc Kinh Quốc An vừa thua 0-1.",
        },
        {
            "id": 3,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_03_1.jpg",
            "title": "Nữ TP.HCM thắng luân lưu 4-2, lập cú ăn ba lịch sử",
            "digest_line": "Kim Thanh cản hai quả luân lưu, Huỳnh Như sút quyết định giúp nữ TP.HCM thắng Thái Nguyên 4-2, hoàn tất cú ăn ba.",
        },
        {
            "id": 4,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_04_1.jpg",
            "title": "U21 TP.HCM bị loại sớm, xác định 4 đội bán kết nam",
            "digest_line": "U21 TP.HCM bị loại dù thắng 5-0; Quân Đội, Hà Nội, Công an Nhân dân và Nghệ An vào bán kết Đại hội.",
        },
        {
            "id": 5,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_05_1.jpg",
            "title": "Điền kinh phá hàng loạt kỷ lục, TP.HCM đạt 144 HCV",
            "digest_line": "Nguyễn Thị Oanh hoàn tất hat-trick vàng, Ngần Ngọc Nghĩa và Cẩm Tú phá kỷ lục 200m, giúp TP.HCM chạm mốc 144 vàng.",
        },
        {
            "id": 6,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_06_1.jpg",
            "title": "Xạ thủ Phạm Quang Huy giành 5 HCV bắn súng Đại hội",
            "digest_line": "Cựu vương Asiad Phạm Quang Huy tỏa sáng rực rỡ khi giành năm huy chương vàng trong tổng số tám huy chương bắn súng.",
        },
        {
            "id": 7,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_07_1.jpg",
            "title": "Quần vợt TP.HCM thắng 5/7 HCV, Lý Hoàng Nam chuyển hướng",
            "digest_line": "Quần vợt TP.HCM đoạt năm trên bảy huy chương vàng Đại hội khi tay vợt Lý Hoàng Nam chuyển sang thi đấu Pickleball.",
        },
        {
            "id": 8,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_08_1.jpg",
            "title": "Bóng chuyền nữ Quân Đội ngược dòng hạ Hà Nội 3-2",
            "digest_line": "Với sự trở lại của chuyền hai Lâm Oanh, bóng chuyền nữ Quân Đội lội ngược dòng nghẹt thở hạ Hà Nội 3-2.",
        },
        {
            "id": 9,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_09_1.jpg",
            "title": "Nguyễn Xuân Son đứng hạng 28 Quả Bóng Vàng châu Á",
            "digest_line": "Tiền đạo Nguyễn Xuân Son nhận 11 điểm, xếp hạng 28 Quả Bóng Vàng châu Á 2026 nơi Lee Kang-in đứng số một.",
        },
        {
            "id": 10,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_10_1.jpg",
            "title": "Lê Quang Liêm trở lại Top 15 cờ vua thế giới",
            "digest_line": "Theo bảng xếp hạng FIDE đầu tháng 12, đại kiện tướng Lê Quang Liêm đạt Elo 2731 để trở lại Top 15 thế giới.",
        },
        {
            "id": 11,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_11_1.jpg",
            "title": "Trần Quyết Chiến lỡ suất đặc cách World Cup Hurghada",
            "digest_line": "Tụt xuống hạng 17 sự kiện, cơ thủ Trần Quyết Chiến phải đánh vòng loại World Cup Hurghada thay vì vào thẳng vòng chính.",
        },
        # 12 Tin Quốc tế — Giọng Nam Minh Quân Pro (primary)
        {
            "id": 12,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_12_1.jpg",
            "title": "Man Utd sa thải giám đốc bóng đá Jason Wilcox",
            "digest_line": "Giữa sức ép khán đài Old Trafford, Manchester United chính thức sa thải giám đốc bóng đá Jason Wilcox tối 1 tháng 12.",
        },
        {
            "id": 13,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_13_1.jpg",
            "title": "Siêu máy tính dự đoán Man Utd 54% nguy cơ xuống hạng",
            "digest_line": "Xếp thứ 19 với tám điểm, Man Utd bị siêu máy tính cảnh báo 54 phần trăm nguy cơ rớt hạng và mất trăm triệu bảng.",
        },
        {
            "id": 14,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_14_1.jpg",
            "title": "Coventry của HLV Frank Lampard đánh bại Ipswich 2-0",
            "digest_line": "Cú đúp của Brandon Thomas-Asante giúp Coventry City dưới quyền huấn luyện viên Frank Lampard thắng Ipswich Town 2-0.",
        },
        {
            "id": 15,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_15_1.jpg",
            "title": "Bóng đá Anh thí điểm HLV khiếu nại trọng tài VAR",
            "digest_line": "Sau loạt tranh cãi VAR giữa Chelsea và Arsenal, bóng đá Anh sắp thí điểm hệ thống huấn luyện viên khiếu nại trọng tài.",
        },
        {
            "id": 16,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_16_1.jpg",
            "title": "Neymar thừa nhận bị buộc rời PSG vì rạn nứt với Mbappé",
            "digest_line": "Neymar tiết lộ từng bị lãnh đạo PSG gạt khỏi đội hình vì rạn nứt với Mbappé và từng suýt gia nhập Man City.",
        },
        {
            "id": 17,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_17_1.jpg",
            "title": "Xabi Alonso ủng hộ CĐV Chelsea, Mourinho bảo vệ Bellingham",
            "digest_line": "Xabi Alonso ủng hộ cổ động viên nhắc nhở Fofana vì án treo giò, còn Mourinho lên tiếng bênh vực Jude Bellingham.",
        },
        {
            "id": 18,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_18_1.jpg",
            "title": "Đủ 16 đội vòng 1/8 U17 World Cup và vụ ẩu đả Croatia",
            "digest_line": "U17 Nhật Bản thắng Hàn Quốc 3-0 cùng đủ 16 đội vào vòng 1/8 U17 World Cup sau trận xô xát của Croatia.",
        },
        {
            "id": 19,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_19_1.jpg",
            "title": "Nữ Anh thắng đậm Ukraine 4-0, Na Uy thắng ngược Xứ Wales",
            "digest_line": "Ở play-off World Cup nữ 2027, Georgia Stanway lập cú đúp giúp Anh thắng Ukraine 4-0 còn Na Uy thắng Xứ Wales 2-1.",
        },
        {
            "id": 20,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_20_1.jpg",
            "title": "Giải bóng chày MLB đình công toàn giải từ đêm 1 tháng 12",
            "digest_line": "Giải bóng chày nhà nghề Mỹ MLB chính thức đóng băng toàn bộ thị trường chuyển nhượng vì bất đồng quỹ lương.",
        },
        {
            "id": 21,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_21_1.jpg",
            "title": "Kình ngư Lani Pallister phá kỷ lục thế giới 400m tự do",
            "digest_line": "Tại Bắc Kinh, kình ngư Úc Lani Pallister phá kỷ lục thế giới 400m tự do bể ngắn với mốc 3 phút 49 giây 35.",
        },
        {
            "id": 22,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_22_1.jpg",
            "title": "Võ sĩ MMA Nhật Bản Sho Sekihara qua đời ở tuổi 35",
            "digest_line": "Võ sĩ MMA Nhật Bản Sho Sekihara qua đời ở tuổi 35 sau đòn quật đầu gây xuất huyết não tại giải RIZIN 55.",
        },
        {
            "id": 23,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_23_1.jpg",
            "title": "Huyền thoại NFL Haloti Ngata đột ngột qua đời ở tuổi 42",
            "digest_line": "Huyền thoại phòng ngự từng vô địch Super Bowl cùng Baltimore Ravens là Haloti Ngata vừa đột ngột qua đời ở tuổi 42.",
        },
    ],
}


def validate_specs(cfg: dict) -> None:
    from diemdoc.tts_text import prepare

    items = cfg["items"]
    news_items = [it for it in items if not it.get("is_intro")]
    assert len(news_items) == 23, f"Expected 23 news items, got {len(news_items)}"
    total_words = 0
    seen_imgs = set()
    seen_ids = set()

    full_seo = f"{cfg['seo_title']} | Điểm Đọc #Shorts"
    if len(full_seo) > 100:
        raise AssertionError(f"SEO title too long ({len(full_seo)}): {full_seo}")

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
