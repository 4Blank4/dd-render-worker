# -*- coding: utf-8 -*-
"""
prepare_digest_01_12.py — Sinh cấu hình `outputs/01.12.2026/shorts/digest_specs.json`
cho Video Short Tin Nhanh 22 Tin (9:16, < 180s) ngày 01.12.2026, tích hợp câu dẫn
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

DAY_STR = "01.12.2026"
DAY_DIR = ROOT / "outputs" / DAY_STR
IMAGES_DIR = DAY_DIR / "images"
SHORTS_DIR = DAY_DIR / "shorts"
SPEC_PATH = SHORTS_DIR / "digest_specs.json"


DIGEST_SPECS = {
    "day": DAY_STR,
    "title": "TIN NHANH THỂ THAO 01.12",
    "hide_date_chip": False,
    "out_video_name": "Short_Tin_Nhanh_22_Tin.mp4",
    "gap_ms": 200,
    "intro_gap_ms": 750,
    "seo_title": "Tin nhanh 01/12: Man Utd báo động đỏ & CAHN quyết đấu Kashiwa Reysol",
    "description": [
        "Điểm đọc nhanh 22 tin tức thể thao nóng nhất ngày 01/12/2026 từ AFC Champions League Elite, V-League 2026-2027, U17 World Cup 2026, Đại hội Thể thao toàn quốc 2026 tới Giải Vô địch Cờ vua Thế giới, Ngoại hạng Anh, Serie A, La Liga, Bundesliga và MLS Cup Playoffs.",
        "Nổi bật báo động đỏ tại Manchester United khi Pochettino cảnh báo nguy cơ xuống hạng, Công an Hà Nội làm khách Kashiwa Reysol lúc 17h00 hôm nay, Javokhir Sindarov thắng Gukesh sau 25 nước đi ở ván 6 giải Vua cờ, Neymar vượt mốc 500 bàn và Inter Miami của Messi bị loại.",
    ],
    "fb_hook": "🔥 22 TIN THỂ THAO NÓNG NHẤT 01/12 TRONG HƠN 2 PHÚT!",
    "tiktok_caption": "Điểm nhanh 22 tin nóng thể thao 01/12: Báo động đỏ tại Man Utd dưới thời Pochettino, CAHN đấu Kashiwa Reysol tại Cúp C1 châu Á, Sindarov hạ Vua cờ Gukesh sau 25 nước, Neymar cán mốc 500 bàn và Inter Miami của Messi bị loại ở MLS Playoffs!",
    "sources_line": "📰 Nguồn tin: Thanh Niên, VnExpress, Tuổi Trẻ, Dân Trí, BBC Sport, Sky Sports, The Guardian.",
    "hashtags": [
        "#Shorts",
        "#TinNhanh",
        "#DiemDoc",
        "#DiemDocTheThao",
        "#ManUtd",
        "#CongAnHaNoi",
        "#AFCChampionsLeague",
        "#Neymar",
        "#Messi",
        "#VuaCo2026",
        "#DaiHoiTheThaoToanQuoc2026",
    ],
    "thumb": {
        "style": "clash_diagonal",
        "image": "Tin_16_1.jpg",
        "bottom_image": "Tin_01_1.jpg",
        "kicker": "ĐIỂM NHANH 22 TIN THỂ THAO 01.12",
        "hero_html": '<span class="hl-cyan">22 TIN NHANH!</span><br><span class="hl-white">MAN UTD BÁO ĐỘNG ĐỎ</span><br><span class="hl-yellow">CAHN ĐẤU KASHIWA</span>',
        "line1": "MAN UTD BÁO ĐỘNG ĐỎ",
        "line2": "CAHN ĐẤU KASHIWA REYSOL",
        "subtitle": "SINDAROV 4-2 • NEYMAR 500 BÀN • MESSI BỊ LOẠI",
        "badge": "22 TIN NHANH",
        "tag_a": "VN & QUỐC TẾ",
        "tag_b": "01.12.2026",
        "hero_size": "70",
        "obj_pos": "center 20%",
        "top_pos": "center 20%",
        "bot_pos": "center 20%",
    },
    "items": [
        # Intro — Câu dẫn ngắn gọn (~4s) + nghỉ 0.75s trước Tin 01
        {
            "id": 0,
            "is_intro": True,
            "pill_label": "MỞ ĐẦU • 01.12",
            "region": "Tổng hợp",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_16_1.jpg",
            "extra_images": ["Tin_13_1.jpg", "Tin_01_1.jpg"],
            "post_pause_sec": 0.75,
            "title": "Mở đầu & Điểm nhấn thể thao 01.12.2026",
            "digest_line": "Chào mừng quý vị đến với Điểm Đọc, điểm nhanh 22 tin thể thao nóng nhất ngày 1 tháng 12, bắt đầu ngay sau đây.",
        },
        # 12 Tin Việt Nam & Khu vực — Giọng Nữ Ngọc Huyền (secondary)
        {
            "id": 1,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_01_1.jpg",
            "title": "CAHN làm khách Kashiwa Reysol lúc 17h00 hôm nay",
            "digest_line": "Chiều nay 17 giờ, Công an Hà Nội làm khách trên sân á quân Nhật Bản Kashiwa Reysol ở vòng bảng AFC Champions League Elite.",
        },
        {
            "id": 2,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_02_1.jpg",
            "title": "CLB Công an TP.HCM chia tay HLV Arthur Diles",
            "digest_line": "Chiều 30 tháng 11, câu lạc bộ Công an TP.HCM chia tay huấn luyện viên Arthur Diles sau chuỗi bốn trận thua liên tiếp.",
        },
        {
            "id": 3,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_03_1.jpg",
            "title": "Siêu phẩm giật gót của Lê Sỹ Bách lọt Top 10 FIFA",
            "digest_line": "Pha vô lê đánh gót của Lê Sỹ Bách vào lưới U17 Bỉ được FIFA chọn vào tốp mười bàn đẹp nhất vòng bảng.",
        },
        {
            "id": 4,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_04_1.jpg",
            "title": "U17 Việt Nam chạy nhiều hơn Tây Ban Nha, Argentina",
            "digest_line": "Thống kê FIFA cho thấy U17 Việt Nam chạy trung bình 109,9 ki-lô-mét mỗi trận, xếp trên cả Tây Ban Nha lẫn Argentina.",
        },
        {
            "id": 5,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_05_1.jpg",
            "title": "Tương lai HLV Cristiano Roland ở U17 Việt Nam bỏ ngỏ",
            "digest_line": "Huấn luyện viên Cristiano Roland đã trở về đội trẻ Hà Nội sau World Cup, chờ VFF họp bàn nhân sự vào tháng 1.",
        },
        {
            "id": 6,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_06_1.jpg",
            "title": "TP.HCM chạm mốc 133 HCV, Hà Nội lên 116 HCV Đại hội",
            "digest_line": "Đến tối 30 tháng 11, đoàn TP.HCM dẫn đầu Đại hội với 133 huy chương vàng, còn Hà Nội bám đuổi với 116 vàng.",
        },
        {
            "id": 7,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_07_1.jpg",
            "title": "Bóng rổ nữ TP.HCM vô địch Đại hội lần thứ tư liên tiếp",
            "digest_line": "Cặp song sinh Thảo My, Thảo Vy cùng Tiểu Duy giúp bóng rổ nữ TP.HCM thắng Hà Nội 86-64 ở chung kết.",
        },
        {
            "id": 8,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_08_1.jpg",
            "title": "Thanh Thúy giúp bóng chuyền nữ Tây Ninh thắng Quân Đội 3-2",
            "digest_line": "Trần Thị Thanh Thúy tỏa sáng rực rỡ giúp bóng chuyền nữ Tây Ninh lội ngược dòng hạ Quân Đội 3-2 đầy kịch tính.",
        },
        {
            "id": 9,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_09_1.jpg",
            "title": "Đoàn Minh Kiệt ghi sê-ri lớn giành HCV carom 3 băng",
            "digest_line": "Cơ thủ Đoàn Minh Kiệt tung loạt sê-ri bùng nổ thắng Nguyễn Nhất Hòa 40-27 chỉ sau 16 lượt cơ ở chung kết.",
        },
        {
            "id": 10,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_10_1.jpg",
            "title": "Cung thủ Lộc Thị Đào giành 4 HCV và phá kỷ lục Đại hội",
            "digest_line": "Nữ cung thủ Lộc Thị Đào bùng nổ với bốn huy chương vàng, hai bạc và phá kỷ lục cự ly 60 mét.",
        },
        {
            "id": 11,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_11_1.jpg",
            "title": "Án phạt doping Asiad 2026 & tay vợt từng thắng Thùy Linh",
            "digest_line": "Tài năng cầu lông Thái Lan Pitchamon từng thắng Nguyễn Thùy Linh bị cấm ba tháng vì dương tính chất cấm tại Asiad.",
        },
        {
            "id": 12,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "image_file": "Tin_12_2.jpg",
            "title": "Esports Việt Nam hụt vô địch Free Fire thế giới 2026",
            "digest_line": "P Esports dẫn đầu 160 điểm nhưng vẫn hụt ngôi vô địch Free Fire thế giới vào tay Fluxo W7M bởi luật Champion Rush.",
        },
        # 10 Tin Quốc tế — Giọng Nam Minh Quân Pro (primary)
        {
            "id": 13,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_13_1.jpg",
            "title": "Ván 6 Vua cờ 2026: Sindarov hạ Gukesh sau 25 nước",
            "digest_line": "Javokhir Sindarov cầm quân Đen đánh bại Gukesh Dommaraju chỉ sau 25 nước đi ở ván sáu, nới rộng tỷ số lên 4-2.",
        },
        {
            "id": 14,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_14_1.jpg",
            "title": "Xác định 8 đội đầu tiên vào vòng 1/8 U17 World Cup",
            "digest_line": "Brazil thắng Mozambique 5-0, Italy, Argentina, Tây Ban Nha thắng đậm cùng Croatia vào vòng 1/8 U17 World Cup 2026.",
        },
        {
            "id": 15,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_15_1.jpg",
            "title": "Neymar vượt cột mốc 500 bàn thắng sự nghiệp",
            "digest_line": "Neymar ghi một quả đá phạt trực tiếp và một phạt đền giúp Santos thắng 3-2, chính thức chạm mốc 501 bàn thắng.",
        },
        {
            "id": 16,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_16_2.jpg",
            "title": "Báo động đỏ tại Man Utd, Pochettino cảnh báo xuống hạng",
            "digest_line": "Rơi xuống hạng 19 Ngoại hạng Anh, huấn luyện viên Mauricio Pochettino kêu gọi Manchester United đoàn kết tránh xuống hạng.",
        },
        {
            "id": 17,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_17_4.jpg",
            "title": "Man City khiếu nại 5 tình huống trọng tài tới Pro Ref",
            "digest_line": "Manchester City gửi thư khiếu nại năm quyết định trọng tài ở trận hòa Arsenal 2-2, tâm điểm pha chạm tay phút 96.",
        },
        {
            "id": 18,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_18_1.jpg",
            "title": "Chelsea kiên nhẫn bảo vệ HLV Xabi Alonso",
            "digest_line": "Dù thua bốn trong năm trận gần nhất và tụt xuống hạng 11, ban lãnh đạo Chelsea vẫn đặt niềm tin vào Xabi Alonso.",
        },
        {
            "id": 19,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_19_1.jpg",
            "title": "Inter Miami của Lionel Messi bị loại ở vòng 1 MLS Playoffs",
            "digest_line": "Nhà đương kim vô địch Inter Miami của Lionel Messi bất ngờ thua Columbus Crew ở vòng một play-off MLS 2026.",
        },
        {
            "id": 20,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_20_1.jpg",
            "title": "AC Milan thắng Cagliari 1-0, Atalanta hạ Lecce 2-1",
            "digest_line": "Rạng sáng 1 tháng 12, AC Milan hạ Cagliari 1-0 nhờ bàn của Rabiot, Atalanta thắng Lecce 2-1 còn Espanyol hòa 0-0.",
        },
        {
            "id": 21,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_21_1.jpg",
            "title": "Cristiano Ronaldo lần đầu tập cùng con trai ở Al Nassr",
            "digest_line": "Cristiano Ronaldo lần đầu đứng chung sân tập đội một Al Nassr với con trai 16 tuổi được đôn từ đội U17.",
        },
        {
            "id": 22,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_22_1.jpg",
            "title": "Vuskovic trở lại sau 4 năm giúp Hamburg hòa Bayern 0-0",
            "digest_line": "Trung vệ Mario Vuskovic chơi trọn 90 phút ngày tái xuất sau bốn năm án phạt, giúp Hamburg cầm hòa Bayern Munich 0-0.",
        },
    ],
}


def validate_specs(cfg: dict) -> None:
    from diemdoc.tts_text import prepare

    items = cfg["items"]
    news_items = [it for it in items if not it.get("is_intro")]
    assert len(news_items) == 22, f"Expected 22 news items, got {len(news_items)}"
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
