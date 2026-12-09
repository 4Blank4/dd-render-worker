# -*- coding: utf-8 -*-
"""
daily_09_12_data.py — Dữ liệu kịch bản & kế hoạch hình ảnh bản tin 16:9 ngày 09.12.2026
Tuân thủ quy chuẩn:
  - Mở đầu (00): Shutter Trailer (intro_mode='shutter_trailer')
    & Thoại Open-Loop Hook (22–28s, Zero-Spoiler, post_pause_sec=0.75)
  - 22 bản tin chính độc lập (01–22): Thế giới & Tin nóng trước (01–14) -> Việt Nam & Khu vực sau (15–22),
    1 sự kiện / 1 vấn đề = 1 tin (Anti-Bundling), luân phiên Nam/Nữ
  - Mục 23 (CÁC TIN THỂ THAO KHÁC): Câu liên kết giọng Nam -> Giọng Nữ Ngọc Huyền điểm nhanh 10 tin bên lề (coverflow_3d)
  - Thị giác v2.5 chống khuôn mẫu: gắn `sentence_charts` có chọn lọc cho 11 tin giàu số liệu/quote nhất,
    11 tin còn lại giữ thuần ảnh báo chí đa tầng
  - Tin 11 (Frehiwot Gesese qua đời): áp dụng Memorial Grayscale trong prepare_daily_09_12.py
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


# ── URL ảnh báo chí sạch HD 08.12 – 09.12.2026 (Việt Nam & Thế giới) ──

# Tin 01: Barcelona 2-1 Man City
SKY_BAR_MCI = "https://e0.365dm.com/26/12/1920x1080/skysports-raphinha-barcelona_7428276.jpg?20261208215953"
BBC_BAR_MCI = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/27cd/live/d8ee4230-f35c-11f1-afd8-5f9a3bc45b86.jpg"
GUA_BAR_MCI = "https://i.guim.co.uk/img/media/257e63895936f9d09de46e41955f49badf9a8a3f/105_0_2118_1694/master/2118.jpg?width=1200&dpr=1&s=none&crop=none"
TN_BAR_MCI = "https://images2.thanhnien.vn/528068263637045248/2026/12/8/2026-12-08t203727z1847764841up1emc81ladixrtrmadp3soccer-champions-bar-mci-17967645924601242205163.jpg"
DT_BAR_MCI_1 = "https://cdnphoto.dantri.com.vn/8NPLJglG-kSZ8bU3nURP8DVemPE=/zoom/1200_630/2026/12/09/barca1-1796769876518.jpg"
DT_BAR_MCI_2 = "https://cdnphoto.dantri.com.vn/SQOlAn0d6pM_x3h2GcTuBX2Rypk=/zoom/1200_630/2026/12/09/haaland-1796769877100.jpg"
VNE_BAR_MCI_1 = "https://i1-thethao.vnecdn.net/2026/12/09/a-nh-ma-n-hi-nh-lu-c-179676892-7133-9131-1796768932.png?w=1200&h=675&q=100&dpr=1&fit=crop&s=ExF_vleOJk-_759k6EMSOw"
VNE_BAR_MCI_2 = "https://i1-thethao.vnecdn.net/2026/12/09/A-nh-ma-n-hi-nh-2026-12-09-lu-9236-1856-1796768830.png?w=1020&h=0&q=100&dpr=1&fit=crop&s=9Cj2n9-SMx9qPQtx9rgb7Q"

# Tin 02: Bayern Munich 3-5 Slavia Prague
TT_BAYERN_1 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/9/kimmich-bayern-munich-2-edit-1796777210966536587188.png"
TT_BAYERN_2 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/8/bayern-1-17967688343171356011852.jpg"
TT_BAYERN_3 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/8/4826-17967688858882071972912.jpg"
VNE_BAYERN_1 = "https://i1-thethao.vnecdn.net/2026/12/09/a-nh-ma-n-hi-nh-lu-c-179677101-7275-3083-1796771213.png?w=1200&h=675&q=100&dpr=1&fit=crop&s=KdP3eodgrvB4iyVm4iaxbw"
VNE_BAYERN_2 = "https://i1-thethao.vnecdn.net/2026/12/09/A-nh-ma-n-hi-nh-2026-12-09-lu-6556-7111-1796771213.png?w=1020&h=0&q=100&dpr=1&fit=crop&s=bCTbGgq-n77QC5bXZcR9BA"
DT_BAYERN_1 = "https://cdnphoto.dantri.com.vn/r-EAhLpJSHkXoTDI4n10dxLr9W8=/zoom/1200_630/2026/12/09/images-21-cropped-cropped-1796777740360.jpg"

# Tin 03: Man Utd 1-1 RB Leipzig
SKY_MU_BRUNO = "https://e1.365dm.com/26/12/1920x1080/skysports-man-utd-bruno-fernandes_7428207.jpg?20261208204557"
SKY_MU_HEAVEN = "https://e0.365dm.com/26/12/1920x1080/skysports-ayden-heaven-man-utd_7428296.jpg?20261208221413"
BBC_MU_LEIPZIG = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/ac37/live/fa26b740-f35f-11f1-99a1-253766e7ad8b.jpg"
GUA_MU_HEAVEN = "https://i.guim.co.uk/img/media/d4c35b16e55f762df194a2f88796d664a7d64a11/427_0_3782_3025/master/3782.jpg?width=1200&dpr=1&s=none&crop=none"
TT_MU_MOUNT = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/8/mason-mount-manchester-united-celebrates-1128439743-1796767805473447381177.jpg"
TT_MU_BAKU = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/8/2026-rb-leipzigs-ridle-baku-1128447589-1796767454398199021612.jpg"
VNE_MU_1 = "https://i1-thethao.vnecdn.net/2026/12/09/man-utd-1796767126-9914-1796767131.jpg?w=1200&h=675&q=100&dpr=1&fit=crop&s=qGveQrHC6Fhwfc2VmIhRzw"
DT_MU_1 = "https://cdnphoto.dantri.com.vn/DqG5Xk9Gzs-ZulTY36GQd9IfqNk=/zoom/1200_630/2026/12/09/man-utd-2-cropped-1796770867314.jpg"

# Tin 04: Aston Villa 1-1 PSG
SKY_VILLA_PSG = "https://e0.365dm.com/26/12/1920x1080/skysports-psg-villa_7428282.jpg?20261208220438"
GUA_VILLA_PSG = "https://i.guim.co.uk/img/media/e02976ce61262dd57740a5b983c7b1143c685807/364_0_2667_2133/master/2667.jpg?width=1200&dpr=1&s=none&crop=none"
VNE_VILLA_PSG_1 = "https://i1-thethao.vnecdn.net/2026/12/09/a-nh-ma-n-hi-nh-lu-c-179677285-5274-5222-1796772871.png?w=1200&h=675&q=100&dpr=1&fit=crop&s=BykeNGkvwJYpz1Xf3-hPeQ"
VNE_VILLA_PSG_2 = "https://i1-thethao.vnecdn.net/2026/12/09/A-nh-ma-n-hi-nh-2026-12-09-lu-8770-9211-1796772871.png?w=1020&h=0&q=100&dpr=1&fit=crop&s=EY6eIpA4xv1acFXOWT4oSA"
DT_VILLA_PSG = "https://cdnphoto.dantri.com.vn/4oS254SJVmzvqgswzTTEET6Abu4=/zoom/1200_630/2026/12/09/i-edited-1796777662776.jpg"

# Tin 05: Al Nassr 3-1 Al Gharafa & Ronaldo
VNE_RON_1 = "https://i1-thethao.vnecdn.net/2026/12/09/rakan-jpeg-1796765395-4738-1796765561.jpg?w=1200&h=675&q=100&dpr=1&fit=crop&s=7VI8kfgbFDTJZ7whYCHlkw"
VNE_RON_2 = "https://i1-thethao.vnecdn.net/2026/12/09/rakan-jpeg-1796765528-3804-1796765561.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=XwZzvLDvCdfvv9E1hq1ElA"
VNE_RON_3 = "https://iv1.vnecdn.net/thethao/images/web/2026/12/09/dan-em-om-mat-sau-khi-tranh-ghi-ban-cua-ronaldo-1796765401.jpg?w=0&h=0&q=100&dpr=1&fit=crop&s=yKHEGS3IqPePqWPbWmP9_w"
TT_RON_1 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/8/ronaldo-al-nassr-afc-17967660364691898613177.jpg"
TT_RON_2 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/8/hzctugjxqaaeps-1796766635792882224006.jpg"

# Tin 06: Ván 12 Vua cờ Thế giới 2026 (Sindarov vs Gukesh)
GUA_CHESS_12A = "https://i.guim.co.uk/img/media/1031a0ffdf43812f23821544039341918d8afa2f/801_0_6880_5504/master/6880.jpg?width=1200&dpr=1&s=none&crop=none"
GUA_CHESS_12B = "https://i.guim.co.uk/img/media/7507ac56c4fcb4907ed4c5d0d5ad7da68a837cb6/1182_0_6560_5251/master/6560.jpg?width=1200&dpr=1&s=none&crop=none"
TT_CHESS_GUKESH = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/8/93637680333590962042743343320033915340577568n11zon-17966959542231898318722-79-0-749-1280-crop-1796696275032270124610.jpg"

# Tin 07: Declan Rice gia hạn hợp đồng Arsenal đến 2031
BBC_RICE = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/0326/live/81362550-f279-11f1-afc8-1fa1277e7603.jpg"
GUA_RICE = "https://i.guim.co.uk/img/media/e4e87c3a53bc41227eeb6820dd961ac8f0c6d4f7/995_509_6180_4944/master/6180.jpg?width=1200&dpr=1&s=none&crop=none"

# Tin 08: McLaren kháng cáo FIA vụ phạt Lando Norris (7,7 triệu bảng)
BBC_MCL_NORRIS = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/b31d/live/65cd4380-f345-11f1-85b3-b3e77eab7443.jpg"
SKY_MCL_NORRIS = "https://e0.365dm.com/26/12/1920x1080/skysports-lando-norris-mclaren_7424261.jpg?20261204142209"
GUA_F1_2027 = "https://i.guim.co.uk/img/media/c6fafa875794beb7f4d71470b20cf58cf3670efa/22_0_4897_3918/master/4897.jpg?width=1200&dpr=1&s=none&crop=none"

# Tin 09: Ruben Amorim bay cao cùng AC Milan (kỷ lục 74 năm)
VNE_AMORIM_1 = "https://i1-thethao.vnecdn.net/2026/12/08/amorim-1796735206-9783-1796736060.jpg?w=1200&h=675&q=100&dpr=1&fit=crop&s=2Rad-W2OUWMzp5pGhdwKIg"
VNE_AMORIM_2 = "https://i1-thethao.vnecdn.net/2026/12/08/amorim-1796735201-1949-1796736060.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=ykDNWWhK2e4cUz57hx0smA"
VNE_AMORIM_3 = "https://i1-thethao.vnecdn.net/2026/12/08/amorim-milan-3115-1796736060.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=b72_p9ilhyJl5QMGQ04mPA"
VNE_AMORIM_MODRIC = "https://i1-thethao.vnecdn.net/2026/12/08/Modric-6836-1796736060.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=DpalJaSFsHBApN-iOBigEg"

# Tin 10: Mourinho trêu Man City & bảo vệ Vinicius trước đại chiến Arsenal
SKY_MOURINHO = "https://e2.365dm.com/26/12/1920x1080/skysports-jose-mourinho-real-madrid_7428367.jpg?20261208225644"
VNE_VINI_1 = "https://i1-thethao.vnecdn.net/2026/12/08/vinicius-1796727089-5476-1796727755.jpg?w=1200&h=675&q=100&dpr=1&fit=crop&s=qSBBVRqzE_4RNbgg2K1f2Q"
VNE_VINI_2 = "https://i1-thethao.vnecdn.net/2026/12/08/Vinicius-8239-1796727755.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=8yfeXgotL3chvwEWdd7PjQ"
VNE_VINI_3 = "https://i1-thethao.vnecdn.net/2026/12/08/AP26336712340469-4133-1796727755.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=BDJShGhdWDFt2q6vSfWNIA"

# Tin 11: Nữ VĐV Ethiopia Frehiwot Gesese bị sát hại (Grayscale)
BBC_GESESE = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/62ed/live/89169aa0-f2ad-11f1-b68f-dbee3135a29e.jpg"

# Tin 12: Lionel Messi trải lòng về nỗi đau mất cha
BBC_MESSI = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/6292/live/2deef6a0-f2d4-11f1-ab99-9f04c3706548.jpg"
VNE_MESSI_1 = "https://i1-thethao.vnecdn.net/2026/12/08/messi-1796696909-6385-1796697066.webp?w=1200&h=675&q=100&dpr=1&fit=crop&s=UOLU_r4VKm4g8xNbfluM4g"
VNE_MESSI_2 = "https://i1-thethao.vnecdn.net/2026/12/08/messi-1796696902-5227-1796697066.webp?w=1020&h=0&q=100&dpr=1&fit=crop&s=Vqu6gLU4dQeGVd0ND9efAA"
TT_MESSI = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/8/messi-edit-1796719665355894745376-108-220-1334-2560-crop-17967197365182004090657.png"
DT_MESSI = "https://cdnphoto.dantri.com.vn/XspHBp4QMHYdDoSz66clVh_Wcag=/thumb_w/1020/2026/12/08/messi3-1796733445366.jpg"

# Tin 13: Chủ tịch IOC Kirsty Coventry phản đối trừng phạt VĐV
BBC_COVENTRY = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/e7dc/live/fdc76a00-f325-11f1-99b6-a35a62fa4264.jpg"

# Tin 14: Tỷ phú Walmart dẫn đầu mua đội NBA Las Vegas 10,5 tỷ USD
# Dùng _ddgs chuẩn xác về Nancy Walton Laurie / NBA Las Vegas / T-Mobile Arena

# Tin 15: Đại hội Thể thao toàn quốc 2026 (TP.HCM 179 HCV, Hà Nội 154 HCV & Kỷ lục Cử tạ)
TT_DH_1 = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/8/1796300893473206641814440293842762258538871957165923b34c3b6dea1f33f74924e32b8501fdc-1796301153930933028080-123-0-1463-2560-crop-1796771177209211401228.jpg"
TN_DH_NUTRITION = "https://images2.thanhnien.vn/zoom/1200_630/528068263637045248/2026/12/8/tnw-img9163-1796743854952723224365-84-0-1334-2000-crop-17967454513451505277253.jpeg"

# Tin 16: Lê Quang Liêm giành HCV cờ nhanh đôi nam nữ
TT_LQL = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/8/le-quang-liem-1796740521855274624409.jpg"
TN_LQL = "https://images2.thanhnien.vn/zoom/1200_630/528068263637045248/2026/12/8/quang-liem-1796733697171709167509-30-0-566-1024-crop-1796739797623107287715.jpg"

# Tin 17: Xác định 4 cặp bán kết bóng chuyền nam nữ ngày 9/12
TN_VB_1 = "https://images2.thanhnien.vn/528068263637045248/2026/12/8/tnw-179671795489949514889221558536664951488922155853666f8efef8f6e69e95263b9913821f1287b-1796770612197165384023.jpg"
TN_VB_2 = "https://images2.thanhnien.vn/528068263637045248/2026/12/8/tnw-179654559320049514889221558536664951488922155853666a5acaaaa4a562bde9f317bdc068944cc-17967706119351711019002.jpg"
TT_VB_QD = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/8/quan-doi-17967293868962105675521-189-0-1366-2249-crop-1796729411230947689070.jpeg"
DT_VB = "https://cdnphoto.dantri.com.vn/wI61ZazQ8qjdpBcEQYLOS5NZHFA=/zoom/1200_630/2026/12/08/bongchuyennu2hvf6-12-26-cropped-1796745050631.jpg"

# Tin 18: CLB Công an TP.HCM tự tin đấu Tampines Rovers (18h30 ngày 9/12)
TT_CATPHCM = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/8/hlv-phung-thanh-phuong-va-thu-mon-le-giang-patrik-17967268373301670427647.jpg"
TN_CATPHCM_PATRIK = "https://images2.thanhnien.vn/zoom/1200_630/528068263637045248/2026/12/8/le-giang-patrik-clb-17967307146751102924825-0-0-1341-2560-crop-17967325664061728146861.jpg"
TN_CATPHCM_PTP = "https://images2.thanhnien.vn/zoom/1200_630/528068263637045248/2026/12/8/phung-thanh-phuong-clb-17967307149471056478642-0-0-1341-2560-crop-17967311566711177435580.jpg"
TN_CATPHCM_TEAM = "https://images2.thanhnien.vn/zoom/1200_630/528068263637045248/2026/12/8/clb-cong-an-tphcm-1796734980867990691057-11-27-533-1024-crop-17967387677171982110778.jpg"

# Tin 19: Nguyễn Thành Bảo thắng 3 cao thủ cờ tướng Trung Quốc
TT_NTB_1 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/9/nguyen-thanh-bao-edit-17967789210951015885858.png"
TT_NTB_2 = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/8/edit-nguyen-thanh-bao-17959330334371438408200-16-0-470-868-crop-17967023684951854964765.png"

# Tin 20: Phạm Quốc Thuận vào vòng loại 4 Billiards World Cup Ai Cập
TN_BIL_PQT = "https://images2.thanhnien.vn/528068263637045248/2026/12/8/pqt-17967508137081233798022.jpg"
TN_BIL_KIM = "https://images2.thanhnien.vn/528068263637045248/2026/12/8/kim-do-hyeon-1796750813680472976760.jpg"
TN_BIL_TQC = "https://images2.thanhnien.vn/zoom/1200_630/528068263637045248/2026/12/8/dsc01341-1796756254394760575101-137-0-1477-2560-crop-17967563808312057445520.jpeg"

# Tin 21: Chu Ngọc Nguyễn Lực lọt top chỉ số U17 World Cup & Hà Nội FC
TT_NGUYEN_LUC = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/8/chu-ngoc-nguyen-luc-edit-1795508138286980627844-201-0-1562-2600-crop-17967361857272030384803.jpg"
TN_HANOI_FC = "https://images2.thanhnien.vn/zoom/1200_630/528068263637045248/2026/12/8/clb-ha-noi-1796733697103542701469-110-0-646-1024-crop-17967389123471871556542.jpg"

# Tin 22: Bóng đá Thái Lan khốn khổ vì nợ tiền
TT_THAI_DEBT = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/8/madam-pang-fat-thai-lan-1707389142849740459132-0-0-670-1280-crop-1796727175673751161681.jpg"

# Tin 23: Các tin thể thao khác (Coverflow 3D — tối đa nhiều ảnh sạch khác biệt)
TT_ARS_RM = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/8/mz5yvrauvzdetc2yi7trimbkna11zon-17899168580311048814474-193-0-1240-2000-crop-17967308715421627435396.jpeg"
GUA_LIVERPOOL_JOTA = "https://i.guim.co.uk/img/media/43f0935fc1ab25f48a6f8fde0333285c1c6c8918/316_0_4785_3828/master/4785.jpg?width=1200&dpr=1&s=none&crop=none"
DT_U17_BK = "https://cdnphoto.dantri.com.vn/M81d9m3GvsIKWhQKzc_mbhVjuJ4=/zoom/1200_630/2026/12/08/u17tbn-cropped-1796724434538.jpg"
TN_U17_BK = "https://images2.thanhnien.vn/zoom/1200_630/528068263637045248/2026/12/8/thiet-ke-chua-co-ten-17967089510791255974274-0-83-1249-2469-crop-1796709182544774830865.png"
BBC_HAMILTON = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/909c/live/a7692c90-f35a-11f1-87c6-37b8b8efec97.jpg"
BBC_KLITSCHKO = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/f420/live/8000b380-f332-11f1-99a1-253766e7ad8b.jpg"
GUA_FURY = "https://i.guim.co.uk/img/media/f2e480da5af1331457b3a870e213f87e983f291b/353_0_2670_2136/master/2670.jpg?width=1200&dpr=1&s=none&crop=none"
BBC_WHITE_UFC = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/8255/live/8dad03b0-f352-11f1-8968-a1a462b8c8fa.jpg"
BBC_LOUGHNANE = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/dd0f/live/b4753f30-f2f8-11f1-b2f5-7586a7efd2e4.jpg"
SKY_RADUCANU = "https://e0.365dm.com/26/06/1920x1080/skysports-emma-raducanu-tennis_7284325.jpg?20260628093233"
BBC_MCL_16 = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/7476/live/c25656a0-f2fa-11f1-b2f5-7586a7efd2e4.jpg"
BBC_KEANE = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/d1b9/live/d65e1e10-f333-11f1-bdf3-0bcad70d3196.jpg"
GUA_INFANTINO = "https://i.guim.co.uk/img/media/e8eab0f393f7d96cabb7f26caa17ed82febeb43d/462_0_5729_4583/master/5729.jpg?width=1200&dpr=1&s=none&crop=none"
VNE_LHN_APP = "https://i1-thethao.vnecdn.net/2026/12/08/03-ly-hoang-nam-1796713586-8217-1796713633.png?w=1200&h=675&q=100&dpr=1&fit=crop&s=o8Urz0x0gBhIbtTJnK_ORw"
TT_PUBG_DELWYN = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/8/delwyn-pubg-2-17966481774611748683038-74-0-1079-1920-crop-17966481960781923931023-0-0-803-1533-crop-1796737031873668426288.jpg"
TN_VBC = "https://images2.thanhnien.vn/zoom/1200_630/528068263637045248/2026/12/8/hbc-4-17967198209871170662674-166-157-1203-2138-crop-179671995407295333756.jpg"
VNE_RALLY_1 = "https://i1-thethao.vnecdn.net/2026/12/08/x2-1796730049-4369-1796730135.jpg?w=1200&h=675&q=100&dpr=1&fit=crop&s=FrxYCvEx8tYU4ocPMgl6xg"
VNE_RALLY_2 = "https://i1-thethao.vnecdn.net/2026/12/08/x1-1796729904-7622-1796730134.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=Aus9i9EhSybIYzhCm3DiDA"
TT_SHAOLIN = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/8/thieu-lam-kickboxing-1-17967080129141481404302-0-0-419-800-crop-179670802991994434278.jpg"


# ── CẢNH MỞ ĐẦU (INTRO ID 00): SHUTTER TRAILER + OPEN-LOOP HOOK (ZERO-SPOILER) ──
INTRO_DATA: Dict[str, Any] = {
    "id": 0,
    "group": "MỞ ĐẦU BẢN TIN • 09.12",
    "title": "Toàn cảnh thể thao 09/12",
    "intro_mode": "shutter_trailer",
    "open_loop": True,
    "hide_title": True,
    "post_pause_sec": 0.75,
    "summary": (
        "Lượt trận thứ sáu Champions League rạng sáng nay vừa chứng kiến một cơn địa chấn khó tin ngay trên đất Đức. "
        "Tại Camp Nou, đại chiến giữa Barcelona và Man City rẽ hướng nghẹt thở ở hiệp hai, còn Man Utd trải qua những phút đầy âu lo tại Old Trafford. "
        "Cùng lúc đó, Cristiano Ronaldo gặp tình huống trớ trêu ở châu Á, trong khi trận chung kết Vua cờ Thế giới bước vào khúc ngoặt lớn. "
        "Hãy cùng Điểm Đọc theo dõi toàn cảnh bản tin thể thao ngay sau đây."
    ),
    "voice_segments": [
        {
            "voice_preset": "primary",
            "text": "Lượt trận thứ sáu Champions League rạng sáng nay vừa chứng kiến một cơn địa chấn khó tin ngay trên đất Đức.",
        },
        {
            "voice_preset": "secondary",
            "text": (
                "Tại Camp Nou, đại chiến giữa Barcelona và Man City rẽ hướng nghẹt thở ở hiệp hai, "
                "còn Man Utd trải qua những phút đầy âu lo tại Old Trafford."
            ),
        },
        {
            "voice_preset": "primary",
            "text": (
                "Cùng lúc đó, Cristiano Ronaldo gặp tình huống trớ trêu ở châu Á, "
                "trong khi trận chung kết Vua cờ Thế giới bước vào khúc ngoặt lớn."
            ),
        },
        {
            "voice_preset": "secondary",
            "is_bridge": True,
            "text": "Hãy cùng Điểm Đọc theo dõi toàn cảnh bản tin thể thao ngay sau đây.",
        },
    ],
    "source": "BBC Sport / The Guardian / Sky Sports / VnExpress / Tuổi Trẻ / Thanh Niên",
    "news_source": "ĐIỂM ĐỌC THỂ THAO",
    "credit": "The Guardian / Sky Sports / Tuổi Trẻ / Thanh Niên",
    "voice_preset": "mixed",
    "stat_badges": {
        "1": {"label": "CHAMPIONS LEAGUE", "value": "ĐỊA CHẤN LƯỢT 6"},
        "2": {"label": "CAMP NOU & ANH", "value": "KỊCH BẢN NGHẸT THỞ"},
        "3": {"label": "CHÂU Á & GENEVA", "value": "BƯỚC NGOẶT BẤT NGỜ"},
        "4": {"label": "BẢN TIN 09.12", "value": "ĐIỂM ĐỌC THỂ THAO"},
    },
    "slots": [
        _slot("sentence", 1, [_url(TT_BAYERN_1), _url(VNE_BAYERN_1)], "Tuổi Trẻ / VnExpress", "Cú sốc lượt trận thứ sáu Champions League trên đất Đức"),
        _slot("sentence", 2, [_url(SKY_BAR_MCI), _url(SKY_MU_BRUNO)], "Sky Sports", "Đại chiến Barcelona gặp Man City và trận đấu tại Old Trafford"),
        _slot("sentence", 3, [_url(VNE_RON_1), _url(GUA_CHESS_12A)], "VnExpress / The Guardian", "Cristiano Ronaldo tại châu Á và giải Vua cờ Thế giới"),
        _slot("sentence", 4, [_url(TT_LQL), _url(TN_VB_1)], "Tuổi Trẻ / Thanh Niên", "Chuyển tiếp vào toàn cảnh bản tin thể thao 09/12"),
    ],
}


# ── 22 BẢN TIN CHÍNH ĐỘC LẬP + MỤC 23 CÁC TIN THỂ THAO KHÁC ──
NEWS_SPECS: List[Dict[str, Any]] = [
    # ═══════════════ CỤM 1: BÓNG ĐÁ & THỂ THAO THẾ GIỚI (01–14) ═══════════════
    {
        "id": 1,
        "group": "CHAMPIONS LEAGUE",
        "title": "Barcelona đánh bại Man City 2-1, vươn lên đỉnh bảng Champions League",
        "summary": (
            "Rạng sáng 9 tháng 12 trên sân Camp Nou, Barcelona xuất sắc vượt qua Man City với tỷ số 2-1 ở lượt sáu Champions League. "
            "Fermín López mở tỷ số ở phút 34 cho đội chủ nhà, trước khi Erling Haaland gỡ hòa cho Man City ở phút 73. "
            "Tuy nhiên chỉ 5 phút sau, tiền đạo Raphinha tỏa sáng với bàn thắng quyết định, giúp thầy trò Hansi Flick giữ trọn 3 điểm. "
            "Chiến thắng này đưa Barcelona lên ngôi đầu bảng với 15 điểm, còn Man City rơi xuống hạng 10 và văng khỏi nhóm tám đội dẫn đầu."
        ),
        "source": "BBC Football / Sky Sports / The Guardian / VnExpress",
        "news_source": "SKY SPORTS / THE GUARDIAN",
        "credit": "Sky Sports / The Guardian / Dân Trí",
        "voice_preset": "primary",
        "sentence_charts": {
            "2": {
                "kind": "match_scoreboard",
                "league": "LƯỢT 6 CHAMPIONS LEAGUE • CAMP NOU",
                "title": "Barcelona hạ Man City để chiếm ngôi đầu bảng",
                "venue": "BARCELONA, TÂY BAN NHA",
                "status": "KẾT THÚC",
                "home": {"name": "Barcelona", "score": 2, "color": "#06B6D4", "note": "15 điểm • Lên ngôi đầu bảng"},
                "away": {"name": "Man City", "score": 1, "color": "#38BDF8", "note": "10 điểm • Rơi xuống hạng 10"},
                "events": [
                    {"minute": "34'", "player": "Fermín López mở tỷ số", "team": "Barcelona"},
                    {"minute": "73'", "player": "Erling Haaland gỡ hòa 1-1", "team": "Man City"},
                    {"minute": "78'", "player": "Raphinha ấn định thắng lợi", "team": "Barcelona"},
                ],
                "exit_fx": "slide_left_blur",
            },
        },
        "slots": [
            _slot("title", 0, [_url(SKY_BAR_MCI), _url(GUA_BAR_MCI)], "Sky Sports / The Guardian", "Raphinha tỏa sáng giúp Barcelona đánh bại Man City 2-1"),
            _slot("sentence", 1, [_url(DT_BAR_MCI_1), _url(TN_BAR_MCI)], "Dân Trí / Thanh Niên", "Barcelona vượt qua Man City ở lượt sáu Champions League"),
            _slot("sentence", 2, [_url(DT_BAR_MCI_2), _url(VNE_BAR_MCI_1)], "Dân Trí / VnExpress", "Fermín López mở tỷ số trước khi Erling Haaland gỡ hòa"),
            _slot("sentence", 3, [_url(SKY_BAR_MCI), _url(VNE_BAR_MCI_2)], "Sky Sports / VnExpress", "Raphinha ghi bàn ấn định chiến thắng cho đội bóng xứ Catalan"),
            _slot("sentence", 4, [_url(BBC_BAR_MCI), _url(GUA_BAR_MCI)], "BBC Sport / The Guardian", "Barcelona vươn lên đầu bảng còn Man City rơi khỏi top 8"),
        ],
    },
    {
        "id": 2,
        "group": "CHAMPIONS LEAGUE",
        "title": "Địa chấn tại Munich: Bayern Munich thảm bại 3-5 trước Slavia Prague",
        "summary": (
            "Cơn địa chấn lớn nhất lượt trận thứ sáu Champions League xảy ra tại sân Allianz Arena, khi Bayern Munich gục ngã 3-5 trước Slavia Prague. "
            "Dù Hiroki Ito mở tỷ số ngay phút thứ 5, đội chủ nhà vắng Harry Kane và Jamal Musiala đã phòng ngự lỏng lẻo trước đối thủ đến từ Cộng hòa Séc. "
            "Hai cầu thủ David Jurásek và Oskar Kubiak cùng lập cú đúp, cộng thêm pha lập công của Mubarak Suleiman giúp Slavia Prague tạo nên chiến thắng lịch sử. "
            "Thất bại này chấm dứt chuỗi 40 trận bất bại trên sân nhà của Bayern ở vòng bảng từ năm 2013, đồng thời là trận thắng sân khách đầu tiên của Slavia tại giải."
        ),
        "source": "The Guardian / VnExpress / Tuổi Trẻ",
        "news_source": "THE GUARDIAN / TUỔI TRẺ",
        "credit": "The Guardian / Tuổi Trẻ / Dân Trí",
        "voice_preset": "secondary",
        "sentence_charts": {
            "3": {
                "kind": "match_scoreboard",
                "league": "LƯỢT 6 CHAMPIONS LEAGUE • ALLIANZ ARENA",
                "title": "Slavia Prague tạo địa chấn trước Bayern Munich",
                "venue": "MUNICH, ĐỨC",
                "status": "KẾT THÚC",
                "home": {"name": "Bayern Munich", "score": 3, "color": "#EF4444", "note": "Đứt mạch 40 trận bất bại sân nhà"},
                "away": {"name": "Slavia Prague", "score": 5, "color": "#10B981", "note": "Trận thắng sân khách đầu tiên ở C1"},
                "events": [
                    {"minute": "05'", "player": "Hiroki Ito mở tỷ số sớm", "team": "Bayern Munich"},
                    {"minute": "2x", "player": "David Jurásek & Oskar Kubiak lập cú đúp", "team": "Slavia Prague"},
                    {"minute": "Cuối trận", "player": "Mubarak Suleiman ấn định 5-3", "team": "Slavia Prague"},
                ],
                "exit_fx": "zoom_dissolve",
            },
        },
        "slots": [
            _slot("title", 0, [_url(TT_BAYERN_1), _url(DT_BAYERN_1)], "Tuổi Trẻ / Dân Trí", "Bayern Munich thua sốc Slavia Prague 3-5 trên sân nhà"),
            _slot("sentence", 1, [_url(VNE_BAYERN_1), _url(TT_BAYERN_2)], "VnExpress / Tuổi Trẻ", "Cú sốc lớn nhất lượt sáu tại Allianz Arena"),
            _slot("sentence", 2, [_url(TT_BAYERN_3), _url(VNE_BAYERN_2)], "Tuổi Trẻ / VnExpress", "Bayern thiếu vắng Harry Kane và Jamal Musiala"),
            _slot("sentence", 3, [_url(DT_BAYERN_1), _url(TT_BAYERN_1)], "Dân Trí / Tuổi Trẻ", "David Jurásek và Oskar Kubiak cùng lập cú đúp"),
            _slot("sentence", 4, [_url(TT_BAYERN_2), _url(VNE_BAYERN_1)], "Tuổi Trẻ / VnExpress", "Bayern đứt chuỗi 40 trận bất bại sân nhà kéo dài từ năm 2013"),
        ],
    },
    {
        "id": 3,
        "group": "CHAMPIONS LEAGUE",
        "title": "Hứng chịu 28 cú sút, Man Utd hòa hú vía RB Leipzig tại Old Trafford",
        "summary": (
            "Tiếp đón RB Leipzig trên sân Old Trafford, Manchester United phải rất vất vả mới giữ lại trận hòa 1-1 trước đại diện nước Đức. "
            "Tiền vệ Mason Mount mở tỷ số ở phút 33 sau pha phối hợp sắc nét, trong đêm khán đài yên bình không còn các cuộc biểu tình. "
            "Tuy nhiên đội khách áp đảo hoàn toàn với 28 pha dứt điểm so với 8 của Man Utd, hai lần đưa bóng dội khung gỗ trước khi Ridle Baku gỡ hòa phút 63. "
            "Chỉ có 8 điểm sau sáu lượt trận và tạm xếp nhóm giữa bảng, thầy trò Mauricio Pochettino đối mặt nguy cơ phải đá play-off đầy rủi ro."
        ),
        "source": "BBC Football / Sky Sports / The Guardian / VnExpress",
        "news_source": "BBC SPORT / SKY SPORTS",
        "credit": "Sky Sports / The Guardian / Tuổi Trẻ",
        "voice_preset": "primary",
        "sentence_charts": {
            "3": {
                "kind": "stat_bars",
                "kicker": "THỐNG KÊ TRẬN MAN UTD 1-1 RB LEIPZIG",
                "title": "Sự chênh lệch áp đảo của đội khách tại Old Trafford",
                "unit": "Chỉ số chuyên môn sau 90 phút",
                "items": [
                    {"label": "Tổng số cú sút — RB Leipzig", "value": 100, "display": "28 cú sút", "highlight": True},
                    {"label": "Tổng số cú sút — Man Utd", "value": 29, "display": "8 cú sút", "color": "linear-gradient(90deg, #64748B, #94A3B8)"},
                    {"label": "Điểm Man Utd sau 6 lượt", "value": 44, "display": "8 điểm (Nhóm play-off)", "color": "linear-gradient(90deg, #F59E0B, #FBBF24)"},
                ],
                "exit_fx": "clip_wipe_left",
            },
        },
        "slots": [
            _slot("title", 0, [_url(SKY_MU_BRUNO), _url(TT_MU_BAKU)], "Sky Sports / Tuổi Trẻ", "Man Utd hòa nhọc nhằn RB Leipzig 1-1 trên sân nhà"),
            _slot("sentence", 1, [_url(BBC_MU_LEIPZIG), _url(VNE_MU_1)], "BBC Sport / VnExpress", "Thầy trò Mauricio Pochettino giữ lại 1 điểm tại Old Trafford"),
            _slot("sentence", 2, [_url(TT_MU_MOUNT), _url(SKY_MU_BRUNO)], "Tuổi Trẻ / Sky Sports", "Mason Mount ghi bàn mở tỷ số ở phút 33"),
            _slot("sentence", 3, [_url(TT_MU_BAKU), _url(DT_MU_1)], "Tuổi Trẻ / Dân Trí", "RB Leipzig tung ra tới 28 cú sút và gỡ hòa nhờ Ridle Baku"),
            _slot("sentence", 4, [_url(SKY_MU_HEAVEN), _url(GUA_MU_HEAVEN)], "Sky Sports / The Guardian", "Man Utd mới có 8 điểm sau sáu lượt trận tại Champions League"),
        ],
    },
    {
        "id": 4,
        "group": "CHAMPIONS LEAGUE",
        "title": "PSG thoát thua Aston Villa ở phút 88 nhờ pha dứt điểm trúng đích duy nhất",
        "summary": (
            "Đương kim vô địch Paris Saint-Germain vừa trải qua 90 phút nghẹt thở tại Villa Park, trước khi cầm hòa Aston Villa với tỷ số 1-1. "
            "Dưới sự cổ vũ của Hoàng tử William trên khán đài, tiền vệ Leon Goretzka mở tỷ số cho đội bóng nước Anh bằng cú dứt điểm hiểm hóc ở phút 35. "
            "Aston Villa thi đấu áp đảo và tạo ra hàng loạt cơ hội ngon ăn, nhưng lại không thể ghi thêm bàn thắng để kết liễu trận đấu. "
            "Đúng phút 88, trung vệ Willian Pacho bật cao đánh đầu từ quả đá phạt của Vitinha, ghi bàn từ pha dứt điểm trúng đích duy nhất để giữ mạch bất bại cho PSG."
        ),
        "source": "Sky Sports / The Guardian / VnExpress",
        "news_source": "THE GUARDIAN / VNEXPRESS",
        "credit": "Sky Sports / The Guardian / VnExpress",
        "voice_preset": "secondary",
        "sentence_charts": {
            "4": {
                "kind": "match_scoreboard",
                "league": "LƯỢT 6 CHAMPIONS LEAGUE • VILLA PARK",
                "title": "Pacho giải cứu PSG vào phút chót trên đất Anh",
                "venue": "BIRMINGHAM, ANH",
                "status": "KẾT THÚC",
                "home": {"name": "Aston Villa", "score": 1, "color": "#A855F7", "note": "Áp đảo thế trận suốt 87 phút"},
                "away": {"name": "Paris Saint-Germain", "score": 1, "color": "#06B6D4", "note": "1 cú sút trúng đích • Giữ mạch bất bại"},
                "events": [
                    {"minute": "35'", "player": "Leon Goretzka mở tỷ số", "team": "Aston Villa"},
                    {"minute": "88'", "player": "Willian Pacho đánh đầu gỡ hòa", "team": "PSG"},
                ],
                "exit_fx": "fold_vertical",
            },
        },
        "slots": [
            _slot("title", 0, [_url(SKY_VILLA_PSG), _url(GUA_VILLA_PSG)], "Sky Sports / The Guardian", "PSG thoát thua trước Aston Villa ở phút 88"),
            _slot("sentence", 1, [_url(VNE_VILLA_PSG_1), _url(SKY_VILLA_PSG)], "VnExpress / Sky Sports", "Trận đấu kịch tính giữa Aston Villa và PSG tại Villa Park"),
            _slot("sentence", 2, [_url(GUA_VILLA_PSG), _url(VNE_VILLA_PSG_2)], "The Guardian / VnExpress", "Leon Goretzka đưa Aston Villa vượt lên dẫn trước"),
            _slot("sentence", 3, [_url(DT_VILLA_PSG), _url(VNE_VILLA_PSG_1)], "Dân Trí / VnExpress", "Đội chủ nhà bỏ lỡ nhiều cơ hội nhân đôi cách biệt"),
            _slot("sentence", 4, [_url(SKY_VILLA_PSG), _url(GUA_VILLA_PSG)], "Sky Sports / The Guardian", "Willian Pacho đánh đầu gỡ hòa từ quả đá phạt của Vitinha"),
        ],
    },
    {
        "id": 5,
        "group": "AFC CHAMPIONS LEAGUE",
        "title": "Ronaldo trải qua trận đấu đen đủi khó tin khi Al Nassr hạ Al Gharafa 3-1",
        "summary": (
            "Al Nassr vừa giành chiến thắng 3-1 trên sân của Al Gharafa ở AFC Champions League Elite, để vươn lên vị trí thứ tư khu vực Tây Á với 12 điểm. "
            "Tuy nhiên siêu sao Cristiano Ronaldo lại trải qua ngày thi đấu kém duyên, khi đệm bóng vọt xà trước khung thành trống ngay phút 14. "
            "Sang hiệp hai, dù quả tạt của anh góp công vào bàn phản lưới mở tỷ số, Ronaldo lại vô tình phá bóng thành kiến tạo để đối thủ gỡ hòa 1-1. "
            "Đến phút bù giờ sau bàn nâng tỷ số của João Félix, tài năng trẻ Rakan Al-Ghamdi vô tình đệm bóng nẫng cơ hội ghi bàn thứ 989, "
            "khiến đàn em phải ôm mặt xin lỗi ngay trên sân và được Ronaldo vui vẻ ôm động viên."
        ),
        "source": "ESPN / VnExpress / Tuổi Trẻ",
        "news_source": "ESPN / VNEXPRESS",
        "credit": "VnExpress / Tuổi Trẻ / AFC",
        "voice_preset": "primary",
        "sentence_charts": {
            "4": {
                "kind": "editorial_quote",
                "kicker": "KHOẢNH KHẮC TẠI AFC CHAMPIONS LEAGUE ELITE",
                "title": "Phản ứng của Ronaldo khi đàn em lỡ cướp bàn thứ 989",
                "quote": "Không sao đâu cậu nhóc, mừng vì đội nhà đã giành chiến thắng.",
                "author": "Cristiano Ronaldo",
                "role": "Chia sẻ sau trận Al Gharafa 1-3 Al Nassr",
                "source_tag": "ESPN / VNEXPRESS",
                "is_portrait": False,
                "exit_fx": "collapse_down",
            },
        },
        "slots": [
            _slot("title", 0, [_url(VNE_RON_1), _url(TT_RON_1)], "VnExpress / Tuổi Trẻ", "Ronaldo và ngày thi đấu kỳ lạ trong thắng lợi của Al Nassr"),
            _slot("sentence", 1, [_url(TT_RON_1), _url(VNE_RON_2)], "Tuổi Trẻ / VnExpress", "Al Nassr đánh bại Al Gharafa 3-1 tại AFC Champions League Elite"),
            _slot("sentence", 2, [_url(TT_RON_2), _url(VNE_RON_1)], "Tuổi Trẻ / VnExpress", "Ronaldo bỏ lỡ cơ hội mười mươi ngay trong hiệp một"),
            _slot("sentence", 3, [_url(VNE_RON_2), _url(TT_RON_1)], "VnExpress / Tuổi Trẻ", "Pha bóng thiếu may mắn của Ronaldo dẫn tới bàn gỡ hòa"),
            _slot("sentence", 4, [_url(VNE_RON_3), _url(VNE_RON_1)], "VnExpress", "Đàn em Rakan Al-Ghamdi ôm mặt xin lỗi vì vô tình tranh ghi bàn"),
            _slot("sentence", 5, [_url(TT_RON_2), _ddgs("Cristiano Ronaldo Al Nassr celebration")], "Tuổi Trẻ / AFC", "Cristiano Ronaldo vui vẻ tha thứ và ăn mừng chiến thắng cùng đồng đội"),
        ],
    },
    {
        "id": 6,
        "group": "CỜ VUA THẾ GIỚI",
        "title": "Sinh nhật tuổi 21 hoàn hảo: Sindarov thí hậu hạ Gukesh sau 33 nước ở ván 12",
        "summary": (
            "Đúng ngày sinh nhật thứ 21 hôm 8 tháng 12 tại Geneva, kỳ thủ Uzbekistan Javokhir Sindarov tạo nên bước ngoặt lớn ở ván 12 chung kết Vua cờ Thế giới 2026. "
            "Cầm quân đen và áp dụng phòng thủ Petrov, kẻ thách thức bất ngờ thực hiện đòn thí hậu đầy táo bạo để đánh bại đương kim vô địch Gukesh Dommaraju chỉ sau 33 nước cờ. "
            "Chiến thắng ấn tượng giúp Sindarov tái lập khoảng cách dẫn 7-5 sau 12 ván đấu. "
            "Khi trận chung kết chỉ còn hai ván cờ tiêu chuẩn cuối cùng, kỳ thủ trẻ người Uzbekistan chỉ cần thêm một ván hòa để chính thức đăng quang ngôi Vua cờ."
        ),
        "source": "The Guardian / FIDE",
        "news_source": "THE GUARDIAN / FIDE",
        "credit": "The Guardian / FIDE",
        "voice_preset": "secondary",
        "sentence_charts": {
            "3": {
                "kind": "hud_kpi_card",
                "badge": "GIẢI VUA CỜ THẾ GIỚI 2026 • VÁN 12",
                "big_value": "7 – 5 (33 NƯỚC)",
                "label": "Javokhir Sindarov cầm quân đen đánh bại Gukesh Dommaraju đúng sinh nhật tuổi 21",
                "sub": "Chỉ cần thêm 1 ván hòa trong 2 ván cuối để lên ngôi Vua cờ Thế giới",
                "exit_fx": "zoom_dissolve",
            },
        },
        "slots": [
            _slot("title", 0, [_url(GUA_CHESS_12A), _url(TT_CHESS_GUKESH)], "The Guardian / FIDE", "Javokhir Sindarov thắng Gukesh ở ván 12 giải Vua cờ Thế giới"),
            _slot("sentence", 1, [_url(GUA_CHESS_12B), _url(GUA_CHESS_12A)], "The Guardian / FIDE", "Kỳ thủ Uzbekistan giành chiến thắng đúng ngày sinh nhật tuổi 21"),
            _slot("sentence", 2, [_url(GUA_CHESS_12A), _ddgs("Javokhir Sindarov chess FIDE 2026")], "The Guardian / FIDE", "Cầm quân đen thực hiện đòn thí hậu hạ Gukesh sau 33 nước"),
            _slot("sentence", 3, [_url(TT_CHESS_GUKESH), _url(GUA_CHESS_12B)], "Tuổi Trẻ / FIDE", "Sindarov tái lập lợi thế dẫn 7-5 trước hai ván cuối"),
            _slot("sentence", 4, [_url(GUA_CHESS_12A), _url(TT_CHESS_GUKESH)], "The Guardian / Tuổi Trẻ", "Chỉ còn cách ngôi Vua cờ Thế giới đúng một trận hòa"),
        ],
    },
    {
        "id": 7,
        "group": "NGOẠI HẠNG ANH",
        "title": "Arsenal trói chân Declan Rice đến năm 2031 với mức lương 350000 bảng mỗi tuần",
        "summary": (
            "Câu lạc bộ Arsenal vừa chính thức xác nhận tiền vệ trụ cột Declan Rice đã ký hợp đồng dài hạn mới đến mùa hè năm 2031, kèm tùy chọn gia hạn thêm 12 tháng. "
            "Theo truyền thông Anh, thu nhập của ngôi sao 27 tuổi tăng vọt từ 240000 bảng lên khoảng 350000 bảng mỗi tuần. "
            "Con số này đưa Declan Rice lên ngang hàng với Bukayo Saka trong nhóm cầu thủ hưởng lương cao nhất sân Emirates. "
            "Động thái dứt khoát từ ban lãnh đạo giúp Arsenal ổn định bộ khung, trước thềm màn đại chiến gặp Real Madrid tại Champions League."
        ),
        "source": "BBC Sport / The Guardian",
        "news_source": "BBC SPORT / THE GUARDIAN",
        "credit": "BBC Sport / The Guardian",
        "voice_preset": "primary",
        "sentence_charts": {
            "2": {
                "kind": "hud_kpi_card",
                "badge": "HỢP ĐỒNG MỚI TẠI EMIRATES",
                "big_value": "2031 • 350K/TUẦN",
                "label": "Declan Rice gia hạn hợp đồng 5 năm với Arsenal (kèm tùy chọn tới 2032)",
                "sub": "Tăng từ 240000 lên 350000 bảng/tuần, ngang bằng Bukayo Saka",
                "exit_fx": "slide_left_blur",
            },
        },
        "slots": [
            _slot("title", 0, [_url(BBC_RICE), _url(GUA_RICE)], "BBC Sport / The Guardian", "Declan Rice ký hợp đồng mới gắn bó với Arsenal đến năm 2031"),
            _slot("sentence", 1, [_url(GUA_RICE), _url(BBC_RICE)], "The Guardian / BBC Sport", "Tiền vệ 27 tuổi cam kết tương lai lâu dài tại sân Emirates"),
            _slot("sentence", 2, [_url(BBC_RICE), _ddgs("Declan Rice Arsenal Premier League celebration")], "BBC Sport", "Mức lương mới tăng lên khoảng 350000 bảng mỗi tuần"),
            _slot("sentence", 3, [_url(GUA_RICE), _ddgs("Bukayo Saka Declan Rice Arsenal")], "The Guardian", "Rice ngang bằng Bukayo Saka về đãi ngộ tại đội bóng Bắc London"),
            _slot("sentence", 4, [_url(BBC_RICE), _url(GUA_RICE)], "BBC Sport / The Guardian", "Cú hích tinh thần trước cuộc chạm trán Real Madrid"),
        ],
    },
    {
        "id": 8,
        "group": "CÔNG THỨC 1",
        "title": "McLaren nộp đơn kháng cáo FIA đòi lại 7,7 triệu bảng vụ phạt Lando Norris",
        "summary": (
            "Đội đua McLaren chính thức nộp đơn đề nghị xem xét lại án phạt 5 giây dành cho Lando Norris, sau chặng đua hạ màn Abu Dhabi Grand Prix. "
            "Ở những vòng cuối chặng đó, Norris bị trọng tài phạt vì lỗi cắt cua khi phòng ngự trước George Russell, khiến anh tụt từ hạng tư xuống hạng năm. "
            "Chính án phạt này làm McLaren thua Red Bull đúng 1 điểm trên bảng xếp hạng đội đua, với 484 điểm so với 485 điểm. "
            "Hệ quả là đội đua nước Anh mất vị trí thứ ba chung cuộc, cùng khoản tiền thưởng ước tính khoảng 7,7 triệu bảng Anh tức 10 triệu USD."
        ),
        "source": "BBC Sport / Sky Sports",
        "news_source": "BBC SPORT / SKY SPORTS",
        "credit": "BBC Sport / Sky Sports",
        "voice_preset": "secondary",
        "sentence_charts": {
            "3": {
                "kind": "split_contrast",
                "kicker": "ĐƠN KHÁNG CÁO CỦA MCLAREN LÊN FIA",
                "title": "Án phạt 5 giây làm thay đổi cục diện đội đua F1 2026",
                "subtitle": "Thua đúng 1 điểm chung cuộc khiến McLaren thiệt hại hàng triệu bảng",
                "center_tag": "1 ĐIỂM",
                "left": {
                    "badge": "RED BULL • HẠNG 3",
                    "title": "485 điểm đội đua",
                    "value": "Đứng trên 1 bậc",
                    "note": "Giữ vị trí thứ ba nhờ Lando Norris bị tụt hạng sau án phạt 5 giây.",
                },
                "right": {
                    "badge": "MCLAREN • HẠNG 4",
                    "title": "484 điểm đội đua",
                    "value": "Mất 7,7 triệu bảng",
                    "note": "Chính thức gửi đơn Right of Review kèm bằng chứng mới lên FIA.",
                },
                "exit_fx": "collapse_down",
            },
        },
        "slots": [
            _slot("title", 0, [_url(BBC_MCL_NORRIS), _url(SKY_MCL_NORRIS)], "BBC Sport / Sky Sports", "McLaren nộp đơn kháng cáo án phạt của Lando Norris"),
            _slot("sentence", 1, [_url(SKY_MCL_NORRIS), _url(BBC_MCL_NORRIS)], "Sky Sports / BBC Sport", "McLaren gửi hồ sơ đề nghị FIA xem xét lại án phạt 5 giây"),
            _slot("sentence", 2, [_url(BBC_MCL_NORRIS), _url(GUA_F1_2027)], "BBC Sport / The Guardian", "Án phạt từ pha phòng ngự trước George Russell tại Abu Dhabi"),
            _slot("sentence", 3, [_url(GUA_F1_2027), _url(SKY_MCL_NORRIS)], "The Guardian / Sky Sports", "McLaren thua Red Bull đúng 1 điểm trên bảng xếp hạng đội đua"),
            _slot("sentence", 4, [_url(SKY_MCL_NORRIS), _url(BBC_MCL_NORRIS)], "Sky Sports / BBC Sport", "Thiệt hại tài chính ước tính khoảng 7,7 triệu bảng Anh"),
        ],
    },
    {
        "id": 9,
        "group": "BÓNG ĐÁ Ý",
        "title": "HLV Ruben Amorim cân bằng kỷ lục 74 năm cùng AC Milan sau khi rời Man Utd",
        "summary": (
            "Sau khi chia tay Manchester United, huấn luyện viên Ruben Amorim đang tận hưởng khởi đầu rực rỡ trên băng ghế chỉ đạo của AC Milan. "
            "Chiến thắng 1-0 trước Parma vừa qua giúp nhà cầm quân người Bồ Đào Nha, đạt cột mốc 10 trận thắng sau 14 vòng đầu tiên tại Serie A. "
            "Thành tích này giúp ông cân bằng kỷ lục tồn tại suốt 74 năm trong lịch sử đội chủ sân San Siro. "
            "Chuỗi phong độ thăng hoa cũng đưa AC Milan trở lại mạnh mẽ trong cuộc đua vô địch Serie A mùa giải năm nay."
        ),
        "source": "VnExpress / SempreMilan",
        "news_source": "VNEXPRESS / SEMPREMILAN",
        "credit": "VnExpress / EPA / AFP",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(VNE_AMORIM_1), _url(VNE_AMORIM_MODRIC)], "VnExpress", "HLV Ruben Amorim thăng hoa rực rỡ cùng AC Milan"),
            _slot("sentence", 1, [_ddgs("Ruben Amorim AC Milan coach Serie A"), _url(VNE_AMORIM_MODRIC)], "EPA / VnExpress", "Ruben Amorim tạo dấu ấn đậm nét từ khi cập bến San Siro"),
            _slot("sentence", 2, [_url(VNE_AMORIM_MODRIC), _ddgs("AC Milan San Siro stadium match")], "VnExpress", "AC Milan thắng Parma 1-0 để chạm mốc 10 thắng sau 14 trận Serie A"),
            _slot("sentence", 3, [_ddgs("AC Milan players celebration Serie A"), _url(VNE_AMORIM_1)], "EPA / VnExpress", "Cân bằng kỷ lục 74 năm của câu lạc bộ thành Milan"),
            _slot("sentence", 4, [_url(VNE_AMORIM_1), _url(VNE_AMORIM_MODRIC)], "VnExpress", "Rossoneri tự tin chen chân vào cuộc đua Scudetto"),
        ],
    },
    {
        "id": 10,
        "group": "BÓNG ĐÁ CHÂU ÂU",
        "title": "Mourinho đùa đòi huy chương của Bernardo Silva và bảo vệ Vinicius trước trận Arsenal",
        "summary": (
            "Trước thềm chuyến làm khách của Real Madrid trên sân Arsenal tại Champions League, huấn luyện viên José Mourinho tiếp tục khuấy động truyền thông. "
            "Khi được hỏi về hồ sơ sai phạm tài chính của Man City, ông nói đùa rằng học trò cũ Bernardo Silva có thể đưa lại huy chương Ngoại hạng Anh năm 2018 cho mình trong phòng thay đồ. "
            "Năm đó Manchester United của Mourinho về nhì sau Man City, nên câu nói hài hước lập tức gây sốt tại Anh. "
            "Ở chiều ngược lại, chiến lược gia người Bồ Đào Nha cũng phải lên tiếng bảo vệ cách sử dụng Vinicius Junior giữa tin đồn cầu thủ này được Arsenal để mắt."
        ),
        "source": "Sky Sports / VnExpress / Real Madrid",
        "news_source": "SKY SPORTS / VNEXPRESS",
        "credit": "Sky Sports / VnExpress / AP",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(SKY_MOURINHO), _url(VNE_VINI_1)], "Sky Sports / VnExpress", "José Mourinho phát biểu gây chú ý trước đại chiến gặp Arsenal"),
            _slot("sentence", 1, [_ddgs("Jose Mourinho Real Madrid touchline Champions League"), _url(VNE_VINI_3)], "AP / VnExpress", "HLV José Mourinho khuấy động bầu không khí trước trận đấu tại London"),
            _slot("sentence", 2, [_url(VNE_VINI_3), _url(SKY_MOURINHO)], "VnExpress / Sky Sports", "Mourinho nhắc đùa về tấm huy chương Ngoại hạng Anh năm 2018 của Bernardo Silva"),
            _slot("sentence", 3, [_url(VNE_VINI_1), _url(VNE_VINI_2)], "VnExpress", "Mourinho từng dẫn dắt Man Utd về nhì phía sau Man City ở mùa giải đó"),
            _slot("sentence", 4, [_url(VNE_VINI_2), _url(SKY_MOURINHO)], "VnExpress / Sky Sports", "Chiến lược gia Real Madrid đối mặt câu hỏi về tương lai Vinicius Junior"),
        ],
    },
    {
        "id": 11,
        "group": "ĐIỀN KINH THẾ GIỚI",
        "title": "Bàng hoàng vụ nữ vận động viên 20 tuổi người Ethiopia bị sát hại tại nhà riêng",
        "summary": (
            "Làng điền kinh thế giới rúng động trước thông tin nữ tuyển thủ chạy vượt chướng ngại vật người Ethiopia Frehiwot Gesese bị sát hại ở tuổi 20. "
            "Theo cảnh sát thành phố Addis Ababa, thi thể của cô được phát hiện bị giấu dưới gầm giường tại nhà riêng. "
            "Nghi phạm chính là người chồng, cũng là một cựu vận động viên, người sau đó được tìm thấy đã tử vong do tự sát và để lại thư tuyệt mệnh. "
            "Frehiwot Gesese từng giành huy chương đồng giải vô địch U20 thế giới năm 2024, khiến Liên đoàn Điền kinh Thế giới bày tỏ nỗi tiếc thương sâu sắc."
        ),
        "source": "BBC Sport / The Independent / TNT Sports",
        "news_source": "BBC SPORT / TNT SPORTS",
        "credit": "BBC Sport / Getty Images",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(BBC_GESESE), _ddgs("Frehiwot Gesese Ethiopia athletics runner")], "BBC Sport", "Tưởng niệm nữ vận động viên điền kinh Frehiwot Gesese qua đời ở tuổi 20"),
            _slot("sentence", 1, [_ddgs("women 3000m steeplechase World Athletics track"), _url(BBC_GESESE)], "World Athletics / BBC Sport", "Tài năng điền kinh trẻ Ethiopia Frehiwot Gesese ra đi đột ngột"),
            _slot("sentence", 2, [_ddgs("Addis Ababa athletics stadium Ethiopia"), _url(BBC_GESESE)], "BBC Sport / TNT Sports", "Cảnh sát Addis Ababa phát hiện vụ án mạng tại nhà riêng"),
            _slot("sentence", 3, [_url(BBC_GESESE), _ddgs("Ethiopia athletics federation track")], "BBC Sport", "Làng thể thao Đông Phi bàng hoàng trước chuỗi bi kịch bạo lực"),
            _slot("sentence", 4, [_ddgs("athletics stadium track candles memorial"), _url(BBC_GESESE)], "World Athletics / BBC Sport", "Frehiwot Gesese từng giành HCĐ 3000m vượt chướng ngại vật U20 thế giới"),
        ],
    },
    {
        "id": 12,
        "group": "BÓNG ĐÁ THẾ GIỚI",
        "title": "Lionel Messi trải lòng về nỗi đau mất cha và cân nhắc giải nghệ từng năm một",
        "summary": (
            "Trong cuộc phỏng vấn đầy xúc động với kênh ESPN ngày 8 tháng 12, siêu sao Lionel Messi lần đầu chia sẻ thẳng thắn về quãng thời gian khó khăn vừa qua. "
            "Đội trưởng tuyển Argentina thừa nhận anh chật vật tìm lại niềm vui chơi bóng và sự tập trung tối đa, kể từ sau sự ra đi của cha ruột ông Jorge Messi hồi tháng 8. "
            "Ở tuổi 39, ngôi sao của câu lạc bộ Inter Miami cho biết, biến cố gia đình khiến anh nhìn nhận cuộc sống và sân cỏ theo một lăng kính hoàn toàn khác. "
            "Messi khẳng định anh chưa ấn định ngày chia tay sự nghiệp, mà sẽ lắng nghe cơ thể để đưa ra quyết định theo từng năm một."
        ),
        "source": "BBC Football / VnExpress / Tuổi Trẻ / Dân Trí",
        "news_source": "BBC SPORT / VNEXPRESS",
        "credit": "BBC Sport / VnExpress / Dân Trí",
        "voice_preset": "secondary",
        "sentence_charts": {
            "2": {
                "kind": "editorial_quote",
                "kicker": "PHỎNG VẤN ĐỘC QUYỀN TRÊN ESPN",
                "title": "Tâm sự hiếm hoi của Lionel Messi ở tuổi 39",
                "quote": "Tôi thực sự khó tìm lại niềm vui chơi bóng sau khi cha qua đời, và tôi sẽ cân nhắc tương lai thi đấu từng năm một.",
                "author": "Lionel Messi",
                "role": "Chia sẻ công bố ngày 08/12/2026",
                "source_tag": "ESPN / BBC SPORT",
                "is_portrait": True,
                "exit_fx": "zoom_dissolve",
            },
        },
        "slots": [
            _slot("title", 0, [_url(BBC_MESSI), _url(VNE_MESSI_1)], "BBC Sport / VnExpress", "Lionel Messi tâm sự về nỗi đau mất cha và tương lai sân cỏ"),
            _slot("sentence", 1, [_url(VNE_MESSI_1), _url(TT_MESSI)], "VnExpress / Tuổi Trẻ", "Siêu sao Argentina mở lòng trong cuộc phỏng vấn trên kênh ESPN"),
            _slot("sentence", 2, [_url(DT_MESSI), _url(BBC_MESSI)], "Dân Trí / BBC Sport", "Messi chật vật tìm lại niềm vui chơi bóng sau biến cố tháng 8"),
            _slot("sentence", 3, [_url(VNE_MESSI_2), _url(VNE_MESSI_1)], "VnExpress", "Đội trưởng Inter Miami bước qua giai đoạn trầm lắng nhất sự nghiệp"),
            _slot("sentence", 4, [_url(BBC_MESSI), _url(TT_MESSI)], "BBC Sport / Tuổi Trẻ", "Messi sẽ quyết định chuyện giải nghệ theo từng năm một"),
        ],
    },
    {
        "id": 13,
        "group": "OLYMPIC THẾ GIỚI",
        "title": "Chủ tịch IOC Kirsty Coventry phản đối trừng phạt vận động viên vì chiến tranh",
        "summary": (
            "Phát biểu tại Đại hội đồng Hiệp hội các Ủy ban Olympic Quốc gia ở Hong Kong ngày 8 tháng 12, Chủ tịch IOC Kirsty Coventry đưa ra thông điệp mạnh mẽ về tính trung lập thể thao. "
            "Bà khẳng định các vận động viên đủ điều kiện phải được tranh tài công bằng trên sân đấu, ngay cả khi chính phủ quốc gia họ đang rơi vào xung đột. "
            "Theo người đứng đầu Ủy ban Olympic Quốc tế, vận động viên không thể bị trừng phạt vì những quyết định chính trị mà họ không hề tham gia. "
            "Bà Coventry đồng thời nhấn mạnh IOC kiên quyết bác bỏ mọi hành động tẩy chay hay can thiệp chính trị làm sai lệch quy tắc thi đấu."
        ),
        "source": "BBC Sport / Inside The Games",
        "news_source": "BBC SPORT / IOC",
        "credit": "BBC Sport / ANOC",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(BBC_COVENTRY), _ddgs("Kirsty Coventry IOC President speech")], "BBC Sport", "Chủ tịch IOC Kirsty Coventry lên tiếng bảo vệ quyền thi đấu của vận động viên"),
            _slot("sentence", 1, [_ddgs("ANOC General Assembly Hong Kong 2026"), _ddgs("Olympic conference podium Hong Kong")], "ANOC / BBC Sport", "Phát biểu tại Đại hội đồng ANOC tổ chức ở Hong Kong"),
            _slot("sentence", 2, [_ddgs("Olympic torch flame stadium"), _ddgs("Olympic Summer Games track athletes")], "IOC / BBC Sport", "Ủng hộ quyền tranh tài công bằng cho các VĐV đủ điều kiện"),
            _slot("sentence", 3, [_url(BBC_COVENTRY), _ddgs("Olympic Games athletes track podium")], "BBC Sport", "Khẳng định VĐV không đáng bị phạt vì quyết định của chính phủ"),
            _slot("sentence", 4, [_ddgs("International Olympic Committee conference"), _url(BBC_COVENTRY)], "IOC / BBC Sport", "IOC bác bỏ các hành vi tẩy chay và chính trị hóa thể thao"),
        ],
    },
    {
        "id": 14,
        "group": "BÓNG RỔ NBA",
        "title": "Nữ tỷ phú thừa kế Walmart dẫn đầu thương vụ mua đội NBA Las Vegas 10,5 tỷ USD",
        "summary": (
            "Theo tiết lộ độc quyền từ kênh ESPN sáng 9 tháng 12, giải bóng rổ nhà nghề Mỹ NBA sắp xác lập kỷ lục chuyển nhượng đội bóng mới. "
            "Nữ tỷ phú Nancy Walton Laurie, người thừa kế đế chế bán lẻ Walmart cùng chồng là ông Bill Laurie, đang dẫn đầu cuộc đua sở hữu đội mở rộng tại Las Vegas. "
            "Mức định giá riêng cho suất đội bóng mới này chạm ngưỡng 10,5 tỷ USD, phá sâu mọi kỷ lục trước đây của thể thao Bắc Mỹ. "
            "Nếu tính thêm dự án xây dựng nhà thi đấu hiện đại trị giá khoảng 2 tỷ USD, tổng gói đầu tư cho thương vụ có thể lên tới 12,5 tỷ USD."
        ),
        "source": "ESPN / Forbes / NBC Sports",
        "news_source": "ESPN / FORBES",
        "credit": "ESPN / Getty Images / Las Vegas Review",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_ddgs("Las Vegas T-Mobile Arena NBA basketball game"), _ddgs("NBA basketball arena Las Vegas lights")], "ESPN / Forbes", "Thương vụ kỷ lục mở rộng đội bóng NBA tại Las Vegas"),
            _slot("sentence", 1, [_ddgs("NBA basketball court Las Vegas Strip"), _ddgs("NBA logo basketball arena")], "ESPN", "Giải bóng rổ nhà nghề Mỹ tiến gần kế hoạch mở rộng đội mới"),
            _slot("sentence", 2, [_ddgs("Nancy Walton Laurie billionaire sports owner"), _ddgs("Las Vegas arena interior basketball")], "Forbes / ESPN", "Vợ chồng tỷ phú Nancy Walton Laurie dẫn đầu cuộc đua mua suất"),
            _slot("sentence", 3, [_ddgs("NBA championship basketball game crowd"), _ddgs("Las Vegas skyline night arena")], "ESPN", "Định giá riêng suất đội bóng chạm mức kỷ lục 10,5 tỷ USD"),
            _slot("sentence", 4, [_ddgs("Modern indoor basketball arena construction design"), _ddgs("Las Vegas T-Mobile Arena NBA basketball game")], "NBC Sports / ESPN", "Tổng gói đầu tư kèm nhà thi đấu mới lên tới 12,5 tỷ USD"),
        ],
    },

    # ═══════════════ CỤM 2: THỂ THAO VIỆT NAM & KHU VỰC (15–22) ═══════════════
    {
        "id": 15,
        "group": "ĐẠI HỘI THỂ THAO 2026",
        "title": "TP.HCM chạm mốc 179 HCV, Hà Nội vượt 150 HCV và kỷ lục cử tạ liên tiếp bị phá",
        "summary": (
            "Tính đến tối 8 tháng 12 tại Đại hội Thể thao toàn quốc 2026, đoàn chủ nhà TP.HCM tiếp tục giữ vững ngôi đầu với 179 huy chương vàng và tiệm cận 500 huy chương tổng cộng. "
            "Xếp thứ hai là đoàn Hà Nội với bước bứt phá ấn tượng lên 154 huy chương vàng, trong đó có 10 huy chương vàng để giành ngôi nhất toàn đoàn môn vật. "
            "Đoàn Quân Đội đứng thứ ba với 74 huy chương vàng, còn Hải Phòng xếp thứ tư với 55 huy chương vàng. "
            "Trên sàn cử tạ, đô cử Quàng Thị Tâm của Lào Cai phá liền 2 kỷ lục Đại hội hạng 58 kg nữ, còn lực sĩ Nguyễn Hữu Cường của Hà Nội lập kỷ lục mới ở hạng 88 kg nam."
        ),
        "source": "Tuổi Trẻ / VOV / Hà Nội Mới",
        "news_source": "TUỔI TRẺ / VOV",
        "credit": "Tuổi Trẻ / Thanh Niên",
        "voice_preset": "primary",
        "sentence_charts": {
            "2": {
                "kind": "stat_bars",
                "kicker": "BẢNG TỔNG SẮP ĐẠI HỘI THỂ THAO TOÀN QUỐC (TỐI 08/12)",
                "title": "Top 4 đoàn dẫn đầu cuộc đua huy chương vàng",
                "unit": "Đơn vị: Huy chương vàng",
                "items": [
                    {"label": "1. TP. Hồ Chí Minh (Tổng 496 HC)", "value": 179, "display": "179 HCV", "highlight": True},
                    {"label": "2. Hà Nội (Tổng 402 HC)", "value": 154, "display": "154 HCV", "color": "linear-gradient(90deg, #38BDF8, #06B6D4)"},
                    {"label": "3. Quân Đội (Tổng 245 HC)", "value": 74, "display": "74 HCV", "color": "linear-gradient(90deg, #10B981, #34D399)"},
                    {"label": "4. Hải Phòng", "value": 55, "display": "55 HCV", "color": "linear-gradient(90deg, #F59E0B, #FBBF24)"},
                ],
                "exit_fx": "clip_wipe_left",
            },
        },
        "slots": [
            _slot("title", 0, [_url(TT_DH_1), _url(TN_DH_NUTRITION)], "Tuổi Trẻ / Thanh Niên", "Cuộc đua huy chương quyết liệt tại Đại hội Thể thao toàn quốc 2026"),
            _slot("sentence", 1, [_url(TN_DH_NUTRITION), _url(TT_DH_1)], "Thanh Niên / Tuổi Trẻ", "Đoàn TP.HCM vững ngôi đầu với 179 huy chương vàng"),
            _slot("sentence", 2, [_url(TT_DH_1), _ddgs("Đại hội Thể thao toàn quốc môn vật Hà Nội")], "Tuổi Trẻ", "Hà Nội vượt mốc 150 HCV nhờ đóng góp lớn từ môn vật và cử tạ"),
            _slot("sentence", 3, [_ddgs("weightlifting barbell athlete competition"), _url(TN_DH_NUTRITION)], "VOV / Thanh Niên", "Đoàn Quân Đội và Hải Phòng giữ vững các vị trí trong top 4"),
            _slot("sentence", 4, [_url(TN_DH_NUTRITION), _ddgs("women weightlifting competition snatch")], "Thanh Niên / VOV", "Quàng Thị Tâm và Nguyễn Hữu Cường liên tiếp phá kỷ lục cử tạ"),
        ],
    },
    {
        "id": 16,
        "group": "ĐẠI HỘI THỂ THAO 2026",
        "title": "Xuất hiện tại Đại hội Thể thao toàn quốc, Lê Quang Liêm lập tức giành HCV",
        "summary": (
            "Ngày 8 tháng 12, đại kiện tướng quốc tế Lê Quang Liêm chính thức xuất quân trong màu áo đoàn chủ nhà TP.HCM, ở môn cờ vua Đại hội Thể thao toàn quốc 2026. "
            "Ngay ở nội dung cờ nhanh đôi nam nữ, kỳ thủ số một Việt Nam cùng đồng đội Nguyễn Thị Mai Hưng đã thi đấu xuất sắc để mang về tấm huy chương vàng. "
            "Sự góp mặt của Lê Quang Liêm tạo nên cơn sốt đặc biệt tại địa điểm thi đấu, thu hút đông đảo người hâm mộ tới theo dõi và xin chữ ký. "
            "Trong ngày hôm nay 9 tháng 12, anh tiếp tục bước vào tranh tài ở các nội dung cờ nhanh và cờ chớp cá nhân đầy hấp dẫn."
        ),
        "source": "Tuổi Trẻ / Thanh Niên",
        "news_source": "TUỔI TRẺ / THANH NIÊN",
        "credit": "Tuổi Trẻ / Thanh Niên",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(TT_LQL), _url(TN_LQL)], "Tuổi Trẻ / Thanh Niên", "Lê Quang Liêm tỏa sáng giành HCV cờ vua Đại hội 2026"),
            _slot("sentence", 1, [_url(TN_LQL), _url(TT_LQL)], "Thanh Niên / Tuổi Trẻ", "Lê Quang Liêm khoác áo đoàn TP.HCM thi đấu ngày 8 tháng 12"),
            _slot("sentence", 2, [_url(TT_LQL), _ddgs("Lê Quang Liêm cờ vua Việt Nam")], "Tuổi Trẻ", "Lê Quang Liêm và Nguyễn Thị Mai Hưng giành HCV cờ nhanh đôi nam nữ"),
            _slot("sentence", 3, [_url(TN_LQL), _url(TT_LQL)], "Thanh Niên", "Đông đảo người hâm mộ chờ đón và xin chữ ký đại kiện tướng số một"),
            _slot("sentence", 4, [_url(TT_LQL), _url(TN_LQL)], "Tuổi Trẻ / Thanh Niên", "Kỳ thủ TP.HCM tiếp tục tranh huy chương ở cờ nhanh và cờ chớp"),
        ],
    },
    {
        "id": 17,
        "group": "ĐẠI HỘI THỂ THAO 2026",
        "title": "Xác định bốn cặp bán kết bóng chuyền đầy duyên nợ giữa TP.HCM và Quân Đội",
        "summary": (
            "Sau loạt trận tứ kết tối 8 tháng 12 tại Nhà thi đấu Rạch Miễu, vòng bán kết bóng chuyền Đại hội Thể thao toàn quốc 2026 chính thức chốt đủ bốn cặp đấu. "
            "Ở tứ kết, cả hai đội bóng chuyền nữ và nam Quân Đội đều thị uy sức mạnh với thắng lợi 3-0 lần lượt trước Thanh Hóa và Hà Nội. "
            "Sự trùng hợp thú vị xảy ra, khi cả nam lẫn nữ Quân Đội đều chạm trán các đội chủ nhà TP.HCM, ở bán kết diễn ra hôm nay 9 tháng 12. "
            "Hai cặp bán kết còn lại cũng hứa hẹn cực kỳ căng thẳng, gồm cuộc đọ sức giữa nữ Tây Ninh với Hà Nội và nam Công an Nhân dân gặp Ninh Bình."
        ),
        "source": "Thanh Niên / Tuổi Trẻ / Dân Trí",
        "news_source": "THANH NIÊN / DÂN TRÍ",
        "credit": "Thanh Niên / Tuổi Trẻ / Dân Trí",
        "voice_preset": "primary",
        "sentence_charts": {
            "3": {
                "kind": "split_contrast",
                "kicker": "BÁN KẾT BÓNG CHUYỀN ĐẠI HỘI 2026 (09/12)",
                "title": "Cuộc đối đầu song song giữa Quân Đội và chủ nhà TP.HCM",
                "subtitle": "Nhà thi đấu Rạch Miễu chờ đón bốn màn so tài nảy lửa",
                "center_tag": "4 CẶP ĐẤU",
                "left": {
                    "badge": "BÁN KẾT NỮ",
                    "title": "TP.HCM vs Quân Đội • Tây Ninh vs Hà Nội",
                    "value": "Thanh Thúy đấu Hà Nội",
                    "note": "Nữ Quân Đội thắng Thanh Hóa 3-0; Tây Ninh tái ngộ đội của HLV Tuấn Kiệt.",
                },
                "right": {
                    "badge": "BÁN KẾT NAM",
                    "title": "TP.HCM vs Quân Đội • CAND vs Ninh Bình",
                    "value": "Quân Đội thắng 3-0",
                    "note": "Nam Quân Đội hạ Hà Nội 3-0 để hẹn đấu chủ nhà TP.HCM ở bán kết.",
                },
                "exit_fx": "fold_vertical",
            },
        },
        "slots": [
            _slot("title", 0, [_url(TN_VB_1), _url(TT_VB_QD)], "Thanh Niên / Tuổi Trẻ", "Bốn cặp đấu bán kết bóng chuyền Đại hội 2026 hôm nay 9 tháng 12"),
            _slot("sentence", 1, [_url(TT_VB_QD), _url(TN_VB_2)], "Tuổi Trẻ / Thanh Niên", "Loạt trận tứ kết khép lại tại Nhà thi đấu Rạch Miễu"),
            _slot("sentence", 2, [_url(TN_VB_2), _url(TT_VB_QD)], "Thanh Niên / Tuổi Trẻ", "Cả đội nam và nữ Quân Đội đều thắng 3-0 đầy thuyết phục"),
            _slot("sentence", 3, [_url(TN_VB_1), _url(TT_VB_QD)], "Thanh Niên / Tuổi Trẻ", "Hai đội bóng chuyền Quân Đội cùng chạm trán chủ nhà TP.HCM"),
            _slot("sentence", 4, [_url(TT_VB_QD), _url(TN_VB_2)], "Tuổi Trẻ / Thanh Niên", "Nữ Tây Ninh gặp Hà Nội và nam CAND đụng độ Ninh Bình"),
        ],
    },
    {
        "id": 18,
        "group": "SHOPEE CUP 2026",
        "title": "CLB Công an TP.HCM tự tin đánh bại Tampines Rovers để chiếm ngôi đầu bảng",
        "summary": (
            "Lúc 18 giờ 30 tối nay 9 tháng 12 trên sân Bishan ở Singapore, câu lạc bộ Công an TP.HCM sẽ chạm trán Tampines Rovers ở lượt ba bảng A Shopee Cup. "
            "Hai đội hiện cùng sở hữu 4 điểm sau hai lượt đầu, nhưng đại diện Singapore tạm xếp trên nhờ hơn số bàn thắng ghi được. "
            "Phát biểu ở buổi họp báo trước trận, tân huấn luyện viên Phùng Thanh Phương khẳng định đội bóng đã nghiên cứu kỹ lối chơi kiểm soát kiểu Nhật của đối thủ. "
            "Thủ môn đội trưởng Lê Giang Patrik cũng bày tỏ quyết tâm cùng toàn đội giữ mạch bất bại, mang về thắng lợi để độc chiếm ngôi đầu bảng."
        ),
        "source": "Thanh Niên / Tuổi Trẻ / Lao Động",
        "news_source": "THANH NIÊN / TUỔI TRẺ",
        "credit": "Thanh Niên / Tuổi Trẻ",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(TT_CATPHCM), _url(TN_CATPHCM_TEAM)], "Tuổi Trẻ / Thanh Niên", "HLV Phùng Thanh Phương và Lê Giang Patrik trước trận gặp Tampines Rovers"),
            _slot("sentence", 1, [_url(TN_CATPHCM_TEAM), _url(TT_CATPHCM)], "Thanh Niên / Tuổi Trẻ", "CLB Công an TP.HCM hành quân tới sân Bishan lúc 18 giờ 30 ngày 9 tháng 12"),
            _slot("sentence", 2, [_url(TN_CATPHCM_PTP), _url(TN_CATPHCM_PATRIK)], "Thanh Niên", "Cuộc cạnh tranh trực tiếp ngôi đầu bảng A giữa hai đội cùng có 4 điểm"),
            _slot("sentence", 3, [_url(TN_CATPHCM_PATRIK), _url(TN_CATPHCM_PTP)], "Thanh Niên", "HLV Phùng Thanh Phương tự tin hóa giải lối chơi của Tampines Rovers"),
            _slot("sentence", 4, [_url(TT_CATPHCM), _url(TN_CATPHCM_TEAM)], "Tuổi Trẻ / Thanh Niên", "Thủ môn Lê Giang Patrik đặt mục tiêu giữ vững mạch bất bại"),
        ],
    },
    {
        "id": 19,
        "group": "CỜ TƯỚNG QUỐC TẾ",
        "title": "Nguyễn Thành Bảo thi đấu bùng nổ, thắng cả 3 cao thủ cờ tướng Trung Quốc",
        "summary": (
            "Tại giải cờ tướng giao hữu quốc tế Cúp Bát Hùng 2026 đang diễn ra ở Quảng Tây, kỳ thủ kỳ cựu Nguyễn Thành Bảo vừa có ngày thi đấu chói sáng. "
            "Đối đầu dàn hảo thủ hàng đầu của chủ nhà Trung Quốc, kỳ thủ 48 tuổi người Việt Nam xuất sắc toàn thắng cả ba ván liên tiếp. "
            "Những bại tướng dưới tay anh lần lượt là Quảng Tây kỳ vương Trần Hồ Hải, nhà vô địch dân gian toàn quốc Thạch Tài Quán và cao thủ Văn Chính Trí. "
            "Màn trình diễn thăng hoa của Nguyễn Thành Bảo, góp công lớn giúp đội cờ tướng Việt Nam vượt lên dẫn trước đội Quảng Tây với tỷ số 28-20."
        ),
        "source": "Tuổi Trẻ",
        "news_source": "TUỔI TRẺ",
        "credit": "Tuổi Trẻ",
        "voice_preset": "primary",
        "sentence_charts": {
            "4": {
                "kind": "hud_kpi_card",
                "badge": "GIẢI CỜ TƯỚNG CÚP BÁT HÙNG 2026 • QUẢNG TÂY",
                "big_value": "3/3 THẮNG • 28-20",
                "label": "Nguyễn Thành Bảo toàn thắng cả 3 cao thủ Trung Quốc gồm Trần Hồ Hải, Thạch Tài Quán, Văn Chính Trí",
                "sub": "Đưa đội cờ tướng Việt Nam vượt lên dẫn trước chủ nhà Quảng Tây 28-20",
                "exit_fx": "slide_left_blur",
            },
        },
        "slots": [
            _slot("title", 0, [_url(TT_NTB_1), _url(TT_NTB_2)], "Tuổi Trẻ", "Nguyễn Thành Bảo toàn thắng cả 3 cao thủ cờ tướng Trung Quốc"),
            _slot("sentence", 1, [_url(TT_NTB_2), _url(TT_NTB_1)], "Tuổi Trẻ", "Kỳ thủ Việt Nam tỏa sáng tại giải giao hữu ở Quảng Tây"),
            _slot("sentence", 2, [_url(TT_NTB_1), _ddgs("cờ tướng Việt Nam Nguyễn Thành Bảo")], "Tuổi Trẻ", "Kỳ thủ 48 tuổi thắng liền 3 ván trước dàn danh thủ chủ nhà"),
            _slot("sentence", 3, [_url(TT_NTB_2), _ddgs("thi đấu cờ tướng Trung Quốc quốc tế")], "Tuổi Trẻ", "Vượt qua Trần Hồ Hải, Thạch Tài Quán và Văn Chính Trí"),
            _slot("sentence", 4, [_url(TT_NTB_1), _url(TT_NTB_2)], "Tuổi Trẻ", "Giúp đội tuyển Việt Nam dẫn trước Quảng Tây với tỷ số 28-20"),
        ],
    },
    {
        "id": 20,
        "group": "BILLIARDS QUỐC TẾ",
        "title": "Billiards World Cup Ai Cập: Phạm Quốc Thuận vào vòng loại bốn sau màn fair-play",
        "summary": (
            "Đêm 8 tháng 12 tại chặng World Cup billiards carom 3 băng Hurghada ở Ai Cập, cơ thủ Phạm Quốc Thuận thi đấu đầy bản lĩnh tại bảng B vòng loại thứ ba. "
            "Dù để thua sát nút tài năng trẻ Hàn Quốc Kim Do-hyeon với tỷ số 33-35 ở lượt cuối, đại diện Việt Nam vẫn xuất sắc giành ngôi nhất bảng. "
            "Hiệu suất trung bình 1,307 điểm mỗi lượt cơ giúp Quốc Thuận hơn chỉ số phụ để lấy vé đi tiếp vào vòng loại thứ tư. "
            "Trận đấu còn ghi dấu ấn đẹp khi thần đồng Kim Do-hyeon chủ động nhắc trọng tài ghi nhận lỗi của bản thân, trước ngày Trần Quyết Chiến ra quân hôm nay 9 tháng 12."
        ),
        "source": "Thanh Niên / Thể Thao Văn Hóa",
        "news_source": "THANH NIÊN / THỂ THAO VH",
        "credit": "Thanh Niên / UMB",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(TN_BIL_PQT), _url(TN_BIL_KIM)], "Thanh Niên / UMB", "Phạm Quốc Thuận giành vé vào vòng loại 4 World Cup Ai Cập"),
            _slot("sentence", 1, [_url(TN_BIL_KIM), _url(TN_BIL_PQT)], "Thanh Niên", "Cơ thủ Việt Nam hoàn thành bảng B vòng loại 3 tối 8 tháng 12"),
            _slot("sentence", 2, [_url(TN_BIL_PQT), _url(TN_BIL_TQC)], "Thanh Niên", "Thua sát nút 33-35 nhưng vẫn đứng nhất bảng B nhờ chỉ số phụ"),
            _slot("sentence", 3, [_url(TN_BIL_KIM), _url(TN_BIL_PQT)], "Thanh Niên", "Hiệu suất 1,307 điểm mỗi lượt cơ đưa Quốc Thuận vào vòng loại 4"),
            _slot("sentence", 4, [_url(TN_BIL_TQC), _url(TN_BIL_KIM)], "Thanh Niên", "Trần Quyết Chiến sẵn sàng bước vào thi đấu từ ngày 9 tháng 12"),
        ],
    },
    {
        "id": 21,
        "group": "BÓNG ĐÁ VIỆT NAM",
        "title": "Chỉ đá 3 trận, tiền vệ Chu Ngọc Nguyễn Lực vẫn lọt top chỉ số U17 World Cup",
        "summary": (
            "Dù U17 Việt Nam dừng bước sau vòng bảng U17 World Cup 2026, tiền vệ trẻ Chu Ngọc Nguyễn Lực vẫn để lại dấu ấn thống kê ấn tượng trên bản đồ thế giới. "
            "Theo dữ liệu từ Sofascore và nhật báo thể thao AS của Tây Ban Nha, cầu thủ sinh năm 2009 vẫn đứng trong nhóm dẫn đầu giải về số lần rê bóng thành công. "
            "Trở về nước, tài năng trẻ này lập tức được huấn luyện viên Harry Kewell trao cơ hội thi đấu tại V-League trong màu áo Hà Nội FC. "
            "Sự hòa nhập tự tin của Nguyễn Lực cùng dàn cựu binh, giúp đội bóng thủ đô bứt phá mạnh mẽ để áp sát nhóm đầu bảng xếp hạng."
        ),
        "source": "Tuổi Trẻ / Thanh Niên",
        "news_source": "TUỔI TRẺ / THANH NIÊN",
        "credit": "Tuổi Trẻ / Thanh Niên",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(TT_NGUYEN_LUC), _url(TN_HANOI_FC)], "Tuổi Trẻ / Thanh Niên", "Tiền vệ Chu Ngọc Nguyễn Lực ghi dấu ấn tại U17 World Cup và V-League"),
            _slot("sentence", 1, [_ddgs("Vietnam U17 national football team match"), _url(TT_NGUYEN_LUC)], "VFF / Tuổi Trẻ", "Nguyễn Lực gây ấn tượng dù chỉ ra sân 3 trận tại vòng bảng U17 World Cup"),
            _slot("sentence", 2, [_ddgs("Chu Ngọc Nguyễn Lực U17 Việt Nam"), _url(TT_NGUYEN_LUC)], "Tuổi Trẻ", "Thống kê của AS và Sofascore xếp anh vào nhóm rê bóng hay nhất giải"),
            _slot("sentence", 3, [_url(TN_HANOI_FC), _url(TT_NGUYEN_LUC)], "Thanh Niên / Tuổi Trẻ", "HLV Harry Kewell tin tưởng trao cơ hội cho Nguyễn Lực tại Hà Nội FC"),
            _slot("sentence", 4, [_ddgs("Hà Nội FC V-League Hàng Đẫy"), _url(TN_HANOI_FC)], "Thanh Niên", "Đội bóng thủ đô bứt phá mạnh mẽ trên bảng xếp hạng V-League"),
        ],
    },
    {
        "id": 22,
        "group": "BÓNG ĐÁ ĐÔNG NAM Á",
        "title": "Bóng đá Thái Lan khốn khổ vì gánh nặng nợ nần từ Liên đoàn tới câu lạc bộ",
        "summary": (
            "Báo chí khu vực ngày 8 tháng 12 đồng loạt phản ánh, cuộc khủng hoảng tài chính đang bủa vây nền bóng đá Thái Lan ở nhiều cấp độ. "
            "Ở cấp quản lý, Liên đoàn Bóng đá Thái Lan dưới quyền Chủ tịch Madam Pang, vẫn chật vật xử lý hàng trăm triệu baht tiền nợ từ vụ thua kiện bản quyền truyền hình. "
            "Tình trạng thiếu hụt ngân sách buộc liên đoàn phải cắt giảm mạnh chi phí vận hành, bao gồm việc ngừng sử dụng công nghệ VAR tại giải hạng Nhì. "
            "Trong khi đó ở các giải quốc nội, nhiều đội bóng như Nakhon Pathom Christian United cũng rơi vào cảnh nợ lương khiến cầu thủ phải lên tiếng cầu cứu."
        ),
        "source": "Tuổi Trẻ / VnExpress",
        "news_source": "TUỔI TRẺ / VNEXPRESS",
        "credit": "Tuổi Trẻ",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(TT_THAI_DEBT), _ddgs("Thailand football association FAT Madam Pang")], "Tuổi Trẻ", "Bóng đá Thái Lan đối mặt bài toán nợ nần kéo dài"),
            _slot("sentence", 1, [_ddgs("Thailand national football team match stadium"), _url(TT_THAI_DEBT)], "Tuổi Trẻ", "Khủng hoảng tài chính bủa vây từ cấp liên đoàn tới các câu lạc bộ"),
            _slot("sentence", 2, [_ddgs("Madam Pang Nualphan Lamsam Thailand football"), _url(TT_THAI_DEBT)], "Tuổi Trẻ", "FAT gánh khoản nợ hàng trăm triệu baht từ vụ kiện Siam Sport"),
            _slot("sentence", 3, [_ddgs("football referee VAR monitor stadium"), _url(TT_THAI_DEBT)], "Tuổi Trẻ", "Cắt giảm chi phí diện rộng khiến Thai League 2 phải dừng VAR"),
            _slot("sentence", 4, [_url(TT_THAI_DEBT), _ddgs("Thailand football players Thai League")], "Tuổi Trẻ", "Nhiều đội bóng nợ lương kéo dài buộc cầu thủ phải cầu cứu"),
        ],
    },

    # ═══════════════ MỤC 23: CÁC TIN THỂ THAO KHÁC (CÂU LIÊN KẾT GIỌNG NAM -> GIỌNG NỮ ĐỌC TIN) ═══════════════
    {
        "id": 23,
        "group": "CÁC TIN THỂ THAO KHÁC",
        "title": "Điểm nhanh các tin thể thao đáng chú ý khác",
        "title_voice_preset": "primary",
        "spoken_title": "Đó là 22 tin thể thao nổi bật nhất hôm nay. Tiếp theo đây, mời quý vị cùng điểm nhanh các tin thể thao bên lề đáng chú ý khác.",
        "summary": (
            "Ở các kết quả còn lại của lượt sáu Champions League sáng 9 tháng 12, Napoli thắng Club Brugge 2-1 nhờ phạt đền của Kevin De Bruyne, AS Roma hòa Sporting 0-0, Villarreal thắng Sabah 4-2, AEK Athens hòa Galatasaray 3-3 còn Viking thắng Feyenoord 3-2. "
            "Rạng sáng 10 tháng 12, Arsenal sẽ tiếp đón đội đầu bảng toàn thắng Real Madrid, trong khi Liverpool gặp FC Porto với lễ tri ân cố tiền đạo Diogo Jota tại Anfield. "
            "Tại Qatar, bán kết U17 World Cup 2026 ngày 10 tháng 12, chứng kiến Tây Ban Nha gặp Senegal lúc 20 giờ 30 và Pháp chạm trán Ý lúc 23 giờ. "
            "Trên đường đua Công thức 1, tay đua Lewis Hamilton đăng thông điệp đáp trả tỷ phú Elon Musk, khẳng định sẽ tiếp tục lên tiếng bảo vệ trẻ em chịu đói thay vì im lặng. "
            "Ở làng quyền anh hạng nặng, huyền thoại Wladimir Klitschko dự đoán Anthony Joshua sẽ đánh bại Tyson Fury ngày 11 tháng 12, trong lúc Fury tuyên bố tẩy chay truyền thông BBC. "
            "Tại đấu trường UFC, Chủ tịch Dana White xác nhận đã gọi điện xin lỗi cựu Tổng thống Barack Obama về phát ngôn xúc phạm từ võ sĩ Josh Hokit. "
            "Trong môn đua ngựa Anh, tay đua 20 tuổi Billy Loughnane chạm mốc 270 chiến thắng trong năm 2026, xô đổ kỷ lục tồn tại 79 năm của Sir Gordon Richards. "
            "Ở các diễn biến quốc tế khác, tay vợt Emma Raducanu dùng thứ hạng bảo vệ dự Australian Open 2027, còn McLaren đưa tài năng 16 tuổi Dries van Langendonck vào trọng tâm đào tạo. "
            "Cũng trên trường quốc tế, Robbie Keane đang đàm phán dẫn dắt New York City FC, còn 8 liên đoàn Đông Á ủng hộ Gianni Infantino tái đắc cử. "
            "Quay về thể thao Việt Nam, Lý Hoàng Nam chuẩn bị dự giải pickleball chuyên nghiệp APP Asia tại TP.HCM, trong khi nhà phát hành PUBG vinh danh tuyển thủ Việt Nam Delwyn trước chung kết thế giới. "
            "Bên cạnh đó, giải bóng rổ VBC 2026 quy tụ 8 đội tranh tài với sự góp mặt của một đại diện đến từ Trung Quốc. "
            "Khép lại bản tin, các đội đua Thái Lan thống trị top 3 ô tô giải Rally Sprint Quảng Trị nơi đội Việt Nam xếp thứ 8, còn Học viện Thiếu Lâm Tung Sơn giành 3 chức vô địch ngay lần đầu dự giải kickboxing trẻ."
        ),
        "source": "Thanh Niên / Tuổi Trẻ / VnExpress / BBC Sport / The Guardian / Sky Sports",
        "news_source": "TỔNG HỢP QUỐC TẾ & VIỆT NAM",
        "credit": "Tuổi Trẻ / Thanh Niên / BBC Sport / The Guardian",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(GUA_LIVERPOOL_JOTA), _url(TT_ARS_RM)], "The Guardian / Tuổi Trẻ", "Tổng hợp các tin thể thao bên lề đáng chú ý khác"),
            _slot("sentence", 1, [_ddgs("Napoli Club Brugge Kevin De Bruyne Champions League"), _ddgs("AS Roma Sporting CP Stadio Olimpico")], "UEFA / BBC Sport", "Các kết quả lượt 6 Champions League sáng 9 tháng 12"),
            _slot("sentence", 2, [_url(TT_ARS_RM), _url(GUA_LIVERPOOL_JOTA)], "Tuổi Trẻ / The Guardian", "Đại chiến Arsenal gặp Real Madrid và Liverpool tiếp Porto"),
            _slot("sentence", 3, [_url(DT_U17_BK), _url(TN_U17_BK)], "Dân Trí / Thanh Niên", "Lịch thi đấu hai trận bán kết U17 World Cup 2026 ngày 10 tháng 12"),
            _slot("sentence", 4, [_url(BBC_HAMILTON), _ddgs("Lewis Hamilton Ferrari Formula 1 2026")], "BBC Sport", "Lewis Hamilton đáp trả Elon Musk về trách nhiệm lên tiếng"),
            _slot("sentence", 5, [_url(BBC_KLITSCHKO), _url(GUA_FURY)], "BBC Sport / The Guardian", "Wladimir Klitschko dự đoán Anthony Joshua thắng Tyson Fury"),
            _slot("sentence", 6, [_url(BBC_WHITE_UFC), _ddgs("Dana White UFC press conference")], "BBC Sport / ESPN", "Chủ tịch UFC Dana White xin lỗi cựu Tổng thống Barack Obama"),
            _slot("sentence", 7, [_url(BBC_LOUGHNANE), _ddgs("Billy Loughnane jockey Southwell horse racing")], "BBC Sport", "Tay đua ngựa Billy Loughnane phá kỷ lục 79 năm với 270 chiến thắng"),
            _slot("sentence", 8, [_url(SKY_RADUCANU), _url(BBC_MCL_16)], "Sky Sports / BBC Sport", "Emma Raducanu dự Australian Open 2027 và tài năng trẻ McLaren"),
            _slot("sentence", 9, [_url(BBC_KEANE), _url(GUA_INFANTINO)], "BBC Sport / The Guardian", "Robbie Keane đàm phán NYCFC và Đông Á ủng hộ Gianni Infantino"),
            _slot("sentence", 10, [_url(VNE_LHN_APP), _url(TT_PUBG_DELWYN)], "VnExpress / Tuổi Trẻ", "Lý Hoàng Nam dự giải APP và PUBG vinh danh tuyển thủ Delwyn"),
            _slot("sentence", 11, [_url(TN_VBC), _url(VNE_RALLY_1)], "Thanh Niên / VnExpress", "Giải bóng rổ VBC 2026 có sự tham dự của đại diện Trung Quốc"),
            _slot("sentence", 12, [_url(VNE_RALLY_1), _url(TT_SHAOLIN)], "VnExpress / Tuổi Trẻ", "Thái Lan thắng giải Rally Sprint Quảng Trị và Thiếu Lâm dự giải kickboxing"),
        ],
    },
]
