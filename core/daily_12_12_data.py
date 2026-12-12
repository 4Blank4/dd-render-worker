# -*- coding: utf-8 -*-
"""
daily_12_12_data.py — Dữ liệu kịch bản & kế hoạch hình ảnh bản tin 16:9 ngày 12.12.2026
Tuân thủ quy chuẩn:
  - Mở đầu (00): Shutter Trailer (intro_mode='shutter_trailer')
    & Thoại Open-Loop Hook (22–28s, Zero-Spoiler, post_pause_sec=0.75)
  - 22 bản tin chính độc lập (01–22): Thế giới & Tin nóng trước (01–12) -> Việt Nam & Khu vực sau (13–22),
    1 sự kiện / 1 vấn đề = 1 tin (Anti-Bundling), luân phiên Nam/Nữ
  - Mục 23 (CÁC TIN THỂ THAO KHÁC): Câu liên kết giọng Nam -> Giọng Nữ Ngọc Huyền điểm nhanh các tin bên lề (coverflow_3d)
  - Thị giác v2.5 chống khuôn mẫu: gắn `sentence_charts` chọn lọc cho 10 tin giàu số liệu nhất,
    12 tin còn lại giữ thuần ảnh báo chí đa tầng
"""

from __future__ import annotations

import os
import sys
from pathlib import Path
from typing import Any, Dict, List

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

ROOT = Path(__file__).resolve().parent.parent


def _url(u: str) -> tuple[str, str]:
    return ("url", u)


def _ddgs(q: str) -> tuple[str, str]:
    return ("ddgs", q)


def _slot(slot_type: str, sent_idx: int, sources: List[tuple[str, str]], credit: str, desc: str) -> Dict[str, Any]:
    return {
        "type": slot_type,
        "sentence_idx": sent_idx,
        "sources": sources,
        "credit": credit,
        "desc": desc,
    }


# ── KHO URL ẢNH BÁO CHÍ HD SẠCH ĐÃ XÁC THỰC TỪ TEMP_RAW_NEWS (12.12.2026) ──
# Thế giới
BBC_MCITY_1 = "https://ichef.bbci.co.uk/ace/standard/2560/cpsprodpb/6f7e/live/449d2720-f598-11f1-8f17-fd95af60f585.jpg"
BBC_MCITY_2 = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/3adb/live/ac030b10-f48e-11f1-95e4-7551c3b45a6e.jpg"
BBC_MCITY_3 = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/3184/live/752dbdc0-f230-11f1-9783-c7064e7ae82a.jpg"

BBC_WC_RIGHTS_1 = "https://ichef.bbci.co.uk/ace/standard/3840/cpsprodpb/3236/live/18fb9340-f5a7-11f1-87df-859f8295ad3c.jpg"
BBC_WC_RIGHTS_2 = "https://ichef.bbci.co.uk/ace/standard/3840/cpsprodpb/91b6/live/4a573810-8e3b-11f0-9cf6-cbf3e73ce2b9.jpg"

BBC_WWC_1 = "https://ichef.bbci.co.uk/ace/standard/3840/cpsprodpb/854c/live/b6bcd050-f58c-11f1-a177-cdd300155b36.jpg"
BBC_WWC_2 = "https://ichef.bbci.co.uk/ace/standard/3840/cpsprodpb/6e63/live/c8424cc0-f590-11f1-9a25-eb54c6bfc352.jpg"
BBC_WWC_3 = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/fe0e/live/e4aa7c70-f590-11f1-9a25-eb54c6bfc352.jpg"
SKY_WWC_1 = "https://e0.365dm.com/26/12/1280x720/skysports-womens-world-cup_7430927.jpg?20261211234204"
GUIM_WWC_1 = "https://i.guim.co.uk/img/media/5c17dfe63071895ef8b0a19f4ddd25b0a92e06ff/1108_0_5502_4404/master/5502.jpg?width=1400&dpr=1&s=none&crop=none"

TN_EPL_BAL = "https://images2.thanhnien.vn/528068263637045248/2026/12/11/21a-1796999687068746537477.jpg"

VNE_ONANA_1 = "https://i1-thethao.vnecdn.net/2026/12/11/Onana-9653-1796999552.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=2h0FfRC9E3ca26_Lh9WP0Q"
VNE_ONANA_2 = "https://i1-thethao.vnecdn.net/2026/12/11/Onana-1-1796998785-2427-1796999552.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=yyPIeGNFkoV7E7hbNz70dw"
VNE_ONANA_3 = "https://i1-thethao.vnecdn.net/2026/12/11/onana-vs-lammens-1796999186-3772-1796999553.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=cY6m_xtlsHG76q11uYkVmg"

VNE_VINI_1 = "https://i1-thethao.vnecdn.net/2026/12/11/AFP-20261210-bretonhernandez-a-6103-1911-1796976479.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=8Zqq44dMx9rVsSfxQCBtEQ"
VNE_VINI_2 = "https://i1-thethao.vnecdn.net/2026/12/11/AP26343772131112-4257-1796976479.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=mQ3cNqHb9uXgWjBlIyOHxg"
VNE_VINI_3 = "https://i1-thethao.vnecdn.net/2026/12/11/6b1a754d47ea8-r-d-327-688-0-17-2002-2793-1796976479.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=oLL8Y_R8oAV3sZxzN5N-Xw"
VNE_VINI_4 = "https://i1-thethao.vnecdn.net/2026/12/11/afp-bretonhernandez-a-17969766-3937-2916-1796976629.jpg?w=1200&h=675&q=100&dpr=1&fit=crop&s=0OgbUopiHX1lpoT5QdYErQ"

BBC_LLORIS_1 = "https://ichef.bbci.co.uk/ace/standard/2560/cpsprodpb/e499/live/eefdda70-f5ac-11f1-a91f-914b36730f79.jpg"

TT_WANG_1 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/12/11/wang-manyu-1-edit-1796997338626252744825.jpg"
TT_HAYATA_1 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/12/11/hinata-1-1796995233982231310036.jpg"

GUIM_MALININ_1 = "https://i.guim.co.uk/img/media/119aeefb9d51db950aaf263492fbdf42c519e6a5/0_114_3925_3140/master/3925.jpg?width=1400&dpr=1&s=none&crop=none"
GUIM_CARDIFF_1 = "https://i.guim.co.uk/img/media/64cd5f9fcdcc97df8f022dc8049535ecb840603b/0_0_5831_3888/master/5831.jpg?width=1400&dpr=1&s=none&crop=none"
GUIM_CARDIFF_2 = "https://i.guim.co.uk/img/media/d0d7a8a2a6dec27bfb7280adb9951af0c0d16277/0_0_5585_3724/master/5585.jpg?width=1400&dpr=1&s=none&crop=none"
GUIM_CARDIFF_3 = "https://i.guim.co.uk/img/media/1e13b08d886cbc654b7a3f5cee2a8465661db66e/0_0_4113_2741/master/4113.jpg?width=1400&dpr=1&s=none&crop=none"

DT_AFC_1 = "https://cdnphoto.dantri.com.vn/xwNkPFvyXEwr1wI-OdOpxRFksPE=/thumb_w/1020/2026/12/11/images-26-cropped-1796970358267.jpg"
DT_AFC_2 = "https://cdnphoto.dantri.com.vn/YacZpvTahE_3x_u_Ya7r-w2ZIeg=/thumb_w/1020/2026/12/11/images-27-1796970406496.jpg"

# Việt Nam & Khu vực
TN_TPHCM_1 = "https://images2.thanhnien.vn/528068263637045248/2026/12/12/1796646491402220557561373512408822055756137351240888e2f48e77c4e72c887ab92772669c2c5-17970350803161718201178.jpg"
TN_TPHCM_2 = "https://images2.thanhnien.vn/528068263637045248/2026/12/12/1796984173245850656502986358230385065650298635823034933e8ed88621aa65d92f2a660f2cca2-17970350803511048254938.jpg"
DT_TPHCM_1 = "https://cdnphoto.dantri.com.vn/8UQNBkj4UT0SDaHwA_KErqqZzqw=/thumb_w/1020/2026/12/11/tphcm1ht11-12-26-1797005671518.jpg"
DT_TPHCM_2 = "https://cdnphoto.dantri.com.vn/VMCbm77uGeM8aQCvtRWc-76_JN0=/thumb_w/1020/2026/12/11/tphcm3ht11-12-26-1797005672476.jpg"
TT_TPHCM_TDDC = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/12/11/dang-ngoc-xuan-thien-the-duc-dung-cu-dai-hoi-the-thao-toan-quoc-17969817646721047869493.jpg"

DT_REC_1 = "https://cdnphoto.dantri.com.vn/9LHTi2-8--Z89e3w70qykIBuMnc=/thumb_w/980/2026/12/01/camtu1quyluong1-12-26-1796113102454.jpeg"
DT_REC_2 = "https://cdnphoto.dantri.com.vn/VHpItY-VsrSZ3L-guCU5aArnPGk=/thumb_w/980/2026/11/24/anhvien3quyluong24-11-26-1795537671950.jpeg"
DT_REC_3 = "https://cdnphoto.dantri.com.vn/hYKG9PqhjPacd_eBw7R-euzgKQU=/thumb_w/980/2026/12/01/camtu2quyluong1-12-26-1796113103219.jpeg"
TT_SWIM_1 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/12/11/luong-jeremie-dinh-cong-khoa-1-17969628233941823980486.jpg"

TT_VB_NAM_1 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/12/11/cong-an-nhan-dan-bong-chuyen-dai-hoi-the-thao-toan-quoc-1-17969913720611191325321.jpeg"
TT_VB_NAM_2 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/12/11/cong-an-nhan-dan-bong-chuyen-dai-hoi-the-thao-toan-quoc-2-17969913720511430369053.jpeg"
TT_VB_NAM_3 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/12/11/cong-an-nhan-dan-bong-chuyen-dai-hoi-the-thao-toan-quoc-3-17969913720561438248983.jpeg"
DT_VB_NAM_1 = "https://cdnphoto.dantri.com.vn/GrXV8LZxvqKUCzNeA7Wk1wjLdic=/thumb_w/1020/2026/12/11/bc-catp4catp11-12-26-1796999065514.jpeg"

TN_VB_NU_1 = "https://images2.thanhnien.vn/528068263637045248/2026/12/11/tnw-20b-17969996891791289920501.jpg"
TT_VB_NU_1 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/12/11/bong-chuyen-nu-quan-doi-dai-hoi-the-thao-toan-quoc-edit-17969900075691169625571.jpg"
TT_VB_NU_2 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/12/11/bong-chuyen-nu-quan-doi-dai-hoi-the-thao-toan-quoc-2-1796983049681825343465.jpg"
TT_VB_NU_3 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/12/11/bong-chuyen-nu-quan-doi-dai-hoi-the-thao-toan-quoc-3-1796983049678343324844.jpg"

TN_PHUOCHAI_1 = "https://images2.thanhnien.vn/528068263637045248/2026/12/11/9361193231221136510655556616788359949302290153n-1796973244354314606120.jpg"
TN_PHUOCHAI_2 = "https://images2.thanhnien.vn/528068263637045248/2026/12/11/9306238441221136511375556617416842646492803298n-1796973440728604541328.jpg"
TT_PHUOCHAI_1 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/12/11/nguyen-phuoc-hai-the-duc-dung-cu-dai-hoi-the-thao-toan-quoc-1-1796969976328384744580.jpg"
TT_PHUOCHAI_2 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/12/11/nguyen-phuoc-hai-the-duc-dung-cu-dai-hoi-the-thao-toan-quoc-2-1796969976334378226066.jpg"

TN_BILLIARDS_LUC = "https://images2.thanhnien.vn/528068263637045248/2026/12/11/wccr3-3-17970178947551425328411.jpeg"
TN_BILLIARDS_LUC_2 = "https://images2.thanhnien.vn/528068263637045248/2026/12/11/wccr3-11-3-1797017894727829489688.jpeg"
TN_BILLIARDS_CHIEN = "https://images2.thanhnien.vn/528068263637045248/2026/12/11/dsc2654-2-1796998890574732179796.jpg"
TN_BILLIARDS_CHIEN_2 = "https://images2.thanhnien.vn/528068263637045248/2026/12/11/dsc8908-1796998890608805727703.jpg"

TN_KIM_1 = "https://images2.thanhnien.vn/528068263637045248/2026/12/11/tnw-20a-179699968868628376910.jpg"
TN_KIM_2 = "https://images2.thanhnien.vn/528068263637045248/2026/8/28/kim-pv-6-1787893686185212720763.jpg"
DT_KIM_1 = "https://cdnphoto.dantri.com.vn/k4Hr1Ytpl_mP6rC0DtvV48zudvY=/thumb_w/1020/2026/12/12/images-28-1797009760176.jpg"
TT_KIM_1 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2025/12/22/kim-17663824026752087856799.jpg"

TN_HNFC_1 = "https://images2.thanhnien.vn/528068263637045248/2026/12/11/the-cong-ha-noi-1-1796994916480995945882.jpg"
TN_HNFC_2 = "https://images2.thanhnien.vn/528068263637045248/2026/12/11/the-cong-ha-noi-2-17969949165172083120691.jpg"
TN_HNFC_3 = "https://images2.thanhnien.vn/528068263637045248/2026/11/28/kewell-17958828525421226718946.jpg"
TT_HNFC_1 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/12/11/17969942581138973244394868833818g1403878125800189414a8e319e44f235f25b3a52bb50982a919-17969943909411888586793.jpg"

TN_ND_1 = "https://images2.thanhnien.vn/528068263637045248/2026/12/11/nam-dinh-2-0-slna-clb-17969962639872101440145.jpg"
TN_ND_2 = "https://images2.thanhnien.vn/528068263637045248/2026/12/11/17969888115352055466824288530363592341489461183749e4256559ab49bcff304e65163a99dc6f-17969901135981805083997.jpg"
TT_ND_CAIO = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/12/11/caio-179698925600366478434.jpg"
DT_ND_1 = "https://cdnphoto.dantri.com.vn/7gtrkBK34bvpCRLswHudpz5q-6Q=/thumb_w/1020/2026/12/11/clb-nam-dinh-31-1796998812476.jpg"

TN_REF_1 = "https://images2.thanhnien.vn/528068263637045248/2026/12/11/1796974271402593757839495578737059375783949557873706830d315ff639ac0264c8bbd22bb4056-1796982328056360408187.jpg"
TN_REF_2 = "https://images2.thanhnien.vn/528068263637045248/2026/12/11/trong-tai-3996-17969832021341827063561.jpg"
TN_REF_3 = "https://images2.thanhnien.vn/528068263637045248/2026/12/11/17969830008622055466824288530363592341489461183749190661a351f0dfb26f9b36f9f4cead64-179698303554819175298.jpg"
TT_REF_BATRI = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/12/11/ba-tri-1796984041644216524264.jpg"

# Tin 23 (CÁC TIN THỂ THAO KHÁC)
GUIM_LITTLER = "https://i.guim.co.uk/img/media/612e1a22d7d04554eba2866512ebc8d362a83725/681_0_6830_5464/master/6830.jpg?width=1400&dpr=1&s=none&crop=none"
SKY_ARS_WSL = "https://e0.365dm.com/26/12/1280x720/skysports-alessia-russo_7430797.jpg?20261211203543"
SKY_BOLTON = "https://e0.365dm.com/26/12/1280x720/skysports-samuel-iling-junior_7430878.jpg?20261211215636"
SKY_NORTHAMPTON = "https://e0.365dm.com/26/12/1280x720/skysports-northampton-saints_7430914.jpg?20261211224716"
TN_TQT = "https://images2.thanhnien.vn/528068263637045248/2026/8/26/chu-tich-vff-tran-quoc-tuan-tang-hoa-chao-don-chu-tich-fifa-gianni-infantino-tai-san-bay-ha-noi-1787734174978783170286.jpg"
TT_CATPHCM = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/12/11/khoi1015-2-1796977713919646377345.jpg"
TN_PICK_VTV = "https://images2.thanhnien.vn/528068263637045248/2026/12/11/pickleball-2-17969666237152039357959.jpg"
TN_DONGNAI = "https://images2.thanhnien.vn/528068263637045248/2026/12/11/img9233-1797005316150356752043.jpeg"


# ── CẢNH MỞ ĐẦU (INTRO ID 00): SHUTTER TRAILER + OPEN-LOOP HOOK (ZERO-SPOILER) ──
INTRO_DATA: Dict[str, Any] = {
    "id": 0,
    "group": "MỞ ĐẦU BẢN TIN • 12.12",
    "title": "Toàn cảnh thể thao 12/12",
    "intro_mode": "shutter_trailer",
    "open_loop": True,
    "hide_title": True,
    "post_pause_sec": 0.75,
    "summary": (
        "Bão điều tra xung quanh Man City vừa lan rộng tới tận giới kiểm toán và chính trường Anh, cùng thương vụ bản quyền World Cup gây chấn động tại Mỹ. "
        "Tại châu Á, hai tay vợt nữ số một thế giới ở cầu lông và bóng bàn bất ngờ gục ngã trong cùng một ngày. "
        "Ở trong nước, ngôi nhất toàn đoàn Đại hội Thể thao toàn quốc 2026 gọi tên chủ nhân lịch sử sau 24 năm, bên cạnh cú lội ngược dòng khó tin tại World Cup billiards. "
        "Hãy cùng Điểm Đọc theo dõi toàn cảnh bản tin thể thao ngay sau đây."
    ),
    "voice_segments": [
        {
            "voice_preset": "primary",
            "text": (
                "Bão điều tra xung quanh Man City vừa lan rộng tới tận giới kiểm toán và chính trường Anh, "
                "cùng thương vụ bản quyền World Cup gây chấn động tại Mỹ."
            ),
        },
        {
            "voice_preset": "secondary",
            "text": "Tại châu Á, hai tay vợt nữ số một thế giới ở cầu lông và bóng bàn bất ngờ gục ngã trong cùng một ngày.",
        },
        {
            "voice_preset": "primary",
            "text": (
                "Ở trong nước, ngôi nhất toàn đoàn Đại hội Thể thao toàn quốc 2026 gọi tên chủ nhân lịch sử sau 24 năm, "
                "bên cạnh cú lội ngược dòng khó tin tại World Cup billiards."
            ),
        },
        {
            "voice_preset": "secondary",
            "is_bridge": True,
            "text": "Hãy cùng Điểm Đọc theo dõi toàn cảnh bản tin thể thao ngay sau đây.",
        },
    ],
    "source": "BBC Sport / The Guardian / Sky Sports / Thanh Niên / Tuổi Trẻ / VnExpress / Dân Trí",
    "news_source": "ĐIỂM ĐỌC THỂ THAO",
    "credit": "BBC Sport / Thanh Niên / Tuổi Trẻ / Dân Trí",
    "voice_preset": "mixed",
    "stat_badges": {
        "1": {"label": "NGOẠI HẠNG ANH & FIFA", "value": "CHẤN ĐỘNG TÀI CHÍNH"},
        "2": {"label": "CẦU LÔNG & BÓNG BÀN", "value": "ĐỊA CHẤN SỐ 1 THẾ GIỚI"},
        "3": {"label": "THỂ THAO VIỆT NAM", "value": "CỘT MỐC 24 NĂM"},
        "4": {"label": "BẢN TIN 12.12", "value": "ĐIỂM ĐỌC THỂ THAO"},
    },
    "slots": [
        _slot("sentence", 1, [_url(BBC_MCITY_1), _url(BBC_WC_RIGHTS_1)], "BBC Sport", "Bão điều tra tài chính Man City và thương vụ bản quyền World Cup tại Mỹ"),
        _slot("sentence", 2, [_ddgs("An Se-young BWF badminton match"), _url(TT_WANG_1)], "BWF / Tuổi Trẻ", "Hai tay vợt số một thế giới gục ngã tại Hàng Châu và Kai Tak"),
        _slot("sentence", 3, [_url(TN_TPHCM_1), _url(TN_BILLIARDS_LUC)], "Thanh Niên", "Ngôi nhất toàn đoàn Đại hội 2026 và bán kết billiards toàn Việt Nam"),
        _slot("sentence", 4, [_url(TN_HNFC_1), _url(TN_KIM_1)], "Thanh Niên", "Chuyển tiếp vào toàn cảnh bản tin thể thao 12/12"),
    ],
}


# ── 22 BẢN TIN CHÍNH ĐỘC LẬP + MỤC 23 CÁC TIN THỂ THAO KHÁC ──
NEWS_SPECS: List[Dict[str, Any]] = [
    # ═══════════════ CỤM 1: BÓNG ĐÁ & THỂ THAO THẾ GIỚI (01–12) ═══════════════
    {
        "id": 1,
        "group": "NGOẠI HẠNG ANH",
        "title": "Bê bối tài chính Man City lan rộng: Cơ quan giám sát kiểm toán vào cuộc, Thủ tướng Anh công bố 54 sự kiện",
        "summary": (
            "Làn sóng điều tra xung quanh các cáo buộc vi phạm tài chính của Man City tại Ngoại hạng Anh, đang mở rộng sang cả lĩnh vực kiểm toán và chính trường. "
            "Ngày 11 tháng 12, Hội đồng Báo cáo Tài chính Anh chính thức mở cuộc điều tra nhắm vào công ty kiểm toán BDO LLP, cùng bốn kế toán viên liên quan đến hồ sơ tài chính của câu lạc bộ giai đoạn 2010 đến 2018. "
            "Cùng ngày, Thủ tướng Anh Andy Burnham đã công bố danh sách 54 sự kiện tiếp xúc với các quan chức Man City từ năm 2017 đến 2025, nhằm minh bạch thông tin trước dư luận. "
            "Trong khi chờ kết quả kháng cáo dự kiến ngã ngũ vào đầu năm 2027, truyền thông Anh tính toán đội bóng thành Manchester có thể đối mặt mức trừ từ 42 đến 207 điểm."
        ),
        "source": "BBC Sport / Sky Sports / The Guardian",
        "news_source": "BBC SPORT / SKY SPORTS",
        "credit": "BBC Sport",
        "voice_preset": "primary",
        "sentence_charts": {
            "4": {
                "kind": "hud_kpi_card",
                "badge": "HỒ SƠ VI PHẠM TÀI CHÍNH MAN CITY",
                "big_value": "42 – 207 ĐIỂM",
                "label": "Kịch bản trừ điểm truyền thông Anh ước tính nếu kháng cáo thất bại",
                "sub": "FRC điều tra kiểm toán BDO LLP (2010–2018) • 54 sự kiện được Thủ tướng Anh công bố",
                "exit_fx": "slide_left_blur",
            },
        },
        "slots": [
            _slot("title", 0, [_url(BBC_MCITY_1), _url(BBC_MCITY_2)], "BBC Sport", "Bê bối tài chính Man City lan sang giới kiểm toán và chính trường Anh"),
            _slot("sentence", 1, [_url(BBC_MCITY_2), _ddgs("Manchester City Etihad Stadium exterior")], "BBC Sport", "Hồ sơ tài chính của Man City đối mặt làn sóng điều tra mới"),
            _slot("sentence", 2, [_url(BBC_MCITY_1), _ddgs("Financial Reporting Council London UK")], "BBC Sport", "FRC mở cuộc điều tra nhắm vào đơn vị kiểm toán BDO LLP"),
            _slot("sentence", 3, [_ddgs("Andy Burnham Manchester UK"), _url(BBC_MCITY_3)], "BBC Sport", "Thủ tướng Anh Andy Burnham công bố danh sách 54 sự kiện liên quan"),
            _slot("sentence", 4, [_url(BBC_MCITY_3), _url(BBC_MCITY_1)], "BBC Sport", "Man City đối mặt kịch bản bị trừ điểm nặng vào đầu năm 2027"),
        ],
    },
    {
        "id": 2,
        "group": "BÓNG ĐÁ THẾ GIỚI",
        "title": "Netflix thâu tóm bản quyền World Cup 2030 và 2034 tại Mỹ với gói gần 4 tỷ USD, Fox Sports mất quyền phát sóng",
        "summary": (
            "Thị trường truyền hình thể thao toàn cầu vừa chứng kiến bước ngoặt lớn, khi đài Fox Sports xác nhận mất quyền phát sóng hai kỳ World Cup nam năm 2030 và 2034 tại thị trường Mỹ. "
            "Theo truyền thông quốc tế ngày 11 tháng 12, nền tảng trực tuyến Netflix đã đạt thỏa thuận với FIFA thông qua gói bản quyền song ngữ trị giá từ 3,75 tỷ đến 4 tỷ USD. "
            "Mức giá này vượt xa đề nghị liên kết của Fox và Univision khoảng 700 triệu USD, đánh dấu lần đầu tiên giải đấu bóng đá lớn nhất hành tinh được đưa vào gói trả phí trực tuyến tại Mỹ. "
            "Ngay sau thông tin trên, đại diện Fox Sports đã lên tiếng chỉ trích mạnh mẽ, cho rằng việc thu phí độc quyền sẽ thu hẹp khả năng tiếp cận của người hâm mộ."
        ),
        "source": "BBC Sport / The Guardian / CNN",
        "news_source": "BBC SPORT / THE GUARDIAN",
        "credit": "BBC Sport",
        "voice_preset": "secondary",
        "sentence_charts": {
            "2": {
                "kind": "hud_kpi_card",
                "badge": "BẢN QUYỀN WORLD CUP 2030 & 2034 TẠI MỸ",
                "big_value": "3,75 – 4 TỶ USD",
                "label": "Gói bản quyền song ngữ kỷ lục giúp Netflix vượt mặt liên danh Fox Sports",
                "sub": "Cao hơn gói của Fox & Univision ~700 triệu USD • Phát sóng trực tuyến trả phí",
                "exit_fx": "zoom_dissolve",
            },
        },
        "slots": [
            _slot("title", 0, [_url(BBC_WC_RIGHTS_1), _url(BBC_WC_RIGHTS_2)], "BBC Sport", "Netflix thâu tóm bản quyền World Cup 2030 và 2034 tại thị trường Mỹ"),
            _slot("sentence", 1, [_ddgs("Fox Sports FIFA World Cup broadcast"), _url(BBC_WC_RIGHTS_1)], "BBC Sport", "Fox Sports mất quyền phát sóng World Cup tại Mỹ sau hơn một thập kỷ"),
            _slot("sentence", 2, [_ddgs("Netflix sports streaming logo FIFA"), _url(BBC_WC_RIGHTS_2)], "BBC Sport", "Netflix chốt gói bản quyền song ngữ gần bốn tỷ USD"),
            _slot("sentence", 3, [_ddgs("FIFA World Cup trophy golden"), _url(BBC_WC_RIGHTS_2)], "BBC Sport", "Lần đầu tiên World Cup nam tại Mỹ chuyển sang nền tảng trả phí trực tuyến"),
            _slot("sentence", 4, [_url(BBC_WC_RIGHTS_1), _ddgs("soccer fans stadium USA World Cup")], "BBC Sport", "Fox Sports phản ứng gay gắt trước nguy cơ thu hẹp lượng khán giả"),
        ],
    },
    {
        "id": 3,
        "group": "WORLD CUP NỮ 2027",
        "title": "Bốc thăm VCK World Cup nữ 2027: Tuyển Anh vào bảng đấu khó, Philippines chung bảng với Mỹ và Thụy Điển",
        "summary": (
            "Rạng sáng 12 tháng 12 theo giờ Việt Nam, lễ bốc thăm vòng chung kết World Cup nữ 2027 đã diễn ra trang trọng tại bảo tàng Nghệ thuật Hiện đại ở Rio de Janeiro, Brazil. "
            "Lá thăm may rủi đưa đương kim vô địch châu Âu là đội tuyển Anh vào bảng B cùng Đan Mạch, Colombia và Morocco. "
            "Tại bảng C, Tây Ban Nha chạm trán đội bóng nhiều duyên nợ Australia bên cạnh Argentina và Malawi, còn chủ nhà Brazil ở bảng A cùng New Zealand và Triều Tiên. "
            "Đại diện Đông Nam Á góp mặt là Philippines rơi vào bảng H đầy thử thách với đương kim vô địch thế giới Mỹ, Thụy Điển và Cộng hòa Ireland."
        ),
        "source": "BBC Sport / Sky Sports / The Guardian / UEFA",
        "news_source": "BBC SPORT / THE GUARDIAN",
        "credit": "BBC Sport / Sky Sports / The Guardian",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(BBC_WWC_1), _url(SKY_WWC_1)], "BBC Sport / Sky Sports", "Lễ bốc thăm VCK World Cup nữ 2027 tại Rio de Janeiro"),
            _slot("sentence", 1, [_url(GUIM_WWC_1), _url(BBC_WWC_1)], "The Guardian", "Lễ bốc thăm diễn ra tại Bảo tàng Nghệ thuật Hiện đại Brazil"),
            _slot("sentence", 2, [_url(BBC_WWC_2), _url(SKY_WWC_1)], "BBC Sport", "Đội tuyển Anh rơi vào bảng B cùng Đan Mạch, Colombia và Morocco"),
            _slot("sentence", 3, [_url(BBC_WWC_3), _ddgs("Brazil women national football team Marta")], "BBC Sport", "Chủ nhà Brazil và Tây Ban Nha đều gặp những đối thủ đáng gờm"),
            _slot("sentence", 4, [_ddgs("Philippines women national football team"), _ddgs("USWNT women football team")], "UEFA / BBC Sport", "Philippines chung bảng H tử thần với tuyển Mỹ, Thụy Điển và Ireland"),
        ],
    },
    {
        "id": 4,
        "group": "NGOẠI HẠNG ANH",
        "title": "Ngoại hạng Anh cân bằng hiếm thấy: Khoảng cách từ hạng 3 đến hạng 10 chỉ vỏn vẹn 5 điểm",
        "summary": (
            "Sau 14 vòng đấu đầu tiên của mùa giải năm nay, Ngoại hạng Anh đang tạo nên cục diện cạnh tranh cân bằng bậc nhất trong lịch sử giải đấu 38 vòng. "
            "Thống kê mới nhất chỉ ra khoảng cách điểm số giữa đội xếp thứ ba và đội đứng thứ mười hiện chỉ vỏn vẹn 5 điểm, mức chênh lệch nhỏ nhất từ trước đến nay. "
            "Ngoại trừ hai đội dẫn đầu là Arsenal và Man City, phần lớn các câu lạc bộ còn lại ở nửa trên bảng xếp hạng chỉ hơn kém nhau đúng 1 điểm hoặc bằng điểm nhau. "
            "Tính trên bình diện năm giải vô địch quốc gia hàng đầu châu Âu, Ngoại hạng Anh cũng là sân chơi có khoảng cách giữa đội đầu bảng và đội chót bảng hẹp nhất."
        ),
        "source": "Thanh Niên / Premier League",
        "news_source": "THANH NIÊN / PREMIER LEAGUE",
        "credit": "Thanh Niên",
        "voice_preset": "secondary",
        "sentence_charts": {
            "2": {
                "kind": "hud_kpi_card",
                "badge": "NGOẠI HẠNG ANH • SAU 14 VÒNG ĐẤU",
                "big_value": "CHỈ 5 ĐIỂM",
                "label": "Khoảng cách giữa đội hạng 3 và đội hạng 10 (hẹp nhất lịch sử mùa 38 vòng)",
                "sub": "Hầu hết các đội bám đuổi Arsenal và Man City chỉ cách nhau 0–1 điểm",
                "exit_fx": "clip_wipe_left",
            },
        },
        "slots": [
            _slot("title", 0, [_url(TN_EPL_BAL), _ddgs("Premier League match action 2026")], "Thanh Niên", "Ngoại hạng Anh tạo cục diện cân bằng hiếm thấy sau 14 vòng"),
            _slot("sentence", 1, [_ddgs("Arsenal Premier League match 2026"), _url(TN_EPL_BAL)], "Thanh Niên", "Cuộc đua tại giải đấu số một nước Anh trở nên khó lường bậc nhất lịch sử"),
            _slot("sentence", 2, [_ddgs("Premier League football stadium matchday"), _url(TN_EPL_BAL)], "Thanh Niên", "Khoảng cách từ hạng 3 đến hạng 10 chỉ vỏn vẹn 5 điểm"),
            _slot("sentence", 3, [_ddgs("Premier League matchball pitch"), _ddgs("Aston Villa Chelsea Premier League match")], "Premier League", "Các đội bám đuổi Arsenal và Man City chỉ hơn kém nhau một điểm"),
            _slot("sentence", 4, [_url(TN_EPL_BAL), _ddgs("English Premier League trophy pitch")], "Thanh Niên", "Ngoại hạng Anh hẹp nhất về biên độ điểm trong top năm giải châu Âu"),
        ],
    },
    {
        "id": 5,
        "group": "NGOẠI HẠNG ANH",
        "title": "Thủ môn Andre Onana đạt tỷ lệ cứu thua 88 phần trăm tại Thổ Nhĩ Kỳ trong lúc Man Utd chìm ở hạng 19",
        "summary": (
            "Trái ngược hoàn toàn với phong độ bết bát tại Old Trafford trước đây, thủ môn Andre Onana đang thi đấu thăng hoa rực rỡ trong màu áo câu lạc bộ Trabzonspor theo dạng cho mượn. "
            "Theo thống kê tính đến ngày 11 tháng 12, tuyển thủ Cameroon đã đạt tỷ lệ cứu thua lên tới 88 phần trăm, dẫn đầu trong nhóm mười giải vô địch quốc gia hàng đầu châu Âu mùa này. "
            "Màn trình diễn xuất sắc của Onana giúp anh trở thành điểm tựa vững chắc cho đại diện Thổ Nhĩ Kỳ, thu hút sự quan tâm lớn từ giới chuyên môn. "
            "Trong khi đó ở chiều ngược lại, đội bóng chủ quản Man Utd vẫn đang ngụp lặn ở vị trí thứ 19 Ngoại hạng Anh, chật vật tìm đường trụ hạng."
        ),
        "source": "VnExpress / Opta",
        "news_source": "VNEXPRESS / OPTA",
        "credit": "VnExpress",
        "voice_preset": "primary",
        "sentence_charts": {
            "2": {
                "kind": "split_contrast",
                "kicker": "NGHỊCH LÝ GIỮA MÙA GIẢI • OPTA 11/12",
                "title": "Onana đứng đầu châu Âu trong khi đội chủ quản rơi xuống áp chót",
                "left_title": "ANDRE ONANA",
                "left_value": "88% CỨU THUA",
                "left_sub": "Cao nhất trong top 10 giải VĐQG châu Âu tại Trabzonspor",
                "left_color": "#06B6D4",
                "right_title": "MAN UTD",
                "right_value": "HẠNG 19",
                "right_sub": "Ngụp lặn trong cuộc chiến trụ hạng Ngoại hạng Anh",
                "right_color": "#EF4444",
                "exit_fx": "collapse_down",
            },
        },
        "slots": [
            _slot("title", 0, [_url(VNE_ONANA_1), _url(VNE_ONANA_3)], "VnExpress", "Andre Onana thăng hoa tại Trabzonspor trái ngược với khủng hoảng của Man Utd"),
            _slot("sentence", 1, [_url(VNE_ONANA_2), _url(VNE_ONANA_1)], "VnExpress", "Onana lấy lại phong độ đỉnh cao khi chuyển sang Thổ Nhĩ Kỳ thi đấu"),
            _slot("sentence", 2, [_url(VNE_ONANA_1), _url(VNE_ONANA_2)], "VnExpress", "Tỷ lệ cứu thua 88 phần trăm giúp Onana dẫn đầu mười giải châu Âu"),
            _slot("sentence", 3, [_ddgs("Trabzonspor goalkeeper stadium celebration"), _url(VNE_ONANA_2)], "VnExpress", "Thủ thành Cameroon trở thành chỗ dựa vững chắc cho Trabzonspor"),
            _slot("sentence", 4, [_url(VNE_ONANA_3), _ddgs("Manchester United Old Trafford stadium")], "VnExpress", "Man Utd vẫn chật vật ở vị trí áp chót Ngoại hạng Anh"),
        ],
    },
    {
        "id": 6,
        "group": "LA LIGA",
        "title": "Vì sao Vinicius Junior mất vị thế bất khả xâm phạm tại Real Madrid dưới thời HLV Jose Mourinho?",
        "summary": (
            "Tương lai và vai trò của ngôi sao chạy cánh Vinicius Junior tại sân Santiago Bernabeu, đang trở thành tâm điểm chú ý của truyền thông Tây Ban Nha. "
            "Dưới sự dẫn dắt của huấn luyện viên Jose Mourinho, cầu thủ người Brazil không còn giữ được suất đá chính mặc định, khi phong độ ghi bàn có dấu hiệu chững lại. "
            "Chiến lược gia người Bồ Đào Nha đặt ra yêu cầu khắt khe về khả năng hỗ trợ phòng ngự. "
            "Bên cạnh đó, sự vươn lên mạnh mẽ của tân binh trẻ người Bờ Biển Ngà Yan Diomande đã tạo ra cuộc cạnh tranh gay gắt ở hành lang cánh trái. "
            "Việc liên tục bị rút ra nghỉ sớm trong các trận đấu gần đây cũng khiến Vinicius không giấu nổi sự bức xúc, làm dấy lên nhiều đồn đoán về vị thế của anh tại đội bóng Hoàng gia."
        ),
        "source": "VnExpress / Bongdaplus",
        "news_source": "VNEXPRESS / BONGDAPLUS",
        "credit": "VnExpress / AFP / AP",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(VNE_VINI_1), _url(VNE_VINI_2)], "VnExpress / AFP / AP", "Vinicius Junior đối mặt áp lực lớn dưới thời HLV Jose Mourinho"),
            _slot("sentence", 1, [_url(VNE_VINI_3), _ddgs("Santiago Bernabeu Real Madrid stadium")], "VnExpress", "Vị trí của Vinicius tại Real Madrid trở thành đề tài nóng"),
            _slot("sentence", 2, [_url(VNE_VINI_2), _ddgs("Jose Mourinho Real Madrid coach")], "VnExpress / AP", "HLV Jose Mourinho không đảm bảo suất đá chính mặc định cho ngôi sao Brazil"),
            _slot("sentence", 3, [_url(VNE_VINI_4), _url(VNE_VINI_1)], "VnExpress / AFP", "Yêu cầu chiến thuật khắt khe về phòng ngự của Mourinho"),
            _slot("sentence", 4, [_ddgs("Yan Diomande football player"), _url(VNE_VINI_3)], "VnExpress", "Sự nổi lên của Yan Diomande tạo cạnh tranh quyết liệt bên cánh trái"),
            _slot("sentence", 5, [_url(VNE_VINI_2), _ddgs("Vinicius Junior Real Madrid disappointed")], "VnExpress / AP", "Vinicius nhiều lần tỏ thái độ không hài lòng khi bị thay ra sớm"),
        ],
    },
    {
        "id": 7,
        "group": "BÓNG ĐÁ THẾ GIỚI",
        "title": "Cựu thủ quân tuyển Pháp và Tottenham Hugo Lloris chính thức giải nghệ ở tuổi 39",
        "summary": (
            "Ngày 11 tháng 12, thủ môn kỳ cựu Hugo Lloris đã chính thức thông báo giã từ sự nghiệp thi đấu chuyên nghiệp ở tuổi 39, khép lại hơn hai thập kỷ chinh chiến đỉnh cao. "
            "Câu lạc bộ chủ quản Los Angeles FC tại giải nhà nghề Mỹ đã đăng tải thông điệp tri ân, ghi nhận những đóng góp của anh trong ba mùa giải cuối sự nghiệp. "
            "Đỉnh cao chói lọi nhất của Lloris là khoảnh khắc mang băng đội trưởng nâng cao cúp vàng World Cup 2018 cùng đội tuyển Pháp, trước khi tiếp tục cùng toàn đội vào chung kết năm 2022. "
            "Anh chia tay bóng đá với tư cách cầu thủ khoác áo tuyển Pháp nhiều nhất lịch sử với 145 trận, bên cạnh 447 lần ra sân cho Tottenham Hotspur."
        ),
        "source": "BBC Sport / MLS / Tottenham Hotspur",
        "news_source": "BBC SPORT / MLS",
        "credit": "BBC Sport",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(BBC_LLORIS_1), _ddgs("Hugo Lloris World Cup 2018 trophy")], "BBC Sport", "Thủ môn Hugo Lloris chính thức giã từ sự nghiệp thi đấu ở tuổi 39"),
            _slot("sentence", 1, [_ddgs("Hugo Lloris Tottenham goalkeeper"), _url(BBC_LLORIS_1)], "BBC Sport", "Lloris khép lại hành trình bóng đá chuyên nghiệp kéo dài hơn 20 năm"),
            _slot("sentence", 2, [_ddgs("Hugo Lloris LAFC goalkeeper MLS"), _url(BBC_LLORIS_1)], "MLS / BBC Sport", "Los Angeles FC tri ân cựu thủ quân sau ba mùa giải gắn bó"),
            _slot("sentence", 3, [_ddgs("Hugo Lloris France World Cup 2018"), _ddgs("France World Cup 2018 trophy lift")], "BBC Sport", "Khoảnh khắc lịch sử nâng cúp vô địch World Cup 2018 cùng tuyển Pháp"),
            _slot("sentence", 4, [_url(BBC_LLORIS_1), _ddgs("Hugo Lloris Spurs goalkeeper")], "BBC Sport", "Kỷ lục 145 trận cho tuyển Pháp và 447 trận cùng Tottenham Hotspur"),
        ],
    },
    {
        "id": 8,
        "group": "CẦU LÔNG THẾ GIỚI",
        "title": "Cú sốc BWF World Tour Finals 2026: Số 1 thế giới An Se-young đứt mạch 57 trận thắng và bị loại sớm",
        "summary": (
            "Ngày thi đấu cuối vòng bảng giải cầu lông BWF World Tour Finals 2026 tại Hàng Châu ngày 11 tháng 12, đã chứng kiến cú địa chấn lớn nhất từ đầu giải ở nội dung đơn nữ. "
            "Tay vợt số một thế giới người Hàn Quốc An Se-young bất ngờ để thua chóng vánh 0-2 trước đối thủ Trung Quốc Wang Zhiyi, với tỷ số các ván là 11-21 và 15-21. "
            "Thất bại này chấm dứt chuỗi 57 trận thắng liên tiếp ấn tượng của An Se-young, khiến cô lỡ cơ hội san bằng kỷ lục 59 trận thắng mọi thời đại của huyền thoại Susi Susanti. "
            "Không những vậy, kết quả đối đầu trực tiếp trong nhóm ba tay vợt cùng có hai trận thắng, còn khiến An Se-young phải ngậm ngùi dừng bước ngay từ vòng bảng."
        ),
        "source": "BWF Badminton / Chosun / Flashscore",
        "news_source": "BWF BADMINTON / CHOSUN",
        "credit": "BWF Badminton",
        "voice_preset": "secondary",
        "sentence_charts": {
            "3": {
                "kind": "hud_kpi_card",
                "badge": "BWF WORLD TOUR FINALS 2026 • HÀNG CHÂU",
                "big_value": "ĐỨT MẠCH 57 TRẬN",
                "label": "An Se-young thua Wang Zhiyi 0-2 (11-21, 15-21) và bị loại ngay vòng bảng",
                "sub": "Lỡ cơ hội chạm kỷ lục 59 trận thắng của Susi Susanti • Mùa giải khép lại 73–2",
                "exit_fx": "fold_vertical",
            },
        },
        "slots": [
            _slot("title", 0, [_ddgs("An Se-young badminton match 2026"), _ddgs("Wang Zhiyi badminton China")], "BWF Badminton", "Số một thế giới An Se-young bất ngờ gục ngã trước Wang Zhiyi tại Hàng Châu"),
            _slot("sentence", 1, [_ddgs("An Se-young Korea badminton"), _ddgs("BWF World Tour badminton court")], "BWF Badminton", "Ngày thi đấu cuối vòng bảng đơn nữ chứng kiến cú sốc lớn nhất giải"),
            _slot("sentence", 2, [_ddgs("Wang Zhiyi badminton celebrate"), _ddgs("An Se-young badminton defeat")], "BWF Badminton", "Wang Zhiyi thắng nhanh An Se-young sau hai ván 21-11 và 21-15"),
            _slot("sentence", 3, [_ddgs("An Se-young South Korea badminton"), _ddgs("badminton shuttlecock court")], "Chosun / BWF", "Chuỗi 57 trận bất bại của tay vợt Hàn Quốc chính thức khép lại"),
            _slot("sentence", 4, [_ddgs("Tomoka Miyazaki badminton Japan"), _ddgs("Wang Zhiyi BWF World Tour")], "Flashscore", "Thua chỉ số đối đầu khiến An Se-young rời giải sớm từ vòng bảng"),
        ],
    },
    {
        "id": 9,
        "group": "BÓNG BÀN THẾ GIỚI",
        "title": "Địa chấn bóng bàn WTT Finals 2026: Số 1 thế giới Wang Manyu thua ngược Hina Hayata sau bảy ván",
        "summary": (
            "Cùng ngày 11 tháng 12, người hâm mộ bóng bàn châu Á lại được phen ngỡ ngàng tại giải WTT Finals 2026 diễn ra ở nhà thi đấu Kai Tak. "
            "Tay vợt nữ số một thế giới người Trung Quốc kiêm đương kim vô địch Wang Manyu bất ngờ gục ngã, trước đối thủ Nhật Bản Hina Hayata ngay tại vòng đấu loại. "
            "Dù đã vươn lên dẫn trước 3-2 sau năm ván đấu giằng co, Wang Manyu lại để đối thủ thắng sát nút 12-10 ở ván sáu trước khi thua cách biệt 5-11 trong ván quyết định. "
            "Đây là lần đầu tiên trong sự nghiệp Hina Hayata đánh bại được Wang Manyu ở đấu trường quốc tế, sau sáu lần toàn thua liên tiếp trước đó."
        ),
        "source": "Tuổi Trẻ / WTT / Xinhua",
        "news_source": "TUỔI TRẺ / WTT",
        "credit": "Tuổi Trẻ / WTT",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(TT_WANG_1), _url(TT_HAYATA_1)], "Tuổi Trẻ", "Wang Manyu thua sốc Hina Hayata sau bảy ván tại WTT Finals 2026"),
            _slot("sentence", 1, [_url(TT_HAYATA_1), _ddgs("table tennis stadium")], "Tuổi Trẻ / WTT", "Nhà thi đấu Kai Tak chứng kiến cú sốc lớn ở vòng đấu loại"),
            _slot("sentence", 2, [_url(TT_WANG_1), _ddgs("table tennis championship")], "Tuổi Trẻ", "Hina Hayata chơi kiên cường trước đương kim vô địch số một thế giới"),
            _slot("sentence", 3, [_url(TT_HAYATA_1), _url(TT_WANG_1)], "Tuổi Trẻ", "Tay vợt Nhật Bản ngược dòng thắng 12-10 ở ván sáu và 11-5 ở ván bảy"),
            _slot("sentence", 4, [_url(TT_WANG_1), _url(TT_HAYATA_1)], "WTT / Tuổi Trẻ", "Hina Hayata phá dớp sáu trận thua liên tiếp trước Wang Manyu"),
        ],
    },
    {
        "id": 10,
        "group": "TRƯỢT BĂNG NGHỆ THUẬT",
        "title": "Ilia Malinin lập kỷ lục lịch sử với tổ hợp nhảy đạt 29,26 điểm tại chung kết Grand Prix Trùng Khánh",
        "summary": (
            "Ngôi sao trượt băng nghệ thuật người Mỹ Ilia Malinin vừa ghi tên mình vào sách kỷ lục thế giới, tại vòng chung kết ISU Grand Prix diễn ra ở Trùng Khánh, Trung Quốc ngày 11 tháng 12. "
            "Trong phần thi tự do, vận động viên có biệt danh Quad God đã thực hiện thành công tổ hợp nhảy cực khó, gồm một cú bốn vòng Lutz nối tiếp hai cú ba vòng Axel. "
            "Tổ hợp kỹ thuật chưa từng có tiền lệ này mang về cho Malinin số điểm 29,26 chỉ cho một động tác duy nhất. "
            "Thành tích phi thường giúp anh phá sâu mọi cột mốc trước đây dưới hệ thống chấm điểm quốc tế được áp dụng từ năm 2004."
        ),
        "source": "The Guardian / NBC Sports / US Figure Skating",
        "news_source": "THE GUARDIAN / NBC SPORTS",
        "credit": "The Guardian",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(GUIM_MALININ_1)], "The Guardian", "Ilia Malinin thiết lập kỷ lục điểm số một tổ hợp nhảy trong lịch sử"),
            _slot("sentence", 1, [_ddgs("figure skating championship ice rink")], "The Guardian", "Màn trình diễn bùng nổ tại chung kết Grand Prix ở Trùng Khánh"),
            _slot("sentence", 2, [_url(GUIM_MALININ_1)], "NBC Sports", "Tổ hợp bốn vòng Lutz nối hai cú ba vòng Axel gây kinh ngạc"),
            _slot("sentence", 3, [_ddgs("men figure skating ice arena")], "US Figure Skating", "Số điểm 29,26 cho một động tác duy nhất là mức cao nhất lịch sử"),
            _slot("sentence", 4, [_url(GUIM_MALININ_1)], "The Guardian", "Cột mốc chưa từng có kể từ khi áp dụng hệ thống chấm điểm năm 2004"),
        ],
    },
    {
        "id": 11,
        "group": "QUYỀN ANH HẠNG NẶNG",
        "title": "Martin Bakole hạ knock-out Deontay Wilder ở hiệp ba trong đêm quyền anh lớn tại Cardiff",
        "summary": (
            "Tâm điểm làng quyền anh thế giới đêm 11 tháng 12 rạng sáng 12 tháng 12 đổ dồn về sân vận động Principality tại Cardiff, Xứ Wales, nơi diễn ra sự kiện hạng nặng đình đám trên nền tảng Netflix. "
            "Ở trận đấu phụ đáng chú ý nhất trước giờ thượng đài của cặp Tyson Fury và Anthony Joshua, võ sĩ Martin Bakole đã tạo nên màn trình diễn áp đảo trước cựu vô địch thế giới Deontay Wilder. "
            "Với những cú đấm uy lực liên tiếp, Bakole hạ gục Wilder bằng đòn knock-out ngay trong hiệp đấu thứ ba. "
            "Cùng trong buổi tối thi đấu này, các võ sĩ Joe Cordina, Moses Jolly và Roman Fury đều giành chiến thắng thuyết phục bằng tính điểm trước các đối thủ của mình."
        ),
        "source": "CBS Sports / BBC Sport / Ring Magazine",
        "news_source": "CBS SPORTS / BBC SPORT",
        "credit": "The Guardian / BBC Sport",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(GUIM_CARDIFF_1), _url(GUIM_CARDIFF_2)], "The Guardian / CBS Sports", "Võ sĩ Martin Bakole hạ đối thủ ở hiệp 3 tại Cardiff"),
            _slot("sentence", 1, [_url(GUIM_CARDIFF_2), _url(GUIM_CARDIFF_1)], "The Guardian", "Không khí cuồng nhiệt tại sân Principality Stadium đêm quyền anh Cardiff"),
            _slot("sentence", 2, [_url(GUIM_CARDIFF_3), _ddgs("heavyweight boxing fight ring")], "CBS Sports", "Thế trận áp đảo hoàn toàn trên sàn đấu hạng nặng tại Xứ Wales"),
            _slot("sentence", 3, [_ddgs("heavyweight boxing knockout punch ring"), _url(GUIM_CARDIFF_1)], "Ring Magazine", "Cú đấm uy lực định đoạt trận đấu ngay trong hiệp thứ ba"),
            _slot("sentence", 4, [_ddgs("Joe Cordina boxing ring Wales"), _url(GUIM_CARDIFF_2)], "BBC Sport", "Joe Cordina, Moses Jolly và Roman Fury đều thắng tính điểm ở loạt trận phụ"),
        ],
    },
    {
        "id": 12,
        "group": "BÓNG ĐÁ CHÂU Á",
        "title": "AFC hoãn lễ bốc thăm vòng loại World Cup 2030 khu vực châu Á sang đầu năm 2027",
        "summary": (
            "Liên đoàn Bóng đá châu Á vừa quyết định tạm hoãn lễ bốc thăm vòng loại World Cup 2030 khu vực châu Á, vốn dự kiến tổ chức trong tháng 12 này. "
            "Nguyên nhân trực tiếp là AFC muốn chờ kết quả cuộc họp quan trọng của Hội đồng FIFA tại Qatar vào ngày 16 tháng 12 tới đây. "
            "Theo báo giới khu vực, AFC đã đệ trình đề xuất cải tổ toàn diện, nhằm tách biệt hoàn toàn lộ trình vòng loại World Cup và vòng loại Asian Cup thay vì gộp chung như trước. "
            "Nếu phương án mới được thông qua, lễ bốc thăm vòng loại World Cup 2030 nhiều khả năng sẽ được dời sang tháng 2 năm 2027, ngay trước khi vòng loại thứ nhất khởi tranh vào tháng 3."
        ),
        "source": "Dân Trí / Bongda",
        "news_source": "DÂN TRÍ / BONGDA",
        "credit": "Dân Trí",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(DT_AFC_1), _url(DT_AFC_2)], "Dân Trí", "AFC hoãn bốc thăm vòng loại World Cup 2030 sang đầu năm 2027"),
            _slot("sentence", 1, [_ddgs("AFC Asian Cup football stadium"), _url(DT_AFC_2)], "Dân Trí", "Lễ bốc thăm dự kiến trong tháng 12 chính thức bị tạm hoãn"),
            _slot("sentence", 2, [_url(DT_AFC_2), _ddgs("FIFA Council meeting Qatar football")], "Dân Trí", "AFC chờ quyết định từ cuộc họp Hội đồng FIFA ngày 16 tháng 12 tại Qatar"),
            _slot("sentence", 3, [_ddgs("World Cup 2030 Asian qualifiers football"), _url(DT_AFC_1)], "Dân Trí", "Đề xuất tách riêng vòng loại World Cup và Asian Cup có thể làm thay đổi thể thức"),
            _slot("sentence", 4, [_url(DT_AFC_1), _url(DT_AFC_2)], "Dân Trí", "Lịch bốc thăm mới dự kiến chuyển sang tháng 2 năm 2027"),
        ],
    },

    # ═══════════════ CỤM 2: THỂ THAO VIỆT NAM & KHU VỰC (13–22) ═══════════════
    {
        "id": 13,
        "group": "ĐẠI HỘI THỂ THAO 2026",
        "title": "Đoàn TP.HCM chính thức giành ngôi nhất toàn đoàn Đại hội Thể thao toàn quốc 2026 sau 24 năm chờ đợi",
        "summary": (
            "Đại hội Thể thao toàn quốc lần thứ 10 năm 2026 chuẩn bị khép lại bằng lễ bế mạc tối 12 tháng 12, đánh dấu cột mốc lịch sử dành cho đoàn thể thao chủ nhà TP.HCM. "
            "Kết thúc toàn bộ các môn thi đấu, đoàn TP.HCM xuất sắc dẫn đầu bảng tổng sắp chung cuộc với 197 huy chương vàng, 145 huy chương bạc và 212 huy chương đồng, trở thành đơn vị duy nhất vượt mốc 500 huy chương. "
            "Thành tích 554 huy chương giúp thành phố mang tên Bác bỏ xa đoàn xếp nhì Hà Nội với 166 huy chương vàng, cùng đoàn hạng ba Quân đội sở hữu 80 huy chương vàng. "
            "Sau sáu kỳ đại hội liên tiếp xếp thứ hai, đây là lần đầu tiên sau đúng 24 năm kể từ năm 2002, thể thao TP.HCM trở lại ngôi vị số một toàn quốc."
        ),
        "source": "Thanh Niên / Tuổi Trẻ / Dân Trí",
        "news_source": "THANH NIÊN / TUỔI TRẺ / DÂN TRÍ",
        "credit": "Thanh Niên / Dân Trí",
        "voice_preset": "primary",
        "sentence_charts": {
            "3": {
                "kind": "stat_bars",
                "kicker": "BẢNG TỔNG SẮP CHUNG CUỘC • ĐẠI HỘI THỂ THAO TOÀN QUỐC 2026",
                "title": "Top 5 đoàn dẫn đầu huy chương (TP.HCM nhất toàn đoàn sau 24 năm)",
                "unit": "Số Huy chương Vàng (HCV)",
                "items": [
                    {"label": "1. TP.HCM (Tổng 554 huy chương)", "value": 100, "display": "197 HCV", "highlight": True},
                    {"label": "2. Hà Nội (Tổng 447 huy chương)", "value": 84, "display": "166 HCV", "color": "linear-gradient(90deg, #38BDF8, #06B6D4)"},
                    {"label": "3. Quân đội (Tổng 262 huy chương)", "value": 41, "display": "80 HCV", "color": "linear-gradient(90deg, #10B981, #34D399)"},
                    {"label": "4. Hải Phòng / 5. Công an Nhân dân", "value": 34, "display": "66 / 56 HCV", "color": "linear-gradient(90deg, #F59E0B, #FBBF24)"},
                ],
                "exit_fx": "clip_wipe_left",
            },
        },
        "slots": [
            _slot("title", 0, [_url(DT_TPHCM_1), _url(TN_TPHCM_1)], "Dân Trí / Thanh Niên", "Đoàn TP.HCM giành ngôi nhất toàn đoàn Đại hội Thể thao toàn quốc 2026"),
            _slot("sentence", 1, [_url(TN_TPHCM_2), _url(DT_TPHCM_2)], "Thanh Niên / Dân Trí", "Đại hội lần thứ 10 khép lại bằng cột mốc lịch sử cho chủ nhà TP.HCM"),
            _slot("sentence", 2, [_url(TT_TPHCM_TDDC), _url(DT_TPHCM_1)], "Tuổi Trẻ / Dân Trí", "TP.HCM chạm mốc 197 HCV và tổng cộng 554 huy chương"),
            _slot("sentence", 3, [_url(DT_TPHCM_2), _url(TN_TPHCM_1)], "Dân Trí / Thanh Niên", "Khoảng cách áp đảo 31 HCV so với đoàn xếp thứ hai là Hà Nội"),
            _slot("sentence", 4, [_url(TN_TPHCM_1), _url(TN_TPHCM_2)], "Thanh Niên", "Lần đầu tiên sau 24 năm thể thao TP.HCM đứng số một toàn quốc"),
        ],
    },
    {
        "id": 14,
        "group": "ĐẠI HỘI THỂ THAO 2026",
        "title": "Cơn mưa kỷ lục quốc gia ở điền kinh và bơi lội khép lại Đại hội Thể thao toàn quốc 2026",
        "summary": (
            "Bên cạnh cuộc đua toàn đoàn hấp dẫn, Đại hội Thể thao toàn quốc 2026 còn ghi dấu ấn chuyên môn đậm nét, nhờ hàng loạt kỷ lục bị xô đổ ở các môn Olympic trọng điểm. "
            "Trên đường chạy điền kinh, các vận động viên đã thiết lập tới 17 kỷ lục mới, nổi bật là ba kỷ lục quốc gia. "
            "Cụ thể, đội Hà Nội phá kỷ lục tiếp sức 4 nhân 200 mét nữ, đội Công an Nhân dân lập mốc mới ở nội dung nam, còn Đinh Thành Nhân đạt 58,79 mét ở môn ném búa. "
            "Trên đường đua xanh, kình ngư Việt kiều Watson Nguyễn của đoàn An Giang xuất sắc phá kỷ lục quốc gia tồn tại suốt 16 năm, ở nội dung 50 mét ếch nam với thành tích 27 giây 09. "
            "Ngoài ra, Phạm Thanh Bảo ở nội dung 100 mét ếch và Trịnh Trường Vinh ở nội dung 200 mét ngửa, cũng đồng loạt phá kỷ lục quốc gia lẫn kỷ lục đại hội."
        ),
        "source": "Dân Trí / Báo Bắc Ninh",
        "news_source": "DÂN TRÍ / BÁO BẮC NINH",
        "credit": "Dân Trí / Tuổi Trẻ",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(DT_REC_1), _url(TT_SWIM_1)], "Dân Trí / Tuổi Trẻ", "Cơn mưa kỷ lục quốc gia ở điền kinh và bơi lội Đại hội 2026"),
            _slot("sentence", 1, [_url(DT_REC_3), _url(DT_REC_1)], "Dân Trí", "Chất lượng chuyên môn bứt phá mạnh mẽ ở các môn Olympic"),
            _slot("sentence", 2, [_url(DT_REC_1), _url(DT_REC_3)], "Dân Trí", "Điền kinh thiết lập 17 kỷ lục mới cùng 3 kỷ lục quốc gia"),
            _slot("sentence", 3, [_url(DT_REC_3), _url(DT_REC_1)], "Dân Trí", "Ba kỷ lục quốc gia ở tiếp sức 4x200m và ném búa nam"),
            _slot("sentence", 4, [_url(TT_SWIM_1), _url(DT_REC_2)], "Tuổi Trẻ / Dân Trí", "Kình ngư Watson Nguyễn phá kỷ lục quốc gia 50m ếch tồn tại 16 năm"),
            _slot("sentence", 5, [_url(DT_REC_2), _url(TT_SWIM_1)], "Dân Trí / Tuổi Trẻ", "Phạm Thanh Bảo và Trịnh Trường Vinh đồng loạt lập kỷ lục mới"),
        ],
    },
    {
        "id": 15,
        "group": "BÓNG CHUYỀN VIỆT NAM",
        "title": "Bóng chuyền nam Công an Nhân dân ngược dòng hạ Quân đội 3-2, giành huy chương vàng lịch sử",
        "summary": (
            "Chiều 11 tháng 12 tại Nhà thi đấu Rạch Miễu TP.HCM, trận chung kết bóng chuyền nam Đại hội Thể thao toàn quốc 2026 giữa Công an Nhân dân và Quân đội đã diễn ra vô cùng nghẹt thở. "
            "Nhập cuộc mạnh mẽ với dàn tuyển thủ quốc gia, đội bóng chuyền nam Quân đội sớm thắng liền hai ván đầu với tỷ số 25-23 và 25-10. "
            "Tuy nhiên, tinh thần thi đấu quả cảm cùng sự tỏa sáng của chủ công Nguyễn Văn Quốc Duy, giúp Công an Nhân dân vùng lên thắng ngược hai ván tiếp theo cùng tỷ số 25-21. "
            "Bước vào ván năm quyết định, đội Công an Nhân dân tiếp tục bùng nổ để thắng 15-10, qua đó hoàn tất màn ngược dòng 3-2 và giành tấm huy chương vàng đầu tiên trong lịch sử."
        ),
        "source": "Thanh Niên / Tuổi Trẻ / Cục Thể dục Thể thao",
        "news_source": "THANH NIÊN / TUỔI TRẺ",
        "credit": "Tuổi Trẻ / Dân Trí",
        "voice_preset": "primary",
        "sentence_charts": {
            "4": {
                "kind": "match_scoreboard",
                "league": "CHUNG KẾT BÓNG CHUYỀN NAM • ĐẠI HỘI 2026",
                "title": "Công an Nhân dân ngược dòng lịch sử từ thế thua 0-2",
                "venue": "NHÀ THI ĐẤU RẠCH MIỄU, TP.HCM",
                "status": "KẾT THÚC",
                "home": {"name": "Công an Nhân dân", "score": 3, "color": "#06B6D4", "note": "Giành HCV đầu tiên trong lịch sử Đại hội"},
                "away": {"name": "Quân đội", "score": 2, "color": "#F59E0B", "note": "Thắng 2 set đầu 25-23, 25-10 nhưng hụt hơi"},
                "events": [
                    {"minute": "SET 3–4", "player": "Quốc Duy tỏa sáng (25-21, 25-21)", "team": "Công an Nhân dân"},
                    {"minute": "SET 5", "player": "Thắng áp đảo 15-10 định đoạt HCV", "team": "Công an Nhân dân"},
                ],
                "exit_fx": "zoom_dissolve",
            },
        },
        "slots": [
            _slot("title", 0, [_url(TT_VB_NAM_1), _url(DT_VB_NAM_1)], "Tuổi Trẻ / Dân Trí", "Bóng chuyền nam Công an Nhân dân giành HCV lịch sử tại Đại hội 2026"),
            _slot("sentence", 1, [_url(TT_VB_NAM_2), _url(TT_VB_NAM_1)], "Tuổi Trẻ", "Khán đài Nhà thi đấu Rạch Miễu vỡ òa trước trận chung kết đỉnh cao"),
            _slot("sentence", 2, [_url(TT_VB_NAM_3), _url(DT_VB_NAM_1)], "Tuổi Trẻ / Dân Trí", "Đội nam Quân đội thắng nhanh hai ván đầu 25-23 và 25-10"),
            _slot("sentence", 3, [_url(TT_VB_NAM_1), _url(TT_VB_NAM_2)], "Tuổi Trẻ", "Nguyễn Văn Quốc Duy dẫn dắt màn ngược dòng cân bằng 2-2"),
            _slot("sentence", 4, [_url(DT_VB_NAM_1), _url(TT_VB_NAM_3)], "Dân Trí / Tuổi Trẻ", "Chiến thắng 15-10 ở ván năm mang về HCV lịch sử cho Công an Nhân dân"),
        ],
    },
    {
        "id": 16,
        "group": "BÓNG CHUYỀN VIỆT NAM",
        "title": "Bóng chuyền nữ Quân đội đánh bại Hà Nội 3-1, bảo vệ thành công ngôi hậu Đại hội lần thứ năm",
        "summary": (
            "Cũng trong chiều 11 tháng 12 tại Nhà thi đấu Rạch Miễu, trận chung kết bóng chuyền nữ Đại hội Thể thao toàn quốc 2026 là màn so tài kịch tính giữa Quân đội và Hà Nội. "
            "Dù để đội bóng Thủ đô vùng lên thắng lại ván hai với tỷ số 25-17 sau khi đã thua ván mở màn, các cô gái áo lính vẫn chứng tỏ bản lĩnh vượt trội ở thời điểm then chốt. "
            "Bằng lối chơi gắn kết và khả năng phòng thủ chắc chắn, đội Quân đội thắng tiếp hai ván sau với tỷ số 25-22 và 25-13 để ấn định thắng lợi chung cuộc 3-1. "
            "Kết quả này giúp bóng chuyền nữ Quân đội kéo dài chuỗi sáu kỳ liên tiếp vào chung kết và lần thứ năm giành huy chương vàng."
        ),
        "source": "Tuổi Trẻ / Thanh Niên / Dân Trí",
        "news_source": "TUỔI TRẺ / THANH NIÊN",
        "credit": "Thanh Niên / Tuổi Trẻ",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(TN_VB_NU_1), _url(TT_VB_NU_1)], "Thanh Niên / Tuổi Trẻ", "Bóng chuyền nữ Quân đội bảo vệ thành công HCV Đại hội 2026"),
            _slot("sentence", 1, [_url(TT_VB_NU_2), _url(TN_VB_NU_1)], "Tuổi Trẻ / Thanh Niên", "Trận chung kết bóng chuyền nữ giữa Quân đội và Hà Nội tại Rạch Miễu"),
            _slot("sentence", 2, [_url(TT_VB_NU_3), _url(TT_VB_NU_2)], "Tuổi Trẻ", "Hà Nội thắng lại ván hai 25-17 nhưng không thể lật ngược thế cờ"),
            _slot("sentence", 3, [_url(TT_VB_NU_1), _url(TN_VB_NU_1)], "Tuổi Trẻ / Thanh Niên", "Các cô gái Quân đội thắng liền ván ba và ván bốn để khép lại trận đấu 3-1"),
            _slot("sentence", 4, [_url(TN_VB_NU_1), _url(TT_VB_NU_3)], "Thanh Niên / Tuổi Trẻ", "Chức vô địch Đại hội lần thứ năm trong sáu kỳ chung kết liên tiếp"),
        ],
    },
    {
        "id": 17,
        "group": "ĐẠI HỘI THỂ THAO 2026",
        "title": "Xót xa VĐV thể dục dụng cụ Nguyễn Phước Hải chấn thương nặng ở chung kết nhảy chống Đại hội 2026",
        "summary": (
            "Niềm vui chiến thắng của đoàn TP.HCM tại môn thể dục dụng cụ, đã bị phủ bóng bởi tai nạn đáng tiếc của vận động viên chủ lực Nguyễn Phước Hải trong ngày 11 tháng 12. "
            "Trước khi bước vào phần thi chung kết đơn môn nhảy chống nam tại Nhà thi đấu Phú Thọ, Phước Hải vừa đóng góp lớn với hai tấm huy chương vàng nội dung toàn năng nam và đồng đội nam. "
            "Không may ở lượt nhảy thứ hai, anh gặp sự cố tiếp đất sai tư thế dẫn đến chấn thương nặng và nghi ngờ gãy xương đùi. "
            "Ban tổ chức cùng đội ngũ y tế lập tức hỗ trợ đưa Phước Hải đi cấp cứu kịp thời, trong sự tiếc nuối lớn của đồng đội và người hâm mộ."
        ),
        "source": "Thanh Niên / Lao Động / Tuổi Trẻ",
        "news_source": "THANH NIÊN / TUỔI TRẺ",
        "credit": "Thanh Niên / Tuổi Trẻ",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(TN_PHUOCHAI_1), _url(TT_PHUOCHAI_1)], "Thanh Niên / Tuổi Trẻ", "VĐV TDDC Nguyễn Phước Hải gặp chấn thương nặng ở chung kết nhảy chống"),
            _slot("sentence", 1, [_url(TT_PHUOCHAI_1), _url(TN_PHUOCHAI_2)], "Tuổi Trẻ / Thanh Niên", "Sự cố đáng tiếc xảy ra tại Nhà thi đấu Phú Thọ sáng 11 tháng 12"),
            _slot("sentence", 2, [_url(TT_TPHCM_TDDC), _url(TN_PHUOCHAI_2)], "Tuổi Trẻ / Thanh Niên", "Phước Hải trước đó vừa giành hai HCV toàn năng và đồng đội nam"),
            _slot("sentence", 3, [_url(TN_PHUOCHAI_1), _url(TT_PHUOCHAI_2)], "Thanh Niên / Tuổi Trẻ", "Pha tiếp đất lỗi ở lượt nhảy thứ hai khiến anh bị chấn thương nặng"),
            _slot("sentence", 4, [_url(TT_PHUOCHAI_2), _url(TN_PHUOCHAI_1)], "Tuổi Trẻ / Thanh Niên", "Đội ngũ y tế nhanh chóng sơ cứu và chuyển Phước Hải tới bệnh viện"),
        ],
    },
    {
        "id": 18,
        "group": "BILLIARDS CAROM 3 BĂNG",
        "title": "Trần Thanh Lực ngược dòng không tưởng trước Eddy Merckx, cùng Trần Quyết Chiến tạo bán kết toàn Việt Nam",
        "summary": (
            "Billiards carom 3 băng Việt Nam vừa trải qua đêm thi đấu thăng hoa tại chặng World Cup Hurghada 2026 ở Ai Cập, khi chắc chắn có một đại diện góp mặt ở chung kết. "
            "Ở vòng 16 cơ thủ và tứ kết diễn ra đêm 11 rạng sáng 12 tháng 12, Trần Thanh Lực liên tiếp tạo địa chấn. "
            "Anh vượt qua số một thế giới Cho Myung-woo với tỷ số 50-49, rồi bị tượng đài người Bỉ Eddy Merckx dẫn trước tới 6-26. "
            "Không bỏ cuộc, cơ thủ Việt Nam tung sê-ri 15 điểm để san bằng cách biệt, trước khi thắng ngược 50-41 chỉ sau 17 lượt cơ. "
            "Ở nhánh đấu cùng chiều, Trần Quyết Chiến cũng lần lượt thắng Roland Forthomme 50-25 và vượt qua đồng hương Chiêm Hồng Thái 50-44 để hẹn gặp Thanh Lực ở bán kết."
        ),
        "source": "Thanh Niên / Thể Thao Văn Hóa / Thể Thao 247",
        "news_source": "THANH NIÊN / THỂ THAO 247",
        "credit": "Thanh Niên",
        "voice_preset": "secondary",
        "sentence_charts": {
            "4": {
                "kind": "split_contrast",
                "kicker": "WORLD CUP BILLIARDS HURGHADA 2026 • TỨ KẾT",
                "title": "Hai cơ thủ Việt Nam hẹn nhau ở bán kết, chắc suất chung kết",
                "left_title": "TRẦN THANH LỰC",
                "left_value": "THẮNG 50-41",
                "left_sub": "Bị Eddy Merckx dẫn 6-26, tung sê-ri 15 điểm thắng sau 17 lượt cơ",
                "left_color": "#06B6D4",
                "right_title": "TRẦN QUYẾT CHIẾN",
                "right_value": "THẮNG 50-44",
                "right_sub": "Hạ Forthomme 50-25 (1/8) rồi vượt qua Chiêm Hồng Thái ở tứ kết",
                "right_color": "#F59E0B",
                "exit_fx": "slide_left_blur",
            },
        },
        "slots": [
            _slot("title", 0, [_url(TN_BILLIARDS_LUC), _url(TN_BILLIARDS_CHIEN)], "Thanh Niên", "Trần Thanh Lực và Trần Quyết Chiến tạo bán kết toàn Việt Nam ở Ai Cập"),
            _slot("sentence", 1, [_url(TN_BILLIARDS_LUC_2), _url(TN_BILLIARDS_CHIEN_2)], "Thanh Niên", "Billiards Việt Nam chắc chắn góp mặt ở chung kết World Cup Hurghada"),
            _slot("sentence", 2, [_url(TN_BILLIARDS_LUC), _url(TN_BILLIARDS_LUC_2)], "Thanh Niên", "Trần Thanh Lực liên tiếp tạo địa chấn trước các cơ thủ hàng đầu"),
            _slot("sentence", 3, [_url(TN_BILLIARDS_LUC_2), _url(TN_BILLIARDS_LUC)], "Thanh Niên", "Thanh Lực thắng số 1 thế giới 50-49 rồi bị Eddy Merckx dẫn 6-26"),
            _slot("sentence", 4, [_url(TN_BILLIARDS_LUC), _url(TN_BILLIARDS_LUC_2)], "Thanh Niên", "Sê-ri 15 điểm giúp Thanh Lực thắng ngược huyền thoại Bỉ 50-41"),
            _slot("sentence", 5, [_url(TN_BILLIARDS_CHIEN), _url(TN_BILLIARDS_CHIEN_2)], "Thanh Niên", "Trần Quyết Chiến thắng Forthomme và Chiêm Hồng Thái để vào bán kết"),
        ],
    },
    {
        "id": 19,
        "group": "BÓNG ĐÁ VIỆT NAM",
        "title": "Nóng: Liên đoàn Bóng đá Việt Nam đạt thỏa thuận gia hạn hợp đồng với HLV Kim Sang-sik đến năm 2028",
        "summary": (
            "Chiều 11 tháng 12, Liên đoàn Bóng đá Việt Nam chính thức xác nhận đã đạt được sự đồng thuận cơ bản, về việc gia hạn hợp đồng với huấn luyện viên trưởng Kim Sang-sik. "
            "Theo nguồn tin từ báo chí trong nước và khu vực, bản hợp đồng mới dự kiến có thời hạn kéo dài đến hết năm 2028, hướng tới hàng loạt đấu trường quan trọng. "
            "Những mục tiêu trọng tâm trong giai đoạn mới bao gồm vòng chung kết Asian Cup, giải vô địch Đông Nam Á ASEAN Cup 2028 và chiến dịch vòng loại World Cup 2030. "
            "Quyết định giữ chân nhà cầm quân người Hàn Quốc được xem là phần thưởng xứng đáng sau hai chức vô địch ASEAN Cup, huy chương vàng SEA Games 33 và huy chương đồng U23 châu Á 2026."
        ),
        "source": "Thanh Niên / Dân Trí / Lao Động / VnExpress",
        "news_source": "THANH NIÊN / DÂN TRÍ",
        "credit": "Thanh Niên / Dân Trí / Tuổi Trẻ",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(TN_KIM_1), _url(DT_KIM_1)], "Thanh Niên / Dân Trí", "VFF đạt thỏa thuận gia hạn hợp đồng với HLV Kim Sang-sik đến năm 2028"),
            _slot("sentence", 1, [_url(DT_KIM_1), _url(TN_KIM_2)], "Dân Trí / Thanh Niên", "Hai bên thống nhất tiếp tục gắn bó sau giai đoạn thành công rực rỡ"),
            _slot("sentence", 2, [_url(TT_KIM_1), _url(TN_KIM_1)], "Tuổi Trẻ / Thanh Niên", "Hợp đồng mới kéo dài tới năm 2028 nhận sự quan tâm từ báo Đông Nam Á"),
            _slot("sentence", 3, [_url(TN_KIM_2), _url(DT_KIM_1)], "Thanh Niên / Dân Trí", "Hướng tới Asian Cup, ASEAN Cup 2028 và vòng loại World Cup 2030"),
            _slot("sentence", 4, [_url(TN_KIM_1), _url(TT_KIM_1)], "Thanh Niên / Tuổi Trẻ", "Bảng thành tích ấn tượng giúp ông Kim mở ra chương mới cùng tuyển Việt Nam"),
        ],
    },
    {
        "id": 20,
        "group": "V-LEAGUE 2026-2027",
        "title": "Hà Nội FC đè bẹp Thể Công Viettel 3-0 ở derby Thủ đô, vươn lên nhì bảng V-League",
        "summary": (
            "Tối 11 tháng 12 trên sân Hàng Đẫy, trận derby Thủ đô thuộc vòng 11 V-League 2026-2027 đã khép lại với chiến thắng áp đảo 3-0 nghiêng về phía Hà Nội FC trước Thể Công Viettel. "
            "Yuval Sade mở tỷ số ở phút bù giờ hiệp một bằng cú sút xa đẹp mắt, trước khi Nguyễn Hai Long và Nguyễn Văn Tùng lần lượt lập công trong hiệp hai từ hai pha kiến tạo của Tournaire. "
            "Kết quả thuyết phục giúp đoàn quân của huấn luyện viên Harry Kewell lần đầu tiên ở mùa giải này, vươn lên vị trí thứ hai trên bảng xếp hạng với 21 điểm. "
            "Trái lại, thất bại nặng nề khiến Thể Công Viettel tiếp tục lún sâu vào chuỗi khủng hoảng phong độ ở giai đoạn giữa mùa."
        ),
        "source": "Thanh Niên / VnExpress / Hà Nội Mới / Thể Thao Văn Hóa",
        "news_source": "THANH NIÊN / VNEXPRESS",
        "credit": "Thanh Niên / Tuổi Trẻ",
        "voice_preset": "secondary",
        "sentence_charts": {
            "2": {
                "kind": "match_scoreboard",
                "league": "VÒNG 11 V-LEAGUE 2026-2027 • HÀNG ĐẪY",
                "title": "Hà Nội FC thắng đậm derby Thủ đô, áp sát ngôi đầu bảng",
                "venue": "SÂN HÀNG ĐẪY, HÀ NỘI",
                "status": "KẾT THÚC",
                "home": {"name": "Thể Công Viettel", "score": 0, "color": "#EF4444", "note": "Tiếp tục lún sâu vào chuỗi khủng hoảng phong độ"},
                "away": {"name": "Hà Nội FC", "score": 3, "color": "#06B6D4", "note": "Thầy trò HLV Harry Kewell vươn lên nhì bảng (21 điểm)"},
                "events": [
                    {"minute": "45+1'", "player": "Yuval Sade sút xa mở tỷ số", "team": "Hà Nội FC"},
                    {"minute": "60'", "player": "Nguyễn Hai Long nhân đôi cách biệt", "team": "Hà Nội FC"},
                    {"minute": "73'", "player": "Nguyễn Văn Tùng đánh đầu ấn định 3-0", "team": "Hà Nội FC"},
                ],
                "exit_fx": "clip_wipe_left",
            },
        },
        "slots": [
            _slot("title", 0, [_url(TN_HNFC_1), _url(TT_HNFC_1)], "Thanh Niên / Tuổi Trẻ", "Hà Nội FC thắng đậm Thể Công Viettel 3-0 trên sân Hàng Đẫy"),
            _slot("sentence", 1, [_url(TN_HNFC_2), _url(TN_HNFC_1)], "Thanh Niên", "Derby Thủ đô diễn ra sôi động ở trận đấu sớm vòng 11 V-League"),
            _slot("sentence", 2, [_url(TT_HNFC_1), _url(TN_HNFC_1)], "Tuổi Trẻ / Thanh Niên", "Yuval Sade, Hai Long và Văn Tùng ghi liền ba bàn thắng cho Hà Nội FC"),
            _slot("sentence", 3, [_url(TN_HNFC_3), _url(TN_HNFC_2)], "Thanh Niên", "HLV Harry Kewell đưa đội bóng Thủ đô lần đầu vươn lên nhì bảng với 21 điểm"),
            _slot("sentence", 4, [_url(TN_HNFC_2), _url(TT_HNFC_1)], "Thanh Niên / Tuổi Trẻ", "Thể Công Viettel đối diện áp lực nặng nề sau thất bại 0-3"),
        ],
    },
    {
        "id": 21,
        "group": "V-LEAGUE 2026-2027",
        "title": "Thép Xanh Nam Định đánh bại Sông Lam Nghệ An 2-0, chấm dứt chuỗi 10 trận bất bại của đối thủ",
        "summary": (
            "Ở trận đấu diễn ra cùng tối 11 tháng 12 trên sân Thiên Trường, đội đầu bảng Thép Xanh Nam Định đã khẳng định sức mạnh bằng chiến thắng 2-0 trước hiện tượng Sông Lam Nghệ An. "
            "Ngay phút thứ bảy, tiền vệ Caio Cesar chớp thời cơ đá bồi mở tỷ số và cởi áo ăn mừng, để lộ dòng thông điệp động viên con trai vừa trải qua ca phẫu thuật. "
            "Trước sức ép phản công của đội khách, thủ môn Trần Nguyên Mạnh thi đấu xuất thần với nhiều pha cứu thua quan trọng, trước khi Lý Công Hoàng Anh ấn định thắng lợi ở phút 73. "
            "Chiến thắng giúp Nam Định xây chắc ngôi đầu bảng với 24 điểm sau 11 vòng, đồng thời trở thành đội đầu tiên đánh bại được Sông Lam Nghệ An từ đầu giải."
        ),
        "source": "Thanh Niên / VnExpress / Dân Trí",
        "news_source": "THANH NIÊN / VNEXPRESS",
        "credit": "Thanh Niên / Tuổi Trẻ / Dân Trí",
        "voice_preset": "primary",
        "sentence_charts": {
            "3": {
                "kind": "match_scoreboard",
                "league": "VÒNG 11 V-LEAGUE 2026-2027 • THIÊN TRƯỜNG",
                "title": "Thép Xanh Nam Định xây chắc ngôi đầu bảng với 24 điểm",
                "venue": "SÂN THIÊN TRƯỜNG, NINH BÌNH",
                "status": "KẾT THÚC",
                "home": {"name": "Thép Xanh Nam Định", "score": 2, "color": "#06B6D4", "note": "Xây chắc ngôi đầu bảng (24 điểm sau 11 vòng)"},
                "away": {"name": "Sông Lam Nghệ An", "score": 0, "color": "#F59E0B", "note": "Đứt mạch 10 trận bất bại liên tiếp từ đầu mùa"},
                "events": [
                    {"minute": "7'", "player": "Caio Cesar đá bồi mở tỷ số", "team": "Nam Định"},
                    {"minute": "73'", "player": "Lý Công Hoàng Anh ấn định 2-0", "team": "Nam Định"},
                ],
                "exit_fx": "zoom_dissolve",
            },
        },
        "slots": [
            _slot("title", 0, [_url(TN_ND_1), _url(TT_ND_CAIO)], "Thanh Niên / Tuổi Trẻ", "Nam Định thắng SLNA 2-0 để xây chắc ngôi đầu V-League"),
            _slot("sentence", 1, [_url(DT_ND_1), _url(TN_ND_1)], "Dân Trí / Thanh Niên", "Đội chủ sân Thiên Trường cắt đứt mạch 10 trận bất bại của SLNA"),
            _slot("sentence", 2, [_url(TT_ND_CAIO), _url(TN_ND_1)], "Tuổi Trẻ / Thanh Niên", "Caio Cesar ăn mừng đầy cảm xúc dành tặng con trai sau bàn mở tỷ số"),
            _slot("sentence", 3, [_url(TN_ND_2), _url(DT_ND_1)], "Thanh Niên / Dân Trí", "Thủ môn Nguyên Mạnh tỏa sáng trước khi Hoàng Anh ghi bàn phút 73"),
            _slot("sentence", 4, [_url(TN_ND_1), _url(TN_ND_2)], "Thanh Niên", "Nam Định dẫn đầu V-League với 24 điểm, hơn Hà Nội FC ba điểm"),
        ],
    },
    {
        "id": 22,
        "group": "BÓNG ĐÁ VIỆT NAM",
        "title": "FIFA phê duyệt danh sách trọng tài Việt Nam năm 2027: Bổ sung ba gương mặt mới, tăng quân số VAR",
        "summary": (
            "Ngày 11 tháng 12, Liên đoàn Bóng đá Việt Nam cho biết FIFA đã chính thức thông qua danh sách trọng tài quốc tế của Việt Nam, làm nhiệm vụ trong năm 2027. "
            "Điểm sáng đáng chú ý nhất là việc bóng đá Việt Nam có thêm ba nhân tố mới, được cấp chứng chỉ quốc tế ở các hạng mục điều hành chuyên môn. "
            "Cụ thể, trọng tài Phạm Thanh Lăng lần đầu góp mặt ở nhóm trợ lý trọng tài, trong khi hai gương mặt Nghiêm Bá Trí và Bùi Thị Thu Trang được bổ sung vào đội ngũ trọng tài video VAR. "
            "Nhờ bước tiến này, lực lượng trọng tài VAR chuẩn FIFA của Việt Nam nâng lên bốn người, bên cạnh hai cái tên giàu kinh nghiệm là Ngô Duy Lân và Nguyễn Trung Hậu."
        ),
        "source": "Thanh Niên / Tuổi Trẻ / Nhân Dân / VFF",
        "news_source": "THANH NIÊN / TUỔI TRẺ / VFF",
        "credit": "Thanh Niên / Tuổi Trẻ",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(TT_REF_BATRI), _url(TN_REF_2)], "Tuổi Trẻ / Thanh Niên", "FIFA phê duyệt danh sách trọng tài quốc tế Việt Nam năm 2027"),
            _slot("sentence", 1, [_url(TN_REF_2), _url(TT_REF_BATRI)], "Thanh Niên / Tuổi Trẻ", "Bóng đá Việt Nam ghi nhận bước tiến mới ở đội ngũ trọng tài FIFA"),
            _slot("sentence", 2, [_ddgs("football referee VAR monitor"), _url(TT_REF_BATRI)], "Thanh Niên", "Ba gương mặt mới góp mặt vào danh sách điều hành quốc tế 2027"),
            _slot("sentence", 3, [_url(TT_REF_BATRI), _url(TN_REF_2)], "Tuổi Trẻ / Thanh Niên", "Các trọng tài Việt Nam đạt chuẩn FIFA và VAR năm 2027"),
            _slot("sentence", 4, [_url(TN_REF_2), _ddgs("football referee pitch whistle")], "Thanh Niên", "Việt Nam chính thức sở hữu bốn trọng tài VAR chuẩn FIFA từ năm 2027"),
        ],
    },

    # ═══════════════ CỤM 3: CÁC TIN THỂ THAO KHÁC (23 — COVERFLOW 3D) ═══════════════
    {
        "id": 23,
        "group": "CÁC TIN THỂ THAO KHÁC",
        "title": "Điểm nhanh các tin thể thao đáng chú ý khác",
        "title_voice_preset": "primary",
        "spoken_title": "Đó là 22 tin thể thao nổi bật nhất hôm nay. Tiếp theo đây, mời quý vị cùng điểm nhanh các tin thể thao bên lề đáng chú ý khác.",
        "summary": (
            "Trên đường đua Formula 1, phiên điều trần vụ McLaren kháng cáo án phạt năm giây của Lando Norris tại Abu Dhabi đã diễn ra ngày 11 tháng 12. "
            "Tuy nhiên, FIA quyết định lùi thời điểm ra phán quyết cuối cùng sang ngày 12 tháng 12, khi vị trí thứ ba đồng đội trị giá 7,7 triệu bảng trước Red Bull vẫn còn bỏ ngỏ. "
            "Cùng ngày, cơ quan này cũng yêu cầu liên đoàn ô tô Nga đóng cửa các văn phòng tại vùng lãnh thổ Ukraine. "
            "Ở loạt trận sớm bóng đá châu Âu rạng sáng 12 tháng 12, Schalke 04 đánh bại Hamburger 3-1 trên sân khách tại Bundesliga nhờ các bàn thắng của Kenan Karaman, Moussa Sylla và Hwang Hee-chan. "
            "Tại Serie A, Frosinone thắng kịch tính Udinese 3-2 bằng pha lập công phút bù giờ thứ ba của Ilario Monterisi, còn tại La Liga và Ligue 1, Elche hòa Sevilla 0-0 trong lúc Auxerre hòa Toulouse 1-1. "
            "Tại giải vô địch nữ Anh WSL, Arsenal thắng đậm Everton 4-1 trên sân Goodison Park nhờ cú đúp của Alessia Russo trong trận đầu tiên sau khi chia tay huấn luyện viên Renee Slegers. "
            "Ở giải hạng Nhất Anh, Bolton thắng Wrexham 1-0 khiến huấn luyện viên Phil Parkinson bức xúc chỉ trích trọng tài. "
            "Trong khi đó, câu lạc bộ Coventry gửi đơn khiếu nại lên Ngoại hạng Anh về sự cố chậm giờ bóng lăn trong trận gặp Man Utd tuần trước. "
            "Tại giải phi tiêu Vô địch Thế giới 2027 ở London, đương kim vô địch Luke Littler khởi đầu suôn sẻ bằng chiến thắng 3-0 trước Christian Kist. "
            "Ở đấu trường bóng bầu dục châu Âu Champions Cup, Northampton thắng Stade Francais tại Paris nhờ sáu lần ghi try và Glasgow Warriors hạ Pau với cú hat-trick của Gregor Hiddleston. "
            "Cùng lúc đó, tòa án Anh bác hơn 500 đơn kiện bồi thường chấn thương não nhắm vào cơ quan quản lý bóng bầu dục, còn tại giải NFL, Minnesota Vikings thắng sát nút New England Patriots 10-9. "
            "Quay về thể thao trong nước, ông Trần Quốc Tuấn chính thức được giới thiệu ứng cử chức Chủ tịch VFF khóa X cho đại hội ngày 26 tháng 1 năm 2027. "
            "Ngoài ra, câu lạc bộ Công an TP.HCM cũng được AFF chấp thuận trở lại sân nhà Thống Nhất tại Shopee Cup sau chín tháng thi đấu nhờ sân khác. "
            "Khép lại bản tin, giải pickleball VTV Cup 2026 đã khai mạc tại Hà Nội từ ngày 11 đến 13 tháng 12, với 856 vận động viên tranh tài tổng thưởng hơn 1 tỷ đồng. "
            "Vào lúc 18 giờ tối nay 12 tháng 12 tại vòng 11 V-League, câu lạc bộ TP.Đồng Nai của huấn luyện viên Nguyễn Việt Thắng sẽ tiếp đón đối thủ mạnh Ninh Bình."
        ),
        "source": "BBC Sport / Sky Sports / The Guardian / Thanh Niên / Tuổi Trẻ / VnExpress",
        "news_source": "TỔNG HỢP QUỐC TẾ & VIỆT NAM",
        "credit": "BBC Sport / Sky Sports / The Guardian / Thanh Niên / Tuổi Trẻ",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(GUIM_LITTLER), _url(TN_PICK_VTV)], "The Guardian / Thanh Niên", "Điểm nhanh các tin thể thao bên lề đáng chú ý khác"),
            _slot("sentence", 1, [_ddgs("Lando Norris McLaren F1 Abu Dhabi"), _ddgs("FIA Formula 1 stewards paddock")], "BBC Sport / F1", "Phiên điều trần vụ McLaren kháng cáo án phạt của Lando Norris"),
            _slot("sentence", 2, [_ddgs("McLaren Formula 1 race car 2026")], "Formula 1", "FIA lùi phán quyết sang ngày 12/12 trước cuộc đua với Red Bull"),
            _slot("sentence", 3, [_ddgs("FIA Formula 1 motorsport office")], "BBC Sport", "FIA yêu cầu liên đoàn ô tô Nga đóng cửa các văn phòng tại Ukraine"),
            _slot("sentence", 4, [_ddgs("Schalke 04 Bundesliga celebration"), _ddgs("Hamburger SV Bundesliga stadium")], "Bundesliga", "Schalke 04 đánh bại Hamburger 3-1 trên sân khách tại Bundesliga"),
            _slot("sentence", 5, [_ddgs("Frosinone Serie A football celebration"), _ddgs("Sevilla La Liga football match")], "Serie A / La Liga", "Frosinone hạ Udinese 3-2 phút bù giờ, Elche hòa Sevilla và Auxerre hòa Toulouse"),
            _slot("sentence", 6, [_url(SKY_ARS_WSL), _ddgs("Arsenal Women Goodison Park WSL")], "Sky Sports", "Arsenal thắng đậm Everton 4-1 ở giải nữ WSL với cú đúp của Alessia Russo"),
            _slot("sentence", 7, [_url(SKY_BOLTON)], "Sky Sports", "Bolton thắng Wrexham 1-0 tại giải hạng Nhất Anh"),
            _slot("sentence", 8, [_ddgs("Coventry City football match Championship")], "BBC Sport", "Coventry khiếu nại Man Utd về sự cố chậm giờ bóng lăn"),
            _slot("sentence", 9, [_ddgs("Luke Littler darts Ally Pally"), _url(GUIM_LITTLER)], "The Guardian / Sky Sports", "Luke Littler mở màn World Darts Championship bằng thắng lợi 3-0 trước Christian Kist"),
            _slot("sentence", 10, [_url(SKY_NORTHAMPTON), _ddgs("Glasgow Warriors rugby Champions Cup")], "Sky Sports / BBC Sport", "Northampton và Glasgow Warriors thắng lớn tại cúp bóng bầu dục Champions Cup"),
            _slot("sentence", 11, [_ddgs("Minnesota Vikings NFL football"), _ddgs("New England Patriots NFL")], "BBC Sport", "Tòa án Anh bác hơn 500 đơn kiện chấn thương não; Vikings thắng Patriots 10-9"),
            _slot("sentence", 12, [_url(TN_TQT)], "Thanh Niên", "Ông Trần Quốc Tuấn được giới thiệu ứng cử Chủ tịch VFF khóa X"),
            _slot("sentence", 13, [_url(TT_CATPHCM)], "Tuổi Trẻ", "CLB Công an TP.HCM trở lại sân nhà Thống Nhất tại Shopee Cup"),
            _slot("sentence", 14, [_url(TN_PICK_VTV)], "Thanh Niên", "Khai mạc giải pickleball VTV Cup 2026 với 856 vận động viên"),
            _slot("sentence", 15, [_url(TN_DONGNAI)], "Thanh Niên", "CLB TP.Đồng Nai tiếp đón Ninh Bình lúc 18 giờ tối 12/12 ở vòng 11 V-League"),
        ],
    },
]
