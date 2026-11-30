#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
core/prepare_weekly_30_11.py — Tuyển Chọn Kho Ảnh HD & Sinh Kịch Bản Bản Tin Tuần Weekly-30.11.2026
==================================================================================================
Tái sử dụng kho ảnh HD đã qua kiểm duyệt từ 7 bản tin ngày (23.11 – 30.11.2026) kết hợp
kho ảnh bổ sung `extra_images/` cho loạt trận bù tối 28/11 (Real Madrid 1-2 Alavés, Man Utd 0-4 Brentford,
HAGL 4-2 Công an TP.HCM, Hà Nội FC 2-1 Hồng Lĩnh Hà Tĩnh).
Áp dụng:
  - `intro_bridge.ensure_intro_bridge()`: bảo đảm câu dẫn liên kết & khoảng nghỉ 0.75s sau Intro.
  - Chống trùng lặp perceptual hash (ahash + dhash + center_crop_ahash) tuyệt đối trong từng cảnh.
  - Render đủ 3 Thumbnail 16:9 khác biệt 100% so với các ngày 23–30/11 qua `build_thumbnails_09_11.render_thumbnails`.
"""

from __future__ import annotations

import os
import sys

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

import json
import shutil
from pathlib import Path
from typing import Any, Dict, List, Tuple

from PIL import Image, ImageOps

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(_HERE)
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

from diemdoc.image_curator import compute_dhash
from diemdoc.intro_bridge import ensure_intro_bridge
from diemdoc.log import banner, ok, step, warn
from build_thumbnails_09_11 import render_thumbnails
import prepare_weekly_23_11 as p23
from weekly_30_11_data import INTRO_DATA, WEEKLY_ITEMS

ROOT = Path(_ROOT)
DAY_STR = "Weekly-30.11.2026"
OUT_DIR = ROOT / "outputs" / DAY_STR
IMG_DIR = OUT_DIR / "images"
QA_DIR = OUT_DIR / "qa"
EXTRA_DIR = OUT_DIR / "extra_images"

SOURCE_DAYS = [
    "23.11.2026",
    "24.11.2026",
    "25.11.2026",
    "26.11.2026",
    "27.11.2026",
    "28.11.2026",
    "30.11.2026",
]

EXTRA_BUCKET_PREFIXES = {
    1: ("cahcm_hagl_", "TUỔI TRẺ / THỂ THAO VN", "Hoàng Anh Gia Lai thắng ngược Công an TP.HCM 4-2 tại V-League vòng 9"),
    2: ("hanoi_hatinh_", "VIETNAM.VN / VFF", "Hà Nội FC thắng ngược Hồng Lĩnh Hà Tĩnh 2-1 nhờ cú đúp Hồ Thanh Minh"),
    3: ("mu_brentford_", "REUTERS / GETTY IMAGES", "Manchester United thua thảm Brentford 0-4 ngay tại Old Trafford tối 28/11"),
    4: ("real_alaves_", "AFP / MARCA / REAL MADRID", "Real Madrid thua sốc Deportivo Alavés 1-2 và thẻ đỏ của Jude Bellingham"),
}


def _collect_wanted_keys() -> set[Tuple[str, int]]:
    keys: set[Tuple[str, int]] = set()
    for refs in INTRO_DATA.get("segment_sources", []):
        keys.update(refs)
    for it in WEEKLY_ITEMS:
        keys.update(it.get("source_refs", []))
        for refs in it.get("sentence_refs", {}).values():
            keys.update(refs)
    return keys


def _load_one_image_entry(args: Tuple[str, int, Path, str, str, str]) -> Tuple[Tuple[str, int], Dict[str, Any]] | None:
    day, src_sc, fp, fn, cr, desc = args
    try:
        with Image.open(fp) as im:
            im_rgb = ImageOps.exif_transpose(im).convert("RGB")
            w, h = im_rgb.size
            ratio = w / max(1, h)
            if w < 800 or h < 450 or ratio < 1.18:
                return None
            ah = p23._ahash(im_rgb)
            cah = p23._center_crop_ahash(im_rgb)
            dh = compute_dhash(im_rgb)
        return ((day, src_sc), {
            "src_day": day,
            "src_scene": src_sc,
            "src_file": fp,
            "src_name": fn,
            "w": w,
            "h": h,
            "ratio": ratio,
            "ahash": ah,
            "cahash": cah,
            "dhash": dh,
            "credit": cr,
            "description": desc,
            "score": w * h,
        })
    except Exception:
        return None


def load_weekly_source_pools() -> Dict[Tuple[str, int], List[Dict[str, Any]]]:
    """Nạp ảnh đã kiểm duyệt từ 7 ngày (23–30.11) + kho extra_images (28/11) theo danh sách cụm cần dùng."""
    from concurrent.futures import ThreadPoolExecutor

    pools: Dict[Tuple[str, int], List[Dict[str, Any]]] = {}
    wanted_keys = _collect_wanted_keys()
    jobs: List[Tuple[str, int, Path, str, str, str]] = []

    for day in SOURCE_DAYS:
        day_dir = ROOT / "outputs" / day
        plan_path = day_dir / "image_plan.json"
        if not plan_path.exists():
            warn(f"Không tìm thấy {plan_path}, bỏ qua.")
            continue
        plan = json.loads(plan_path.read_text(encoding="utf-8"))
        credits_path = day_dir / "image_credits.json"
        credits = json.loads(credits_path.read_text(encoding="utf-8")) if credits_path.exists() else {}

        for rec in plan.get("records", []):
            src_sc = int(rec.get("scene_id", 0))
            if src_sc <= 0 or (day, src_sc) not in wanted_keys:
                continue
            fn = rec.get("file_name", "")
            fp = day_dir / "images" / fn
            if not fp.exists():
                continue
            cr = (rec.get("credit") or credits.get(fn) or "NGUỒN TỔNG HỢP").strip()
            desc = (rec.get("description") or "").strip()
            jobs.append((day, src_sc, fp, fn, cr, desc))

    # Nạp ảnh bổ sung ngày 28/11 từ outputs/Weekly-30.11.2026/extra_images/
    meta_p = EXTRA_DIR / "meta.json"
    meta = json.loads(meta_p.read_text(encoding="utf-8")) if meta_p.exists() else {}
    for bucket_id, (prefix, default_credit, default_desc) in EXTRA_BUCKET_PREFIXES.items():
        for fn in sorted(os.listdir(EXTRA_DIR)):
            if not fn.startswith(prefix) or not fn.lower().endswith((".jpg", ".jpeg", ".png")):
                continue
            fp = EXTRA_DIR / fn
            info = meta.get(fn, {})
            src_lbl = (info.get("source") or default_credit).strip().upper()
            desc = (info.get("title") or default_desc).strip()
            jobs.append(("EXTRA", bucket_id, fp, fn, src_lbl, desc))

    step(f"Đang nạp song song {len(jobs)} ảnh ứng viên từ {len(wanted_keys)} cụm nguồn...")
    with ThreadPoolExecutor(max_workers=12) as pool_ex:
        for res in pool_ex.map(_load_one_image_entry, jobs):
            if res is not None:
                key, item = res
                pools.setdefault(key, []).append(item)

    return pools


def _build_unique_picks(
    cands: List[Dict[str, Any]],
    picked_in_scene: List[Dict[str, Any]],
    quota: int,
) -> List[Dict[str, Any]]:
    picks = p23._pick_distinct(cands, picked_in_scene, quota, allow_relaxed=True)
    return picks


def write_and_render_thumbnails() -> None:
    """Sao chép ảnh bìa riêng (tên Cover_*, tránh bị bộ lọc thumb_ loại) và render 3 Thumbnail 16:9."""
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copy2(EXTRA_DIR / "real_alaves_7.jpg", IMG_DIR / "Cover_Real_Alaves.jpg")
    shutil.copy2(EXTRA_DIR / "mu_brentford_3.jpg", IMG_DIR / "Cover_MU_Brentford.jpg")
    shutil.copy2(ROOT / "outputs" / "30.11.2026" / "images" / "Tin_17_1.jpg", IMG_DIR / "Cover_F1_Antonelli.jpg")
    shutil.copy2(ROOT / "outputs" / "30.11.2026" / "images" / "Tin_18_1.jpg", IMG_DIR / "Cover_Italy_DavisCup.jpg")
    shutil.copy2(ROOT / "outputs" / "30.11.2026" / "images" / "Tin_21_6.jpg", IMG_DIR / "Cover_Fury_Joshua.jpg")
    shutil.copy2(EXTRA_DIR / "cahcm_hagl_1.jpg", IMG_DIR / "Cover_HAGL_CAHCM.jpg")

    thumbnails_plan = [
        {
            "suffix": "A",
            "style": "cyber_split",
            "badge": "ĐIỂM ĐỌC TUẦN • 30.11",
            "kicker": "TỔNG HỢP 23–29/11/2026",
            "headline": '<span class="hl-cyan">ĐỊA CHẤN TUẦN QUA</span><br><span class="hl-white">REAL GỤC NGÃ 1-2</span><br><span class="hl-yellow">MAN UTD THUA 0-4!</span>',
            "subtitle": "Bellingham thẻ đỏ • Brentford hạ MU 4-0 • TP.HCM chạm mốc 120 HCV Đại hội",
            "footer_tag": "TỔNG HỢP TUẦN",
            "tag_b": "TUẦN 23–29/11",
            "image_file": f"outputs/{DAY_STR}/images/Cover_Real_Alaves.jpg",
            "obj_pos": "center 18%",
            "hero_size": "82",
            "filter": "contrast(1.06) saturate(1.10)",
        },
        {
            "suffix": "B",
            "style": "magazine_bento",
            "badge": "TỔNG HỢP TUẦN 23–29/11",
            "kicker": "NGOẠI HẠNG ANH • F1 QATAR • DAVIS CUP",
            "headline": '<span class="hl-yellow">MU THUA BRENTFORD 0-4</span><br><span class="hl-white">F1 QATAR • DAVIS CUP</span>',
            "line1": "MU THUA BRENTFORD 0-4",
            "line2": "F1 QATAR • DAVIS CUP",
            "subtitle": "Antonelli thắng áp đảo Qatar GP • Italy vô địch Davis Cup 4 năm liên tiếp",
            "footer_tag": "ĐIỂM ĐỌC TUẦN",
            "tag_b": "23–29/11/2026",
            "image_file": f"outputs/{DAY_STR}/images/Cover_MU_Brentford.jpg",
            "cards": [
                {"file": f"outputs/{DAY_STR}/images/Cover_MU_Brentford.jpg", "tag": "MU THUA BRENTFORD 0-4", "pos": "center 20%"},
                {"file": f"outputs/{DAY_STR}/images/Cover_F1_Antonelli.jpg", "tag": "ANTONELLI THẮNG F1 QATAR", "pos": "center 20%"},
                {"file": f"outputs/{DAY_STR}/images/Cover_Italy_DavisCup.jpg", "tag": "ITALY VÔ ĐỊCH DAVIS CUP", "pos": "center 20%"},
            ],
            "obj_pos": "center 20%",
            "filter": "contrast(1.06) saturate(1.10)",
        },
        {
            "suffix": "C",
            "style": "clash_diagonal",
            "badge": "SIÊU SỰ KIỆN TUẦN 23–29/11",
            "kicker": "QUYỀN ANH 200 TRIỆU USD • V-LEAGUE",
            "headline": '<span class="hl-red">FURY ĐẤU JOSHUA 200M</span><br><span class="hl-yellow">HAGL NGƯỢC DÒNG 4-2</span>',
            "line1": "FURY ĐẤU JOSHUA 200M",
            "line2": "HAGL NGƯỢC DÒNG 4-2",
            "subtitle": "Chốt lịch đại chiến Fury gặp Joshua ngày 11/12 • HAGL hạ Công an TP.HCM",
            "footer_tag": "TỔNG HỢP TUẦN",
            "tag_b": "23–29/11/2026",
            "image_file": f"outputs/{DAY_STR}/images/Cover_Fury_Joshua.jpg",
            "right_image": f"outputs/{DAY_STR}/images/Cover_HAGL_CAHCM.jpg",
            "left_pos": "center 18%",
            "right_pos": "center 18%",
            "obj_pos": "center 18%",
            "filter": "contrast(1.06) saturate(1.08)",
        },
    ]

    (OUT_DIR / "thumbnails_plan.json").write_text(json.dumps(thumbnails_plan, ensure_ascii=False, indent=2), encoding="utf-8")
    render_thumbnails(DAY_STR)
    thumb_a = OUT_DIR / "thumbnail_A.jpg"
    if thumb_a.exists():
        shutil.copy2(thumb_a, OUT_DIR / "thumbnail.jpg")


def main() -> None:
    if "--thumbs-only" in sys.argv:
        write_and_render_thumbnails()
        return

    banner(f"CHUẨN BỊ KỊCH BẢN & KHO ẢNH TUẦN — {DAY_STR}")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    QA_DIR.mkdir(parents=True, exist_ok=True)

    # Dùng chung đường dẫn IMG_DIR để gọi hàm vẽ contact sheet của p23
    p23.DAY_STR = DAY_STR
    p23.OUT_DIR = OUT_DIR
    p23.IMG_DIR = IMG_DIR
    p23.QA_DIR = QA_DIR

    for old_f in IMG_DIR.glob("*.jpg"):
        old_f.unlink()

    step("Đang nạp kho ảnh HD từ 7 bản tin ngày (23–30.11.2026) + extra_images (28/11)...")
    pools = load_weekly_source_pools()
    total_avail = sum(len(v) for v in pools.values())
    ok(f"Đã nạp {total_avail} ảnh HD sạch từ {len(pools)} cụm nguồn.")

    all_records: List[Dict[str, Any]] = []
    image_credits: Dict[str, str] = {}
    overview_items: List[Dict[str, Any]] = []

    # --------------------------------------------------------------------------
    # 1. XỬ LÝ INTRO (SCENE 00 — 16 ẢNH ĐA DIỆN + CÂU DẪN & KHOẢNG NGHỈ 0.75S)
    # --------------------------------------------------------------------------
    step("Xử lý Intro 00 (4 đoạn song giọng x 4 ảnh = 16 ảnh)...")
    intro_picked: List[Dict[str, Any]] = []
    intro_records: List[Dict[str, Any]] = []
    intro_slot_idx = 1
    for seg_idx, refs in enumerate(INTRO_DATA["segment_sources"], 1):
        cands = p23._gather_interleaved_candidates(refs, pools)
        picked = p23._pick_distinct(cands, intro_picked, 4, allow_relaxed=True)
        for p in picked:
            dest_name = f"Tin_00_{intro_slot_idx}.jpg"
            shutil.copy2(p["src_file"], IMG_DIR / dest_name)
            rec = {
                "scene_id": 0,
                "type": "sentence",
                "index": seg_idx,
                "sentence_idx": seg_idx,
                "file_name": dest_name,
                "dimensions": f"{p['w']}x{p['h']} r={p['ratio']:.2f}",
                "credit": p["credit"],
                "description": p["description"] or f"Điểm nhấn tuần 23–29/11 — đoạn {seg_idx}",
            }
            intro_records.append(rec)
            all_records.append(rec)
            image_credits[dest_name] = p["credit"]
            intro_slot_idx += 1

    intro_summary = " ".join(s["text"] for s in INTRO_DATA["voice_segments"])
    intro_json: Dict[str, Any] = {
        "id": 0,
        "art_id": "art_00",
        "group": INTRO_DATA["group"],
        "title": INTRO_DATA["title"],
        "summary": intro_summary,
        "total_images": len(intro_records),
        "hide_date_chip": False,
        "source": INTRO_DATA["source"],
        "news_source": INTRO_DATA["news_source"],
        "credit": " • ".join(dict.fromkeys(r["credit"] for r in intro_records[:4]))[:60],
        "voice": "Song giọng Nữ & Nam",
        "voice_gender": "mixed",
        "voice_preset": "mixed",
        "audio_path": str(OUT_DIR / "audio" / "audio_intro.wav"),
        "audio_title": "",
        "image_path": str(IMG_DIR / "Tin_00_1.jpg"),
        "hide_title": True,
        "post_pause_sec": INTRO_DATA.get("post_pause_sec", 0.75),
        "voice_segments": INTRO_DATA["voice_segments"],
        "stat_badges": {},
    }
    ensure_intro_bridge(intro_json)

    for k, rec in enumerate(intro_records, 1):
        intro_json[f"image_{k}"] = str(IMG_DIR / rec["file_name"])

    p23.render_contact_sheet(
        0,
        INTRO_DATA["title"],
        INTRO_DATA["news_source"],
        "Song giọng Nữ & Nam",
        intro_records,
        QA_DIR / "contact_scene_00_intro.jpg",
    )
    overview_items.append({
        "scene_id": 0,
        "count": len(intro_records),
        "lead_file": intro_records[0]["file_name"],
        "credit": intro_records[0]["credit"],
        "title": "INTRO TỔNG HỢP TUẦN 23–29.11.2026",
    })

    # --------------------------------------------------------------------------
    # 2. XỬ LÝ 21 CHUYÊN ĐỀ TUẦN (01..21)
    # --------------------------------------------------------------------------
    step("Xử lý 21 chuyên đề tuần (ánh xạ sentence_refs & lọc trùng perceptual hash)...")
    thethao_items: List[Dict[str, Any]] = []

    for item in WEEKLY_ITEMS:
        sc_id = int(item["id"])
        sents = p23._split_sentences(item["summary"])
        n_sents = len(sents)
        all_pool_cands = p23._gather_interleaved_candidates(item["source_refs"], pools)
        picked_in_scene: List[Dict[str, Any]] = []

        quotas = [2] + [2] * n_sents  # 12 ảnh/cảnh (hoặc ít hơn nếu kho nguồn giới hạn)

        scene_records: List[Dict[str, Any]] = []
        img_counter = 1

        # Slot Title (index=0)
        title_picks = _build_unique_picks(all_pool_cands, picked_in_scene, quotas[0])
        for p in title_picks:
            dest_name = f"Tin_{sc_id:02d}_{img_counter}.jpg"
            shutil.copy2(p["src_file"], IMG_DIR / dest_name)
            rec = {
                "scene_id": sc_id,
                "type": "title",
                "index": 0,
                "sentence_idx": 0,
                "file_name": dest_name,
                "dimensions": f"{p['w']}x{p['h']} r={p['ratio']:.2f}",
                "credit": p["credit"],
                "description": p["description"] or item["title"],
            }
            scene_records.append(rec)
            all_records.append(rec)
            image_credits[dest_name] = p["credit"]
            img_counter += 1

        # Slots cho từng câu 1..N
        sent_refs_map: Dict[int, List[Tuple[str, int]]] = item.get("sentence_refs", {})
        for s_idx in range(1, n_sents + 1):
            q = quotas[s_idx]
            specific_refs = sent_refs_map.get(s_idx) or item["source_refs"]
            spec_cands = p23._gather_interleaved_candidates(specific_refs, pools)
            s_picks = _build_unique_picks(spec_cands, picked_in_scene, q)
            if len(s_picks) < q:
                extra = _build_unique_picks(all_pool_cands, picked_in_scene, q - len(s_picks))
                s_picks.extend(extra)
            for p in s_picks:
                dest_name = f"Tin_{sc_id:02d}_{img_counter}.jpg"
                shutil.copy2(p["src_file"], IMG_DIR / dest_name)
                rec = {
                    "scene_id": sc_id,
                    "type": "sentence",
                    "index": s_idx,
                    "sentence_idx": s_idx,
                    "file_name": dest_name,
                    "dimensions": f"{p['w']}x{p['h']} r={p['ratio']:.2f}",
                    "credit": p["credit"],
                    "description": p["description"] or sents[s_idx - 1][:90],
                }
                scene_records.append(rec)
                all_records.append(rec)
                image_credits[dest_name] = p["credit"]
                img_counter += 1

        # Luân phiên Nam/Nữ cho 01..20; Mục 21 dùng secondary (Ngọc Huyền) theo chuẩn mục Tin khác
        if sc_id == 21:
            voice_preset = "secondary"
        else:
            voice_preset = "primary" if (sc_id % 2 == 1) else "secondary"

        voice_name = "Minh Quân Pro" if voice_preset == "primary" else "Ngọc Huyền"
        voice_gender = "male" if voice_preset == "primary" else "female"

        row: Dict[str, Any] = {
            "id": sc_id,
            "art_id": f"art_{sc_id:02d}",
            "group": item["group"],
            "title": item["title"],
            "summary": item["summary"],
            "total_images": len(scene_records),
            "hide_date_chip": False,
            "source": item["source"],
            "news_source": item["news_source"],
            "credit": " / ".join(dict.fromkeys(r["credit"] for r in scene_records[:3]))[:50],
            "voice": voice_name,
            "voice_gender": voice_gender,
            "voice_preset": voice_preset,
            "audio_path": str(OUT_DIR / "audio" / f"audio_{sc_id:02d}.wav"),
            "audio_title": str(OUT_DIR / "audio-title" / f"audio_title_{sc_id:02d}.wav"),
            "image_path": str(IMG_DIR / scene_records[0]["file_name"]),
            "stat_badges": item.get("stat_badges", {}),
        }
        for k, rec in enumerate(scene_records, 1):
            row[f"image_{k}"] = str(IMG_DIR / rec["file_name"])
        thethao_items.append(row)

        p23.render_contact_sheet(
            sc_id,
            item["title"],
            item["news_source"],
            voice_name,
            scene_records,
            QA_DIR / f"contact_scene_{sc_id:02d}.jpg",
        )
        overview_items.append({
            "scene_id": sc_id,
            "count": len(scene_records),
            "lead_file": scene_records[0]["file_name"],
            "credit": scene_records[0]["credit"],
            "title": item["title"],
        })

    p23.render_overview_sheet(overview_items, len(all_records), QA_DIR / "contact_overview.jpg")

    # --------------------------------------------------------------------------
    # 3. SAO CHÉP ẢNH BÌA RIÊNG & GHI THUMBNAILS PLAN (KHÁC BIỆT 100% CÁC NGÀY TRONG TUẦN)
    # --------------------------------------------------------------------------
    (OUT_DIR / "intro_hook.json").write_text(json.dumps(intro_json, ensure_ascii=False, indent=2), encoding="utf-8")
    (OUT_DIR / "thethao.json").write_text(json.dumps(thethao_items, ensure_ascii=False, indent=2), encoding="utf-8")
    (OUT_DIR / "image_plan.json").write_text(
        json.dumps({"total_slots": len(all_records), "records": all_records}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    (OUT_DIR / "image_credits.json").write_text(json.dumps(image_credits, ensure_ascii=False, indent=2), encoding="utf-8")

    # Xuất script dạng .txt dễ kiểm tra
    txt_lines = [f"BẢN TIN TỔNG HỢP THỂ THAO TUẦN — {DAY_STR}", "=" * 72, ""]
    txt_lines.append(f"[00] INTRO (pause={intro_json.get('post_pause_sec')}s): {intro_json['summary']}\n")
    sent_lines = [f"KỊCH BẢN TỪNG CÂU — {DAY_STR}", "=" * 72, ""]
    for idx_s, seg in enumerate(INTRO_DATA["voice_segments"], 1):
        sent_lines.append(f"[00.S{idx_s}] {seg['text']}")
    sent_lines.append("")

    for it in thethao_items:
        txt_lines.append(f"[{it['id']:02d}] ({it['group']}) {it['title']}")
        txt_lines.append(f"    Nguồn: {it['source']}")
        txt_lines.append(f"    {it['summary']}\n")
        sent_lines.append(f"[{it['id']:02d}] {it['title']}")
        for si, s in enumerate(p23._split_sentences(it["summary"]), 1):
            sent_lines.append(f"  S{si}: {s}")
        sent_lines.append("")

    (OUT_DIR / "thethao.txt").write_text("\n".join(txt_lines), encoding="utf-8")
    (OUT_DIR / "kich_ban_tung_cau.txt").write_text("\n".join(sent_lines), encoding="utf-8")

    write_and_render_thumbnails()

    ok(f"Hoàn tất {len(thethao_items)} chuyên đề + Intro 00 = {len(all_records)} ảnh HD + 3 Thumbnail tại {OUT_DIR}")


if __name__ == "__main__":
    main()
