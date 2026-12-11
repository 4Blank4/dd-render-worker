# -*- coding: utf-8 -*-
"""
prepare_digest_11_12.py — Sinh cấu hình `outputs/11.12.2026/shorts/digest_specs.json`
cho Video Short Tin Nhanh 26 Tin (9:16, < 180s) ngày 11.12.2026:
  - Tích hợp `ai_router` (`Groq -> Mistral -> Cloudflare -> OpenRouter -> Gemini`) rút gọn
    26 tin chính từ `outputs/11.12.2026/thethao.json` theo đúng chuẩn nhịp đọc ViTTS.
  - Cụm tin Thế giới lên ĐẦU (16 tin, giọng Nam `primary`), Việt Nam & Khu vực theo SAU (10 tin, giọng Nữ `secondary`).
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

from diemdoc import ai_router  # noqa: E402
from diemdoc.tts_text import prepare  # noqa: E402
from qa_precheck import BAD_THOUSANDS_RE, BANNED_PUBLIC_RE  # noqa: E402

DAY_STR = "11.12.2026"
DAY_DIR = ROOT / "outputs" / DAY_STR
IMAGES_DIR = DAY_DIR / "images"
SHORTS_DIR = DAY_DIR / "shorts"
THETHAO_PATH = DAY_DIR / "thethao.json"
IMAGE_PLAN_PATH = DAY_DIR / "image_plan.json"
SPEC_PATH = SHORTS_DIR / "digest_specs.json"

SEO_TITLE = "Tin nhanh 11/12: Man Utd đấu PSG tại Hà Nội, Milan thắng 3-0 & Fury đấu Joshua"


def _clean_line(text: str) -> str:
    txt = (text or "").replace("\u2011", "-").replace("\u2010", "-").replace("°", " độ ")
    txt = re.sub(r"\s+", " ", txt).strip()
    txt = re.sub(r"(\d+)\s*%", r"\1 phần trăm", txt)
    txt = re.sub(r"Thể\s+[Cc]ông\s*[-–]\s*Viettel", "Thể Công Viettel", txt)
    txt = re.sub(r"(?<!\d\.)\b(\d{1,3})\.(\d{3})\b(?!\.\d{2,4})", r"\1\2", txt)
    if txt and txt[-1] not in ".!?":
        txt += "."
    return txt


def _load_first_images() -> Dict[int, str]:
    first_img: Dict[int, str] = {}
    if IMAGE_PLAN_PATH.exists():
        records = json.loads(IMAGE_PLAN_PATH.read_text(encoding="utf-8")).get("records", [])
        for rec in records:
            sid = int(rec.get("scene_id", -1))
            fn = str(rec.get("file_name") or "").strip()
            if sid > 0 and fn and sid not in first_img:
                first_img[sid] = fn
    return first_img


def _generate_digest_copy_with_ai(main_items: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Dùng `ai_router.generate_text_with_meta()` rút gọn 26 tin theo 4 lô (đủ full summary) + intro/SEO."""
    lines_by_id: Dict[int, str] = {}

    sys_batch = (
        "Bạn là biên tập viên Video Short Tin Nhanh (9:16) cho kênh thể thao Điểm Đọc.\n"
        "Với mỗi bản tin đầu vào, hãy tóm tắt trung thực thành ĐÚNG 1 câu tiếng Việt (14-19 từ) mượt mà, chuẩn báo chí, "
        "trả về DUY NHẤT JSON array dạng [{\"id\": 1, \"digest_line\": \"...\"}, ...].\n"
        "Quy tắc BẮT BUỘC:\n"
        "1. Đọc kỹ toàn bộ summary để giữ ĐÚNG 100% tỷ số, thắng/thua/hòa và sự kiện (tuyệt đối KHÔNG tự bịa tỷ số).\n"
        "2. Số hàng nghìn viết liền (2026, 2027, 2031), KHÔNG viết dấu chấm hàng nghìn (1.400).\n"
        "3. Giữ nguyên tên riêng quốc tế, CLB và đơn vị USD. Viết 'Thể Công Viettel' (không gạch nối).\n"
        "4. Tuyệt đối CẤM từ ngữ máy móc/hậu trường ('giọng đọc', 'khung hình', 'AI', 'TTS', 'từ 12h').\n"
        "5. Mỗi vế câu <= 22 từ, chèn dấu phẩy tự nhiên cho giọng đọc ViTTS."
    )

    for chunk_start in range(0, len(main_items), 5):
        chunk = main_items[chunk_start : chunk_start + 5]
        expected_ids = {int(it["id"]) for it in chunk}
        compact_input = [
            {
                "id": int(it["id"]),
                "title": str(it.get("title") or ""),
                "summary": str(it.get("summary") or ""),
            }
            for it in chunk
        ]
        prompt_txt = "Rút gọn chính xác 100% sự kiện và tỷ số của các tin sau:\n" + json.dumps(compact_input, ensure_ascii=False)
        last_res: Dict[str, Any] = {}
        got_all = False
        for prov_chain in (["groq"], ["cloudflare"], ["openrouter"], ["gemini"]):
            try:
                last_res = ai_router.generate_text_with_meta(
                    prompt=prompt_txt,
                    system_prompt=sys_batch,
                    providers=prov_chain,
                    temperature=0.15,
                    max_tokens=3072,
                    timeout=60,
                )
                parsed = ai_router.extract_json_block(last_res["text"])
                items_list = parsed if isinstance(parsed, list) else (parsed.get("items") if isinstance(parsed, dict) else [])
                batch_map: Dict[int, str] = {}
                for entry in items_list or []:
                    if isinstance(entry, dict) and entry.get("id") is not None and entry.get("digest_line"):
                        eid = int(entry["id"])
                        if eid in expected_ids:
                            batch_map[eid] = _clean_line(str(entry["digest_line"]))
                if len(batch_map) == len(expected_ids):
                    lines_by_id.update(batch_map)
                    got_all = True
                    print(
                        f"[ok] ai_router ({last_res.get('provider', '?')} | {last_res.get('model', '?')}) "
                        f"lô {chunk_start + 1}..{chunk_start + len(chunk)}: {len(batch_map)} câu.",
                        flush=True,
                    )
                    break
                print(f"[warn] Lô {chunk_start + 1} thiếu item ({len(batch_map)}/{len(expected_ids)}), đổi provider...", flush=True)
            except Exception as exc:
                print(f"[warn] Thử lại lô {chunk_start + 1} ({str(exc)[:90]})", flush=True)
                continue
        if not got_all:
            raise RuntimeError(f"Không trích xuất đủ {len(expected_ids)} câu cho lô {chunk_start + 1}..{chunk_start + len(chunk)}")

    # Sinh intro_line + description + fb_hook + tiktok_caption
    titles_compact = [f"{int(it['id']):02d}. {it.get('title', '')}" for it in main_items]
    sys_meta = (
        "Bạn là biên tập viên SEO Video Short Tin Nhanh (9:16) Điểm Đọc. "
        "Trả về DUY NHẤT JSON object với đúng 4 khóa:\n"
        '{"intro_line": "<1 câu mở đầu tiếng Việt 15-19 từ, bắt đầu bằng Điểm Đọc tin nhanh 11 tháng 12 và gợi tò mò Man Utd sang Hà Nội, AC Milan, Fury đấu Joshua>", '
        '"description": ["<đoạn 1 tóm tắt tin Quốc tế 01-16>", "<đoạn 2 tóm tắt tin Việt Nam 17-26>"], '
        '"fb_hook": "<1 dòng in hoa thu hút cho Facebook Reels>", '
        '"tiktok_caption": "<1-2 câu tóm tắt chuẩn SEO TikTok>"}.\n'
        "Số hàng nghìn viết liền (2026, 2027), không dùng từ ngữ máy móc/hậu trường."
    )
    meta_obj: Dict[str, Any] = {}
    for prov_chain in (["groq"], ["cloudflare"], ["openrouter", "gemini"]):
        try:
            meta_res = ai_router.generate_text_with_meta(
                prompt="Ngày 11/12/2026. Tiêu đề 26 tin:\n" + "\n".join(titles_compact),
                system_prompt=sys_meta,
                providers=prov_chain,
                temperature=0.25,
                max_tokens=2048,
                timeout=60,
            )
            cand = ai_router.extract_json_block(meta_res["text"])
            if isinstance(cand, dict) and cand.get("intro_line"):
                meta_obj = cand
                print(f"[ok] ai_router SEO/Intro ({meta_res['provider']} | {meta_res['model']}).", flush=True)
                break
        except Exception as exc:
            print(f"[warn] Thử lại SEO/Intro ({str(exc)[:90]})", flush=True)
            continue
    meta_obj["items"] = [{"id": k, "digest_line": v} for k, v in sorted(lines_by_id.items())]
    return meta_obj


def _tighten_lines_if_needed(lines_by_id: Dict[int, str], max_words: int = 495) -> Dict[int, str]:
    """Nếu tổng số từ hơi cao (> max_words), gọi ai_router rút gọn các câu dài nhất xuống <= 17 từ."""
    total_w = sum(len(v.split()) for v in lines_by_id.values())
    if total_w <= max_words:
        return lines_by_id

    long_ids = [k for k, v in lines_by_id.items() if len(v.split()) > 17]
    if not long_ids:
        long_ids = sorted(lines_by_id, key=lambda k: len(lines_by_id[k].split()), reverse=True)[:12]

    payload = [{"id": k, "digest_line": lines_by_id[k]} for k in long_ids]
    sys_prompt = (
        "Rút gọn mỗi câu trong JSON array sau xuống ĐÚNG 12-16 từ tiếng Việt tự nhiên, giữ nguyên tên riêng và tỷ số chính, "
        "KHÔNG viết dấu chấm hàng nghìn, trả về DUY NHẤT JSON array [{\"id\": <int>, \"digest_line\": \"...\"}]."
    )
    res = ai_router.generate_text_with_meta(
        prompt=json.dumps(payload, ensure_ascii=False),
        system_prompt=sys_prompt,
        temperature=0.15,
        max_tokens=2048,
        timeout=45,
    )
    parsed = ai_router.extract_json_block(res["text"])
    if isinstance(parsed, list):
        for it in parsed:
            if isinstance(it, dict) and it.get("id") is not None and it.get("digest_line"):
                lines_by_id[int(it["id"])] = _clean_line(str(it["digest_line"]))
    return lines_by_id


def build_specs() -> Dict[str, Any]:
    raw_items = json.loads(THETHAO_PATH.read_text(encoding="utf-8"))
    main_items = [it for it in raw_items if 1 <= int(it.get("id", 0)) <= 26]
    assert len(main_items) == 26, f"Kỳ vọng 26 tin chính (1..26), tìm thấy {len(main_items)}"
    first_images = _load_first_images()

    ai_data = _generate_digest_copy_with_ai(main_items)
    ai_map: Dict[int, str] = {}
    for entry in ai_data.get("items") or []:
        if isinstance(entry, dict) and entry.get("id") is not None and entry.get("digest_line"):
            ai_map[int(entry["id"])] = _clean_line(str(entry["digest_line"]))

    for it in main_items:
        sid = int(it["id"])
        if sid not in ai_map or not ai_map[sid]:
            ai_map[sid] = _clean_line(str(it.get("title") or ""))

    ai_map = _tighten_lines_if_needed(ai_map, max_words=495)
    intro_line = _clean_line(
        str(ai_data.get("intro_line") or "Điểm Đọc tin nhanh 11 tháng 12, Man Utd sang Hà Nội, AC Milan đại thắng cùng nhiều kỷ lục mới.")
    )

    items_out: List[Dict[str, Any]] = [
        {
            "id": 0,
            "is_intro": True,
            "pill_label": "MỞ ĐẦU • 11.12",
            "hud_kicker": "ĐIỂM ĐỌC THỂ THAO",
            "hud_title": "26 TIÊU ĐIỂM THỂ THAO 11.12",
            "region": "Tổng hợp",
            "voice_preset": "primary",
            "voice_gender": "Nam",
            "image_file": first_images.get(18, "Tin_18_1.jpg"),
            "extra_images": [first_images.get(1, "Tin_01_1.jpg"), first_images.get(12, "Tin_12_1.jpg")],
            "post_pause_sec": 0.75,
            "news_source": "THE GUARDIAN / THANH NIÊN",
            "title": "Mở đầu & Điểm nhấn thể thao 11.12.2026",
            "digest_line": intro_line,
        }
    ]

    for it in main_items:
        sid = int(it["id"])
        is_world = sid <= 16
        src = str(it.get("news_source") or it.get("source") or "ĐIỂM ĐỌC").strip().upper()
        # Chỉ lấy tối đa 2 nguồn đầu cho lower-third gọn gàng
        src_parts = [s.strip() for s in src.split("/") if s.strip()][:2]
        items_out.append({
            "id": sid,
            "region": "Quốc tế" if is_world else "Việt Nam",
            "voice_preset": "primary" if is_world else "secondary",
            "voice_gender": "Nam" if is_world else "Nữ",
            "news_source": " / ".join(src_parts) if src_parts else "ĐIỂM ĐỌC",
            "title": _clean_line(str(it.get("title") or "")).rstrip("."),
            "digest_line": ai_map[sid],
            "image_file": first_images.get(sid, f"Tin_{sid:02d}_1.jpg"),
        })

    desc_list = [str(d).strip() for d in (ai_data.get("description") or []) if str(d).strip()]
    if len(desc_list) < 2:
        desc_list = [
            "Điểm đọc nhanh 26 tin tức thể thao nóng nhất ngày 11/12/2026: AC Milan thắng đậm Sunderland 3-0, Juventus thắng 5-1 độc chiếm ngôi đầu Europa League, Tyson Fury từ chối bắt tay Anthony Joshua trước đại chiến Cardiff, Javokhir Sindarov trở thành Vua cờ thứ 19 thế giới.",
            "Cùng loạt tin nóng Việt Nam và khu vực: Man Utd đồng ý sang Việt Nam du đấu hè 2027 dự kiến gặp PSG tại Hà Nội, Malaysia nhận thông báo mới từ CAS vụ xử thua tuyển Việt Nam 0-3, Công an Hà Nội thoát thua Svay Rieng, TP.HCM chạm mốc 196 HCV Đại hội 2026, Lê Quang Liêm giành cú đúp HCV và tuyển cờ tướng Việt Nam vô địch trên đất Trung Quốc.",
        ]

    fb_hook = str(ai_data.get("fb_hook") or "").strip() or (
        "🔥 26 TIN THỂ THAO NÓNG NHẤT 11/12: MAN UTD ĐẤU PSG TẠI HÀ NỘI, AC MILAN THẮNG 3-0 & FURY ĐẤU JOSHUA"
    )
    tiktok_cap = str(ai_data.get("tiktok_caption") or "").strip() or (
        "Điểm nhanh 26 tin thể thao nóng nhất 11/12: Man Utd hẹn đấu PSG tại Hà Nội hè 2027, AC Milan thắng 3-0, Tyson Fury không bắt tay Anthony Joshua và TP.HCM chạm mốc 196 HCV Đại hội."
    )

    return {
        "day": DAY_STR,
        "title": "TIN NHANH THỂ THAO 11.12",
        "hide_date_chip": False,
        "out_video_name": "Short_Tin_Nhanh_26_Tin.mp4",
        "gap_ms": 200,
        "intro_gap_ms": 750,
        "seo_title": SEO_TITLE,
        "description": desc_list,
        "fb_hook": fb_hook,
        "tiktok_caption": tiktok_cap,
        "sources_line": "📰 Nguồn tin: BBC Sport, The Guardian, Sky Sports, UEFA, Thanh Niên, Tuổi Trẻ, VnExpress, Dân Trí.",
        "hashtags": [
            "#Shorts",
            "#TinNhanh",
            "#DiemDoc",
            "#DiemDocTheThao",
            "#ManUtd",
            "#PSG",
            "#ACMilan",
            "#TysonFury",
            "#AnthonyJoshua",
            "#DaiHoiTheThaoToanQuoc2026",
            "#LeQuangLiem",
            "#TranQuyetChien",
        ],
        "thumb": {
            "style": "cyber_split",
            "image": first_images.get(18, "Tin_18_1.jpg"),
            "cards": [
                {"file": first_images.get(18, "Tin_18_1.jpg"), "tag": "MAN UTD VS PSG", "pos": "50% 20%"},
                {"file": first_images.get(1, "Tin_01_1.jpg"), "tag": "MILAN 3-0", "pos": "50% 18%"},
                {"file": first_images.get(12, "Tin_12_1.jpg"), "tag": "FURY VS JOSHUA", "pos": "50% 18%"},
            ],
            "kicker": "ĐIỂM NHANH 26 TIN THỂ THAO 11.12",
            "hero_html": '<span class="hl-cyan">26 TIN NHANH!</span><br><span class="hl-white">MU ĐẤU PSG HÀ NỘI</span><br><span class="hl-yellow">MILAN THẮNG 3-0</span>',
            "line1": "MU ĐẤU PSG HÀ NỘI",
            "line2": "MILAN THẮNG 3-0",
            "subtitle": "MAN UTD DU ĐẤU 2027 • FURY BỎ BẮT TAY JOSHUA • TP.HCM 196 HCV",
            "badge": "26 TIN NHANH",
            "tag_a": "THẾ GIỚI & VN",
            "tag_b": "11.12.2026",
            "hero_size": "70",
            "obj_pos": "50% 20%",
        },
        "items": items_out,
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
        # Đối chiếu tỷ số trong digest_line với thethao.json gốc (chống LLM bịa tỷ số)
        if not it.get("is_intro"):
            raw_items_map = {
                int(r["id"]): f"{r.get('title', '')} {r.get('summary', '')}"
                for r in json.loads(THETHAO_PATH.read_text(encoding="utf-8"))
            }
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
