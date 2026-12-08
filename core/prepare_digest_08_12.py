# -*- coding: utf-8 -*-
"""
prepare_digest_08_12.py — Sinh cấu hình `outputs/08.12.2026/shorts/digest_specs.json`
cho Video Short Tin Nhanh 23 Tin (9:16, < 180s) ngày 08.12.2026:
  - Cụm tin Thế giới & Tin nóng lên ĐẦU (15 tin, giọng Nam `primary`), Việt Nam & Khu vực theo SAU (8 tin, giọng Nữ `secondary`).
  - Intro dùng tường thẻ dọc 2 cột ngược chiều (`.intro-vwall`) + câu mở đầu ~4-5s + khoảng nghỉ 0.75s (`intro_gap_ms: 750`).
  - Phần nội dung từng tin áp dụng 3D Coverflow xoay vòng (`display_mode: "coverflow_3d"`, `coverflow_speed: 0.62`),
    tự động gắn 2–5 ảnh HD không trùng MD5 cho mỗi tin để khán giả quan sát rõ từng ảnh.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import sys
from pathlib import Path
from typing import List, Tuple

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "core"))

from diemdoc.tts_text import prepare
from qa_precheck import BAD_THOUSANDS_RE, BANNED_PUBLIC_RE

DAY_STR = "08.12.2026"
DAY_DIR = ROOT / "outputs" / DAY_STR
IMAGES_DIR = DAY_DIR / "images"
SHORTS_DIR = DAY_DIR / "shorts"
SPEC_PATH = SHORTS_DIR / "digest_specs.json"


def collect_unique_scene_images(scene_id: int, max_images: int = 5) -> Tuple[str, List[str]]:
    """Thu thập 2–5 ảnh HD không trùng MD5 từ `outputs/08.12.2026/images/Tin_{id:02d}_*.jpg`."""
    files = sorted(IMAGES_DIR.glob(f"Tin_{scene_id:02d}_*.jpg"))
    seen_md5: set[str] = set()
    unique_names: List[str] = []
    for fp in files:
        h = hashlib.md5(fp.read_bytes()).hexdigest()
        if h in seen_md5:
            continue
        seen_md5.add(h)
        unique_names.append(fp.name)
        if len(unique_names) >= max_images:
            break
    if not unique_names:
        raise FileNotFoundError(f"Không tìm thấy ảnh cho Tin_{scene_id:02d}")
    return unique_names[0], unique_names[1:]


DIGEST_SPECS = {
    "day": DAY_STR,
    "title": "TIN NHANH THỂ THAO 08.12",
    "hide_date_chip": False,
    "display_mode": "coverflow_3d",
    "coverflow_speed": 0.62,
    "out_video_name": "Short_Tin_Nhanh_23_Tin.mp4",
    "gap_ms": 200,
    "intro_gap_ms": 750,
    "seo_title": "Tin nhanh 08/12: Man City bị điều tra, Bezos mua Liverpool & U17 World Cup",
    "description": [
        "Điểm đọc nhanh 23 tin tức thể thao nóng nhất ngày 08/12/2026: Cơ quan Quản lý Bóng đá Độc lập Anh mở hồ sơ điều tra Chủ tịch Khaldoon Al Mubarak và CEO Ferran Soriano của Man City; liên minh có tỷ phú Jeff Bezos được duyệt mua 38% cổ phần Liverpool; cổ động viên tìm tới nhà riêng CEO Man Utd Omar Berrada giữa tin đồn thâu tóm 10 tỷ USD; vòng 3 Cúp FA đưa Man Utd đụng độ Chelsea.",
        "Cùng diễn biến nóng từ tứ kết U17 World Cup 2026 (U17 Nhật Bản thua U17 Pháp 0-1, Tây Ban Nha, Ý và Senegal vào bán kết), cảnh sát Pháp phá âm mưu bắt cóc Kylian Mbappé từ nhà tù, vòng 6 Champions League và thể thao Việt Nam: Thể Công Viettel hòa SHB Đà Nẵng 1-1, đoàn TP.HCM chạm mốc 175 HCV Đại hội 2026, Trần Minh Trí phá kỷ lục cử đẩy 176 kg và cơ thủ Nguyễn Đình Quốc tung sê-ri 17 điểm ở World Cup Ai Cập.",
    ],
    "fb_hook": "🔥 23 TIN THỂ THAO NÓNG NHẤT 08/12: LÃNH ĐẠO MAN CITY NGUY CƠ BỊ CẤM, JEFF BEZOS MUA LIVERPOOL & U17 NHẬT BẢN DỪNG BƯỚC!",
    "tiktok_caption": "Điểm nhanh 23 tin nóng thể thao 08/12: Anh điều tra dàn lãnh đạo Man City, Jeff Bezos được duyệt mua 38% cổ phần Liverpool, CĐV tìm tới nhà CEO Man Utd, phá âm mưu bắt cóc Mbappé, U17 Nhật Bản gục ngã phút 85 và Thể Công Viettel hòa 1-1.",
    "sources_line": "📰 Nguồn tin: BBC Sport, Sky Sports, The Guardian, Thanh Niên, Tuổi Trẻ, VnExpress, Dân Trí.",
    "hashtags": [
        "#Shorts",
        "#TinNhanh",
        "#DiemDoc",
        "#DiemDocTheThao",
        "#ManCity",
        "#Liverpool",
        "#ManUtd",
        "#U17WorldCup2026",
        "#ChampionsLeague",
        "#VLeague",
        "#TheCongViettel",
        "#DaiHoiTheThaoToanQuoc2026",
    ],
    "thumb": {
        "style": "cyber_split",
        "image": "Tin_01_1.jpg",
        "cards": [
            {"file": "Tin_01_1.jpg", "tag": "IFR ĐIỀU TRA", "pos": "50% 18%"},
            {"file": "Tin_02_1.jpg", "tag": "BEZOS 38%", "pos": "center 18%"},
            {"file": "Tin_07_1.jpg", "tag": "U17 WORLD CUP", "pos": "center 20%"},
        ],
        "kicker": "ĐIỂM NHANH 23 TIN THỂ THAO 08.12",
        "hero_html": '<span class="hl-cyan">23 TIN NHANH!</span><br><span class="hl-white">MAN CITY BỊ ĐIỀU TRA</span><br><span class="hl-yellow">BEZOS MUA LIVERPOOL</span>',
        "line1": "MAN CITY BỊ ĐIỀU TRA",
        "line2": "BEZOS MUA LIVERPOOL",
        "subtitle": "CĐV TỚI NHÀ CEO MAN UTD • U17 WORLD CUP • THỂ CÔNG VIETTEL 1-1",
        "badge": "23 TIN NHANH",
        "tag_a": "THẾ GIỚI & VN",
        "tag_b": "08.12.2026",
        "hero_size": "70",
        "obj_pos": "50% 18%",
    },
    "items": [
        {
            "id": 0,
            "is_intro": True,
            "pill_label": "MỞ ĐẦU • 08.12",
            "hud_kicker": "ĐIỂM ĐỌC THỂ THAO",
            "hud_title": "23 TIÊU ĐIỂM THỂ THAO 08.12",
            "region": "Tổng hợp",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": "Tin_01_1.jpg",
            "extra_images": ["Tin_02_1.jpg", "Tin_07_1.jpg"],
            "post_pause_sec": 0.75,
            "news_source": "BBC SPORT / VNEXPRESS",
            "title": "Mở đầu & Điểm nhấn thể thao 08.12.2026",
            "digest_line": "Điểm Đọc tin nhanh 8 tháng 12, bóng đá Anh biến động dữ dội cùng tứ kết U17 World Cup.",
        },
        # ════════════════════════════════════════════════════════════════════
        # CỤM 1 (ƯU TIÊN LÊN ĐẦU): 15 TIN THẾ GIỚI — Giọng Nam (primary)
        # ════════════════════════════════════════════════════════════════════
        {
            "id": 1,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "BBC SPORT / THE GUARDIAN",
            "title": "Lãnh đạo Man City nguy cơ bị cấm điều hành bóng đá Anh",
            "digest_line": "Cơ quan quản lý Anh mở hồ sơ xem xét cấm Chủ tịch và CEO Man City, sau phán quyết 958 trang.",
        },
        {
            "id": 2,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "THE GUARDIAN / BBC SPORT",
            "title": "Tỷ phú Jeff Bezos được duyệt mua 38% cổ phần Liverpool",
            "digest_line": "Liên minh có tỷ phú Jeff Bezos được duyệt mua 38 phần trăm cổ phần Liverpool, giá khoảng 2 tỷ bảng.",
        },
        {
            "id": 3,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "VNEXPRESS / TUỔI TRẺ",
            "title": "CĐV tới tận nhà CEO Man Utd giữa tin đồn thâu tóm 10 tỷ USD",
            "digest_line": "Cổ động viên tìm tới tận nhà riêng CEO Omar Berrada, giữa tin đồn liên minh Saudi Arabia hỏi mua Man Utd.",
        },
        {
            "id": 4,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "BBC SPORT / THE GUARDIAN",
            "title": "Pochettino chỉ trích Ngoại hạng Anh vụ chấn thương Leny Yoro",
            "digest_line": "HLV Pochettino chỉ trích Ngoại hạng Anh chỉ cho khởi động 21 phút, khiến trung vệ Leny Yoro chấn thương.",
        },
        {
            "id": 5,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "BBC SPORT / SKY SPORTS",
            "title": "Bốc thăm vòng 3 Cúp FA: Man Utd làm khách sân Chelsea",
            "digest_line": "Bốc thăm vòng 3 Cúp FA đưa Man Utd hành quân tới sân Chelsea, đánh dấu ngày Pochettino gặp đội cũ.",
        },
        {
            "id": 6,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "VNEXPRESS / TUỔI TRẺ",
            "title": "Pháp phá âm mưu bắt cóc Kylian Mbappé từ trong nhà tù",
            "digest_line": "Cảnh sát Pháp bắt 6 nghi phạm tuổi teen âm mưu bắt cóc Mbappé, do phạm nhân chỉ đạo từ trong tù.",
        },
        {
            "id": 7,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "THANH NIÊN / TUỔI TRẺ",
            "title": "U17 Nhật Bản áp đảo vẫn thua nghiệt ngã U17 Pháp 0-1",
            "digest_line": "Tung 15 cú sút gấp ba đối thủ, U17 Nhật Bản vẫn thua Pháp 0-1 bởi bàn thắng phút 85.",
        },
        {
            "id": 8,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "THANH NIÊN / DÂN TRÍ",
            "title": "Tây Ban Nha, Ý và Senegal vào bán kết U17 World Cup trên chấm 11m",
            "digest_line": "Ba trận tứ kết còn lại định đoạt trên chấm luân lưu, đưa Tây Ban Nha, Ý và Senegal đi tiếp.",
        },
        {
            "id": 9,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "VNEXPRESS / TUỔI TRẺ",
            "title": "Lượt 6 Champions League: Barcelona đụng độ Man City tại Camp Nou",
            "digest_line": "Rạng sáng 9 tháng 12, Barcelona toàn thắng 8 trận liên tiếp tiếp đón Man City, còn Aston Villa gặp PSG.",
        },
        {
            "id": 10,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "THE GUARDIAN / FIDE",
            "title": "Ván 11 Vua cờ Thế giới 2026: Gukesh thắng Sindarov rút ngắn 5-6",
            "digest_line": "Thắng ván 11 sau 68 nước bằng quân đen, Gukesh lần đầu hạ Sindarov để rút ngắn tỷ số còn 5-6.",
        },
        {
            "id": 11,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "BBC SPORT / THE GUARDIAN",
            "title": "Hai cầu thủ bóng chày Cleveland Guardians bị kết tội bán độ",
            "digest_line": "Hai cầu thủ ném bóng Cleveland Guardians bị tòa án Mỹ kết tội dàn xếp cá độ hơn 400000 USD.",
        },
        {
            "id": 12,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "SKY SPORTS / THE GUARDIAN",
            "title": "Max Verstappen chê xe Red Bull 2026, McLaren dọa khiếu nại FIA",
            "digest_line": "Max Verstappen bỏ chạy thử và chê thẳng xe F1 mới, trong khi McLaren cân nhắc khiếu nại án phạt của Norris.",
        },
        {
            "id": 13,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "BBC FOOTBALL",
            "title": "Cựu tuyển thủ Nam Phi Thando Mngomeni bị sát hại tại Johannesburg",
            "digest_line": "Làng bóng đá Nam Phi bàng hoàng trước tin cựu tuyển thủ Thando Mngomeni bị sát hại ở tuổi 43.",
        },
        {
            "id": 14,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "SKY SPORTS / BBC SPORT",
            "title": "Đêm VAR hỗn loạn tại Scotland: Rangers thắng Hibernian đòi ngôi đầu",
            "digest_line": "Ryan Naderi lập cú đúp phạt đền giữa đêm VAR hỗn loạn, giúp Rangers thắng Hibernian 2-1 đòi ngôi đầu.",
        },
        {
            "id": 15,
            "region": "Quốc tế",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "news_source": "BBC SPORT / SKY SPORTS",
            "title": "Sục sôi trước đại chiến Fury gặp Joshua và lời thách đấu Jake Paul",
            "digest_line": "Anthony Joshua sẵn sàng thượng đài gặp Tyson Fury ngày 11 tháng 12, còn Jake Paul đòi tái đấu sau đó.",
        },
        # ════════════════════════════════════════════════════════════════════
        # CỤM 2: 8 TIN VIỆT NAM & KHU VỰC — Giọng Nữ (secondary)
        # ════════════════════════════════════════════════════════════════════
        {
            "id": 16,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "news_source": "THANH NIÊN / TUỔI TRẺ",
            "title": "Thể Công Viettel hòa tranh cãi SHB Đà Nẵng, nối dài 15 trận không thắng",
            "digest_line": "Thể Công Viettel hòa tranh cãi Đà Nẵng 1-1, nối dài chuỗi 15 trận không thắng nhưng tạm thoát đáy bảng.",
        },
        {
            "id": 17,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "news_source": "THANH NIÊN / TUỔI TRẺ",
            "title": "Quang Hải chỉ bị chuột rút giữa nỗi lo tụt hạng châu Á",
            "digest_line": "Quang Hải xác nhận chỉ bị chuột rút, giữa lúc Công an Hà Nội gồng gánh điểm số cho bóng đá Việt Nam tại AFC.",
        },
        {
            "id": 18,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "news_source": "THANH NIÊN",
            "title": "CLB Công an TP.HCM sang Singapore quyết thắng Tampines Rovers",
            "digest_line": "Câu lạc bộ Công an TP.HCM hành quân sang Singapore, quyết thắng Tampines Rovers để chiếm ngôi đầu Shopee Cup.",
        },
        {
            "id": 19,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "news_source": "THANH NIÊN / ĐẠI HỘI 2026",
            "title": "TP.HCM chạm mốc 175 HCV Đại hội 2026, Trần Minh Trí phá kỷ lục cử tạ",
            "digest_line": "Hết ngày 7 tháng 12, đoàn TP.HCM đạt 175 huy chương vàng, còn lực sĩ Trần Minh Trí phá kỷ lục cử đẩy 176 kg.",
        },
        {
            "id": 20,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "news_source": "THANH NIÊN / TUỔI TRẺ",
            "title": "Thanh Thúy đưa bóng chuyền nữ Tây Ninh vào bán kết gặp Hà Nội",
            "digest_line": "Thanh Thúy giúp bóng chuyền nữ Tây Ninh thắng Ninh Bình 3-0, hẹn tái đấu Hà Nội tại bán kết Đại hội.",
        },
        {
            "id": 21,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "news_source": "THANH NIÊN / VOH",
            "title": "Trương Vinh Hiển và Ngọc Nhi giành HCV đôi nam nữ Pickleball",
            "digest_line": "Trương Vinh Hiển và Ngọc Nhi ngược dòng hạ Lý Hoàng Nam và Phương Anh, giành vàng đôi nam nữ Pickleball.",
        },
        {
            "id": 22,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "news_source": "THANH NIÊN / UMB",
            "title": "Cơ thủ Nguyễn Đình Quốc tung sê-ri 17 điểm tại World Cup Ai Cập",
            "digest_line": "Tại World Cup billiards Ai Cập, cơ thủ Nguyễn Đình Quốc bùng nổ sê-ri 17 điểm cao nhất giải để đi tiếp.",
        },
        {
            "id": 23,
            "region": "Việt Nam",
            "voice_preset": "secondary",
            "voice_gender": "Nữ",
            "news_source": "VNEXPRESS / ISSF",
            "title": "Xạ thủ Trịnh Thu Vinh xếp hạng 7 chung kết ISSF World Cup Final 2026",
            "digest_line": "Xạ thủ Trịnh Thu Vinh khép lại kỳ World Cup Final đầu tiên ở hạng 7 nội dung 25 mét súng ngắn nữ.",
        },
    ],
}

# Tự động nạp 2–5 ảnh HD không trùng MD5 cho từng tin chính (01–23)
for _it in DIGEST_SPECS["items"]:
    if not _it.get("is_intro"):
        lead_img, extras = collect_unique_scene_images(int(_it["id"]), max_images=5)
        _it["image_file"] = lead_img
        _it["extra_images"] = extras


def validate_specs(cfg: dict) -> None:
    items = cfg["items"]
    intro_items = [x for x in items if x.get("is_intro")]
    news_items = [x for x in items if not x.get("is_intro")]
    assert len(intro_items) == 1, "Phải có đúng 1 item Intro (is_intro=True)"
    assert len(news_items) == 23, f"Expected 23 news items, got {len(news_items)}"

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
            total_u = 1 + len(ex_list)
            assert 2 <= total_u <= 5, f"Tin #{it['id']} phải có 2–5 ảnh, hiện có {total_u}"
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
