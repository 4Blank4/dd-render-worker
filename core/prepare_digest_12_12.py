# -*- coding: utf-8 -*-
"""
prepare_digest_12_12.py — Sinh cấu hình `outputs/12.12.2026/shorts/digest_specs.json`
cho Video Short Tin Nhanh 22 Tin (9:16, < 180s) ngày 12.12.2026:
  - Toàn bộ lời bình, tiêu đề SEO và mô tả 3 nền tảng do biên tập trực tiếp (không gọi API).
  - Cụm tin Thế giới lên ĐẦU (12 tin, giọng Nam `primary`), Việt Nam & Khu vực theo SAU (10 tin, giọng Nữ `secondary`).
  - Intro dùng tường thẻ dọc 2 cột ngược chiều (`.intro-vwall`) + câu mở đầu ~4s + khoảng nghỉ 0.75s (`intro_gap_ms: 750`).
  - Phần nội dung từng tin dùng chuẩn Ken Burns `pan` (1 ảnh đại diện rõ nét/tin).
"""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path
from typing import Any, Dict, List

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "core"))

from diemdoc.tts_text import prepare  # noqa: E402
from qa_precheck import BAD_THOUSANDS_RE, BANNED_PUBLIC_RE  # noqa: E402

DAY_STR = "12.12.2026"
DAY_DIR = ROOT / "outputs" / DAY_STR
IMAGES_DIR = DAY_DIR / "images"
SHORTS_DIR = DAY_DIR / "shorts"
THETHAO_PATH = DAY_DIR / "thethao.json"
SPEC_PATH = SHORTS_DIR / "digest_specs.json"

SEO_TITLE = "Tin nhanh 12/12: Bão điều tra Man City, sốc An Se-young & TP.HCM nhất toàn đoàn"

DIGEST_LINES: Dict[int, str] = {
    1: "Bê bối tài chính Man City lan rộng, kiểm toán bị điều tra, Thủ tướng Anh công bố 54 sự kiện.",
    2: "Netflix thâu tóm bản quyền World Cup 2030 và 2034 tại Mỹ giá gần 4 tỷ USD, vượt mặt Fox.",
    3: "Bốc thăm World Cup nữ 2027 tại Brazil, tuyển Anh gặp Đan Mạch, Philippines chung bảng với Mỹ.",
    4: "Ngoại hạng Anh cân bằng hiếm thấy, khoảng cách từ hạng 3 đến hạng 10 chỉ đúng 5 điểm.",
    5: "Thủ môn Andre Onana cứu thua 88 phần trăm tại Thổ Nhĩ Kỳ, trái ngược Man Utd hạng 19.",
    6: "Vinicius Junior mất suất đá chính mặc định tại Real Madrid, chịu sức ép lớn từ HLV Jose Mourinho.",
    7: "Cựu thủ quân tuyển Pháp và Tottenham, thủ môn Hugo Lloris chính thức giải nghệ ở tuổi 39.",
    8: "Cú sốc cầu lông tại Hàng Châu, An Se-young thua 0-2, đứt mạch 57 trận thắng và bị loại sớm.",
    9: "Địa chấn bóng bàn WTT Finals 2026, số một thế giới Wang Manyu thua ngược Hina Hayata sau bảy ván.",
    10: "Ngôi sao trượt băng Ilia Malinin lập kỷ lục thế giới, đạt 29,26 điểm cho một tổ hợp nhảy.",
    11: "Đêm quyền anh Cardiff nóng bỏng, Martin Bakole hạ knock-out Deontay Wilder ngay trong hiệp đấu thứ ba.",
    12: "Liên đoàn Bóng đá châu Á hoãn lễ bốc thăm vòng loại World Cup 2030 sang đầu năm 2027.",
    13: "Đoàn TP.HCM giành ngôi nhất toàn đoàn Đại hội Thể thao toàn quốc 2026, đạt 197 huy chương vàng.",
    14: "Đại hội Thể thao toàn quốc 2026 bùng nổ với 17 kỷ lục điền kinh, nhiều kỷ lục bơi bị phá.",
    15: "Bóng chuyền nam Công an Nhân dân ngược dòng thắng Quân đội 3-2, giành huy chương vàng lịch sử.",
    16: "Bóng chuyền nữ Quân đội đánh bại Hà Nội 3-1, bảo vệ thành công ngôi hậu Đại hội lần thứ năm.",
    17: "Đáng tiếc tại môn thể dục dụng cụ, vận động viên Nguyễn Phước Hải chấn thương nặng ở chung kết.",
    18: "Billiards Việt Nam thắng lớn ở Ai Cập, Thanh Lực hạ Merckx 50-41, hẹn Quyết Chiến ở bán kết.",
    19: "Liên đoàn Bóng đá Việt Nam đạt thỏa thuận gia hạn hợp đồng với HLV Kim Sang-sik đến năm 2028.",
    20: "Vòng 11 V-League rực lửa, Hà Nội FC đè bẹp Thể Công Viettel 3-0 để vươn lên nhì bảng.",
    21: "Thép Xanh Nam Định đánh bại Sông Lam Nghệ An 2-0, cắt đứt chuỗi 10 trận bất bại.",
    22: "FIFA phê duyệt danh sách trọng tài Việt Nam năm 2027, bổ sung ba gương mặt mới chuẩn quốc tế.",
}

LEAD_IMAGES: Dict[int, str] = {
    1: "Tin_01_2.jpg",
    2: "Tin_02_1.jpg",
    3: "Tin_03_1.jpg",
    4: "Tin_04_1.jpg",
    5: "Tin_05_1.jpg",
    6: "Tin_06_1.jpg",
    7: "Tin_07_1.jpg",
    8: "Tin_08_1.jpg",
    9: "Tin_09_1.jpg",
    10: "Tin_10_1.jpg",
    11: "Tin_11_1.jpg",
    12: "Tin_12_1.jpg",
    13: "Tin_13_2.jpg",
    14: "Tin_14_1.jpg",
    15: "Tin_15_1.jpg",
    16: "Tin_16_1.jpg",
    17: "Tin_17_3.jpg",
    18: "Tin_18_2.jpg",
    19: "Tin_19_1.jpg",
    20: "Tin_20_1.jpg",
    21: "Tin_21_1.jpg",
    22: "Tin_22_2.jpg",
}


def _clean_line(text: str) -> str:
    txt = (text or "").replace("\u2011", "-").replace("\u2010", "-").replace("°", " độ ")
    txt = re.sub(r"\s+", " ", txt).strip()
    txt = re.sub(r"(\d+)\s*%", r"\1 phần trăm", txt)
    txt = re.sub(r"Thể\s+[Cc]ông\s*[-–]\s*Viettel", "Thể Công Viettel", txt)
    txt = re.sub(r"(?<!\d\.)\b(\d{1,3})\.(\d{3})\b(?!\.\d{2,4})", r"\1\2", txt)
    if txt and txt[-1] not in ".!?":
        txt += "."
    return txt


def build_specs() -> Dict[str, Any]:
    raw_items = json.loads(THETHAO_PATH.read_text(encoding="utf-8"))
    main_items = [it for it in raw_items if 1 <= int(it.get("id", 0)) <= 22]
    assert len(main_items) == 22, f"Kỳ vọng 22 tin chính (1..22), tìm thấy {len(main_items)}"

    intro_line = _clean_line(
        "Điểm Đọc tin nhanh 12 tháng 12, bão điều tra Man City, sốc An Se-young cùng cột mốc thể thao Việt Nam."
    )

    items_out: List[Dict[str, Any]] = [
        {
            "id": 0,
            "is_intro": True,
            "pill_label": "MỞ ĐẦU • 12.12",
            "hud_kicker": "ĐIỂM ĐỌC THỂ THAO",
            "hud_title": "22 TIÊU ĐIỂM THỂ THAO 12.12",
            "region": "Tổng hợp",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": LEAD_IMAGES[1],
            "extra_images": [LEAD_IMAGES[8], LEAD_IMAGES[13]],
            "post_pause_sec": 0.75,
            "news_source": "BBC SPORT / THANH NIÊN",
            "title": "Mở đầu & Điểm nhấn thể thao 12.12.2026",
            "digest_line": intro_line,
        }
    ]

    for it in main_items:
        sid = int(it["id"])
        is_world = sid <= 12
        src = str(it.get("news_source") or it.get("source") or "ĐIỂM ĐỌC").strip().upper()
        src_parts = [s.strip() for s in src.split("/") if s.strip()][:2]
        items_out.append({
            "id": sid,
            "region": "Quốc tế" if is_world else "Việt Nam",
            "voice_preset": "primary" if is_world else "secondary",
            "voice_gender": "Nam" if is_world else "Nữ",
            "news_source": " / ".join(src_parts) if src_parts else "ĐIỂM ĐỌC",
            "title": _clean_line(str(it.get("title") or "")).rstrip("."),
            "digest_line": _clean_line(DIGEST_LINES[sid]),
            "image_file": LEAD_IMAGES[sid],
        })

    desc_list = [
        "Điểm đọc nhanh 22 tin tức thể thao nóng nhất ngày 12/12/2026: Cơ quan giám sát kiểm toán Anh điều tra BDO LLP vụ Man City (nguy cơ trừ 42–207 điểm) cùng hồ sơ 54 sự kiện, Netflix thâu tóm bản quyền World Cup 2030 & 2034 tại Mỹ giá gần 4 tỷ USD, An Se-young đứt mạch 57 trận thắng tại BWF World Tour Finals và Martin Bakole hạ knock-out Deontay Wilder hiệp 3.",
        "Cùng loạt tin nóng Việt Nam: Đoàn TP.HCM giành ngôi nhất toàn đoàn Đại hội Thể thao toàn quốc 2026 sau 24 năm với 197 HCV, bóng chuyền nam Công an Nhân dân ngược dòng thắng Quân đội 3-2, Trần Thanh Lực ngược dòng thắng Eddy Merckx 50-41 hẹn Trần Quyết Chiến ở bán kết World Cup billiards Ai Cập, VFF gia hạn hợp đồng HLV Kim Sang-sik tới năm 2028 và Hà Nội FC thắng đậm Thể Công Viettel 3-0.",
    ]

    fb_hook = (
        "🔥 22 TIN THỂ THAO NÓNG NHẤT 12/12: BÃO ĐIỀU TRA MAN CITY, SỐC AN SE-YOUNG & TP.HCM NHẤT TOÀN ĐOÀN"
    )
    tiktok_cap = (
        "Điểm nhanh 22 tin thể thao nóng nhất 12/12: Man City bị siết hồ sơ kiểm toán, Netflix thâu tóm World Cup tại Mỹ, An Se-young đứt mạch 57 trận thắng và TP.HCM vô địch Đại hội sau 24 năm."
    )

    return {
        "day": DAY_STR,
        "title": "TIN NHANH THỂ THAO 12.12",
        "hide_date_chip": False,
        "out_video_name": "Short_Tin_Nhanh_22_Tin.mp4",
        "gap_ms": 200,
        "intro_gap_ms": 750,
        "seo_title": SEO_TITLE,
        "description": desc_list,
        "fb_hook": fb_hook,
        "tiktok_caption": tiktok_cap,
        "sources_line": "📰 Nguồn tin: BBC Sport, Sky Sports, The Guardian, Thanh Niên, Tuổi Trẻ, VnExpress, Dân Trí.",
        "hashtags": [
            "#Shorts",
            "#TinNhanh",
            "#DiemDoc",
            "#DiemDocTheThao",
            "#ManCity",
            "#WorldCup",
            "#AnSeYoung",
            "#DaiHoiTheThaoToanQuoc2026",
            "#TPHCM",
            "#KimSangSik",
            "#HaNoiFC",
            "#TranThanhLuc",
        ],
        "thumb": {
            "style": "cyber_split",
            "image": LEAD_IMAGES[1],
            "cards": [
                {"file": LEAD_IMAGES[1], "tag": "MAN CITY 42-207Đ", "pos": "50% 25%"},
                {"file": LEAD_IMAGES[8], "tag": "SỐC AN SE-YOUNG", "pos": "45% 18%"},
                {"file": LEAD_IMAGES[13], "tag": "TP.HCM 197 HCV", "pos": "50% 20%"},
            ],
            "kicker": "ĐIỂM NHANH 22 TIN THỂ THAO 12.12",
            "hero_html": '<span class="hl-cyan">22 TIN NHANH!</span><br><span class="hl-white">BÃO MAN CITY</span><br><span class="hl-yellow">TP.HCM 197 HCV</span>',
            "line1": "BÃO MAN CITY",
            "line2": "TP.HCM 197 HCV",
            "subtitle": "NETFLIX MUA WORLD CUP • AN SE-YOUNG BỊ LOẠI • THANH LỰC BÁN KẾT",
            "badge": "22 TIN NHANH",
            "tag_a": "THẾ GIỚI & VN",
            "tag_b": "12.12.2026",
            "hero_size": "70",
            "obj_pos": "50% 25%",
        },
        "items": items_out,
    }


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

    raw_items_map = {
        int(r["id"]): f"{r.get('title', '')} {r.get('summary', '')}"
        for r in json.loads(THETHAO_PATH.read_text(encoding="utf-8"))
    }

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
        if not it.get("is_intro"):
            src_txt = raw_items_map.get(int(it["id"]), "")
            for sc in re.findall(r"(?<![\d,.])\b(\d+)\s*-\s*(\d+)\b(?![\d,.])", line):
                sc_norm = f"{sc[0]}-{sc[1]}"
                rev_norm = f"{sc[1]}-{sc[0]}"
                if sc[0] == sc[1] and re.search(r"\b(thắng|thua)\b", line, flags=re.IGNORECASE):
                    raise AssertionError(f"Item #{it['id']:02d} dùng thắng/thua với tỷ số hòa {sc_norm}: '{line}'")
                if sc_norm != "1-8" and sc_norm not in src_txt.replace(" ", "") and rev_norm not in src_txt.replace(" ", ""):
                    raise AssertionError(f"Item #{it['id']:02d} xuất hiện tỷ số '{sc_norm}' không có trong nguồn gốc!")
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
    cfg = build_specs()
    validate_specs(cfg)
    SHORTS_DIR.mkdir(parents=True, exist_ok=True)
    SPEC_PATH.write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[ok] Đã xuất {SPEC_PATH}")


if __name__ == "__main__":
    main()
