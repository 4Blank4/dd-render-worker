# -*- coding: utf-8 -*-
"""
daily_10_12_data.py — Dữ liệu kịch bản & kế hoạch hình ảnh bản tin 16:9 ngày 10.12.2026
Tuân thủ quy chuẩn:
  - Mở đầu (00): Shutter Trailer (intro_mode='shutter_trailer')
    & Thoại Open-Loop Hook (22–28s, Zero-Spoiler, post_pause_sec=0.75)
  - 24 bản tin chính độc lập (01–24): Thế giới & Tin nóng trước (01–14) -> Việt Nam & Khu vực sau (15–24),
    1 sự kiện / 1 vấn đề = 1 tin (Anti-Bundling), luân phiên Nam/Nữ
  - Mục 25 (CÁC TIN THỂ THAO KHÁC): Câu liên kết giọng Nam -> Giọng Nữ Ngọc Huyền điểm nhanh 6 nhóm tin bên lề (coverflow_3d)
  - Thị giác v2.5 chống khuôn mẫu: gắn `sentence_charts` có chọn lọc cho 10 tin giàu số liệu/quote nhất,
    14 tin còn lại giữ thuần ảnh báo chí đa tầng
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


# ── URL ảnh báo chí sạch HD 09.12 – 10.12.2026 (Việt Nam & Thế giới) ──

# Tin 01 & 02: Arsenal 2-4 Real Madrid, Mbappé phá kỷ lục Messi & kỷ lục buồn 63 năm của Arsenal
SKY_RM_MBAPPE = "https://e1.365dm.com/26/12/1920x1080/skysports-kylian-mbappe-arsenal_7429238.jpg?20261209215429"
SKY_RM_MOURINHO = "https://e0.365dm.com/26/12/1920x1080/skysports-mourinho-arsenal_7429301.jpg?20261209231726"
SKY_ARS_BLOG = "https://e1.365dm.com/26/08/1920x1080/skysports-arsenal-club-blog_7326689.jpg?20260820164959"
BBC_RM_MBAPPE = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/d415/live/f79c0a20-f422-11f1-98bd-7b8833281694.jpg"
BBC_ARS_RM = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/37a3/live/23bcaa50-f41a-11f1-a177-cdd300155b36.jpg"
BBC_ARS_63Y = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/bf59/live/0490cd20-f422-11f1-aaf7-6bec4169eade.jpg"
BBC_RM_RUTHLESS = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/cc0f/live/d072e000-f426-11f1-a177-cdd300155b36.jpg"
BBC_ARS_STUNNED = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/a74f/live/8e26c120-f40e-11f1-8195-9b194497d3ab.jpg"
VNE_ARS_RM_1 = "https://i1-thethao.vnecdn.net/2026/12/10/a-nh-ma-n-hi-nh-lu-c-179685354-1400-6546-1796853580.png?w=1200&h=675&q=100&dpr=1&fit=crop&s=twFYo5-0y3C4cqRjnHmiPg"
VNE_ARS_RM_2 = "https://i1-thethao.vnecdn.net/2026/12/10/A-nh-ma-n-hi-nh-2026-12-10-lu-9712-3276-1796853580.png?w=0&h=0&q=100&dpr=1&fit=crop&s=PSk5HVgqLPqxXoMkvv6OLQ"
VNE_ARS_RM_3 = "https://i1-thethao.vnecdn.net/2026/12/10/A-nh-ma-n-hi-nh-2026-12-10-lu-4103-3273-1796853580.png?w=0&h=0&q=100&dpr=1&fit=crop&s=7_xi_o57n94zuEZNgAyEXQ"
VNE_ARTETA_1 = "https://i1-thethao.vnecdn.net/2026/12/09/e273bd0381a84576bcb4d1b5583859-6406-3076-1796807423.png?w=1200&h=675&q=100&dpr=1&fit=crop&s=BmSt3X3vir_MXQn7nuM50A"
DT_MBAPPE_1 = "https://cdnphoto.dantri.com.vn/TNUiwF0U93KB_sD2qHEmuqCeEhM=/zoom/1200_630/2026/12/10/mbappe-cropped-1796856036868.jpg"
DT_RM_1 = "https://cdnphoto.dantri.com.vn/_84mUAuSHv2PwTkRkYmhITAxzJo=/zoom/1200_630/2026/12/10/real-madrid-cropped-1796862267088.jpg"
TT_MBAPPE_1 = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/9/capture-1796853184906966524562-33-43-333-616-crop-17968603305881476235905.jpg"

# Tin 03: Liverpool 1-2 Porto (Đêm tri ân Diogo Jota)
SKY_LIV_POR = "https://e0.365dm.com/26/12/1920x1080/skysports-porto-liverpool-champions-league_7429245.jpg?20261209215933"
BBC_LIV_POR_1 = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/eba7/live/eae553d0-f41e-11f1-a11e-7d1d67700488.jpg"
BBC_LIV_POR_2 = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/455f/live/21e0fff0-f42f-11f1-a177-cdd300155b36.jpg"
BBC_LIV_POR_3 = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/18dc/live/17bb8dc0-f429-11f1-a177-cdd300155b36.jpg"
VNE_LIV_POR_1 = "https://i1-thethao.vnecdn.net/2026/12/10/a-nh-ma-n-hi-nh-lu-c-179685701-4340-4908-1796857026.png?w=1200&h=675&q=100&dpr=1&fit=crop&s=49eoLWC3ohK6rpIaaHIsdA"
VNE_LIV_POR_2 = "https://i1-thethao.vnecdn.net/2026/12/10/A-nh-ma-n-hi-nh-2026-12-10-lu-8649-5160-1796857026.png?w=1020&h=0&q=100&dpr=1&fit=crop&s=K4q8xYl-87bguh4hW3M3Hw"
DT_LIV_POR = "https://cdnphoto.dantri.com.vn/REAmIv3vm9yENvRitD03L511Q58=/zoom/1200_630/2026/12/10/pepe-cropped-1796859693756.jpg"
TT_LIV_POR = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/9/capture-1796855152471978400076-18-0-342-618-crop-17968552342781787735835.jpg"

# Tin 04: Borussia Dortmund 2-1 Inter Milan & 6 đội đi tiếp
SKY_BVB_INT = "https://e2.365dm.com/26/12/1920x1080/skysports-dortmund-inter_7429290.jpg?20261209230622"
BBC_BVB_INT = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/848c/live/d81af3f0-f41d-11f1-a11e-7d1d67700488.jpg"

# Tin 05: Nhà đầu tư Arab Saudi thăm dò mua Man Utd
VNE_MU_SAUDI_1 = "https://i1-thethao.vnecdn.net/2026/12/10/a-nh-ma-n-hi-nh-lu-c-179684879-2875-8037-1796848808.png?w=1200&h=675&q=100&dpr=1&fit=crop&s=CX1q_aemrvV0WLPyr8_M6A"
VNE_MU_SAUDI_2 = "https://i1-thethao.vnecdn.net/2026/12/10/A-nh-ma-n-hi-nh-2026-12-10-lu-9748-9191-1796848807.png?w=1020&h=0&q=100&dpr=1&fit=crop&s=BjHFQXBjiBbBV-y4MyAihg"
SKY_MU_GLAZER = "https://e1.365dm.com/25/06/1920x1080/skysports-omar-berrada-avram-glazer_6944165.jpg?20250617102937"

# Tin 06: Hàng thủ Man Utd chạm mốc 62 năm & Pochettino tìm gặp Sir Alex
VNE_MU_DEF_1 = "https://i1-thethao.vnecdn.net/2026/12/09/man-utd-heaven-1796784695-4629-1796785461.jpg?w=1200&h=675&q=100&dpr=1&fit=crop&s=j0YtlusslGCG0mTWBmQGpg"
VNE_MU_DEF_2 = "https://i1-thethao.vnecdn.net/2026/12/09/man-utd-heaven-1796784689-1294-1796785460.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=jenNyxaqgRSRQKOVxdIETQ"
TN_MU_POCH = "https://images2.thanhnien.vn/zoom/1200_630/528068263637045248/2026/12/9/2026-12-08t200311z198089736up1emc81jpae9rtrmadp3soccer-champions-mun-rbl-17968066306151030057740-0-0-1340-2560-crop-1796806691375851328131.jpg"
SKY_MU_HEAVEN = "https://e0.365dm.com/26/12/1920x1080/skysports-ayden-heaven-man-utd_7428296.jpg?20261208221413"

# Tin 07: Christian Eriksen giải nghệ ở tuổi 34
BBC_ERIKSEN = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/3ce5/live/d5158a80-f3cd-11f1-b3ea-7d6e4c523b25.jpg"
TT_ERIKSEN = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/9/45531-17968214452461936390838-43-167-1121-2226-crop-17968231519661947817110.jpg"
DT_ERIKSEN = "https://cdnphoto.dantri.com.vn/rjYaHrr84bKXEFmPpjcWnIUBeaU=/zoom/1200_630/2026/12/09/eriksen-cropped-1796829229484.jpg"

# Tin 08: HLV Norwich City Philippe Clement mắc ung thư tuyến tụy
SKY_CLEMENT = "https://e0.365dm.com/26/12/1920x1080/skysports-philippe-clement_7426874.jpg?20261207095629"
BBC_CLEMENT = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/0b8c/live/34288090-f3f6-11f1-a177-cdd300155b36.jpg"

# Tin 09: Họp báo Fury - Joshua & màn đấu khẩu Eddie Hearn - Dana White
SKY_FURY_AJ = "https://e0.365dm.com/26/12/1920x1080/skysports-tyson-fury-anthony-joshua_7428943.jpg?20261209162242"
SKY_FURY_HEARN = "https://e2.365dm.com/26/12/1920x1080/skysports-fury-hearn_7428998.jpg?20261209170242"
BBC_FURY_AJ = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/ff21/live/02c57510-f3f8-11f1-a443-271e54337b63.jpg"
BBC_HEARN_WHITE = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/c5f9/live/efd14970-f41f-11f1-b8bd-d3908260e3b1.jpg"
VNE_FURY_AJ_1 = "https://i1-thethao.vnecdn.net/2026/12/10/a-nh-ma-n-hi-nh-lu-c-179684999-5440-2931-1796850319.png?w=1200&h=675&q=100&dpr=1&fit=crop&s=9RY5KWpjgd81vMFEI8y_Dw"
VNE_FURY_AJ_2 = "https://iv1.vnecdn.net/thethao/images/web/2026/12/10/man-cham-mat-giua-tyson-fury-va-joshua-1796850114.jpg?w=900&h=540&q=100&dpr=1&fit=crop&s=dpI4XMjhG0e-r49bL_7Opw"

# Tin 10: Cole Palmer & Morgan Rogers bị mời khỏi khách sạn 5 sao
DT_CHELSEA_HOTEL = "https://cdnphoto.dantri.com.vn/pQX9-Qt-eRUmI7cyTQfEcJnn_gY=/zoom/1200_630/2026/12/09/4b15f7e0-f173-11f1-b77b-cf755c7e0b43-cropped-1796788034670.jpg"
DT_CHELSEA_HOTEL_2 = "https://cdnphoto.dantri.com.vn/bt6DGEIWqrAbWCMq0x3BCNlFCRU=/2026/12/09/4b15f7e0-f173-11f1-b77b-cf755c7e0b43-cropped-1796788029057.jpg"

# Tin 13: Bai Yulu thắng số 1 thế giới Wu Yize tại Snooker Shoot Out
SKY_BAI_YULU = "https://e1.365dm.com/26/12/1920x1080/skysports-bai-yulu-snooker_7429217.png?20261209213819"

# Tin 14: Bán kết U17 World Cup 2026 tối 10/12
TN_U17_SF = "https://images2.thanhnien.vn/zoom/1200_630/528068263637045248/2026/12/9/u17-y-1796840074054121034253-48-0-852-1536-crop-17968401667491670409198.jpg"
DT_U17_SF_1 = "https://cdnphoto.dantri.com.vn/SggJKOdVJ5Pq2Hxg2yeC4NbbrvE=/zoom/1200_630/2026/12/10/u17tbn1fifa9-12-26-cropped-1796838360186.jpg"
DT_U17_SF_2 = "https://cdnphoto.dantri.com.vn/QilK0OluEOCjrQgMcrClvztY0S4=/2026/12/10/u17tbn-cropped-1796858178734.jpg"

# Tin 15: Công an TP.HCM 1-1 Tampines Rovers
TN_CATPHCM_OLAHA = "https://images2.thanhnien.vn/zoom/1200_630/528068263637045248/2026/12/9/17968187887954359204692146569787g4611172916459454650cba30a179e6a26294a2126b29278f1ed-1796822703107940852053-0-0-1341-2560-crop-1796822740541186635444.jpg"
TN_CATPHCM_MATCH = "https://images2.thanhnien.vn/zoom/1200_630/528068263637045248/2026/12/9/photo-1796832422219-17968324233011584926654-67-0-1317-2000-crop-17968324698501435513804.jpeg"
VNE_CATPHCM = "https://i1-thethao.vnecdn.net/2026/12/09/179681805144627655207888696013-9521-9170-1796824058.jpg?w=1200&h=675&q=100&dpr=1&fit=crop&s=ffmvjjDc8d-uX6aLrs3M3g"
TT_CATPHCM_OLAHA = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/9/olaha-manh-duc-an-mung-17968256265291925613054-17968283131192021267236-28-580-949-2340-crop-1796828344248978944029.jpg"
TT_CATPHCM_PTP = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/9/hlv-phung-thanh-phuong-hop-bao-17968275641471980327073-56-0-1396-2560-crop-1796827690195383456670.jpg"
DT_CATPHCM = "https://cdnphoto.dantri.com.vn/TacxQ0UZvBu9CHwyUA-IVkzKW4E=/zoom/1200_630/2026/12/09/catp3da9-12-26-cropped-1796823603957.jpg"

# Tin 16: CLB Công an Hà Nội vs Svay Rieng tối 10/12
TN_CAHN_1 = "https://images2.thanhnien.vn/zoom/1200_630/528068263637045248/2026/12/9/cahn-cahcm-3-1794059080435832732960-588-656-1392-2192-crop-1796800091350198488731.jpg"
TN_CAHN_2 = "https://images2.thanhnien.vn/zoom/1200_630/528068263637045248/2026/12/9/cahn-johor-3-1795094725635231006110-144-139-1374-2488-crop-17967958271261195989881.jpg"
TT_CAHN_POLKING = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/9/polking-edit-1796795323701405828636-0-0-1246-2380-crop-17967953863631373569401.jpeg"

# Tin 17: Bảng tổng sắp Đại hội Thể thao toàn quốc tối 9/12 & Kỷ lục cử tạ 206 kg
TT_DH_1 = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/8/1796300893473206641814440293842762258538871957165923b34c3b6dea1f33f74924e32b8501fdc-1796301153930933028080-123-0-1463-2560-crop-1796771177209211401228.jpg"
TT_DH_DOAN = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/9/khoi0786-1796813455313296980070-261-184-1326-2219-crop-17968239523741428172427.jpg"
TN_DH_PHUTHO = "https://images2.thanhnien.vn/zoom/1200_630/528068263637045248/2026/12/9/nha-thi-dau-phu-tho-17942232296451287332332-17968080589501173125629-18-0-658-1024-crop-17968080844472085574856.jpg"

# Tin 18: Bán kết bóng chuyền Đại hội Thể thao toàn quốc 9/12 & 10/12
TN_VB_KIEU_TRINH = "https://images2.thanhnien.vn/zoom/1200_630/528068263637045248/2026/12/9/tnw-179680542231949514889221558536664951488922155853666e1be3dee07dad18e4a19587a3c08d575-1796805583408753483938-56-0-1656-2560-crop-1796806183597443785273.jpg"
DT_VB_BK = "https://cdnphoto.dantri.com.vn/khB1yK_zzdXotVFPMcJwK9zYn-I=/zoom/1200_630/2026/12/09/bongchuyennutphcm4hvf9-12-26-cropped-1796832665267.jpg"
TT_VB_TAY_NINH = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/9/tay-ninh-bong-chuyen-nu-dai-hoi-the-thao-toan-quoc-17968299023691908581653-193-0-1261-2039-crop-17968299173181252828541.jpeg"

# Tin 19: Pickleball Đại hội Thể thao toàn quốc 2026
TN_PICKLE_CAND = "https://images2.thanhnien.vn/zoom/1200_630/528068263637045248/2026/12/9/tnw-179679191194249514889221558536664951488922155853666a07eab9fb4ab741fa4c88cec1d2d57f6-17968091323651811128299-20-0-1620-2560-crop-1796809579273165348257.jpg"
DT_PICKLE_1 = "https://cdnphoto.dantri.com.vn/6mzvKRd1y2PEKkkUpBPWaSXFSmY=/zoom/1200_630/2026/12/09/pic69-12-26-cropped-1796791292700.jpg"
DT_PICKLE_2 = "https://cdnphoto.dantri.com.vn/NLzNm98lJ-H6uqje9CdhA6fQuVI=/2026/12/09/pic4hientran9-12-26-1796791247962.jpeg"

# Tin 20: Lê Quang Liêm được FIDE bổ nhiệm vào Ủy ban Huấn luyện
TT_LQL_FIDE = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/9/biel-chess-fesstival-2-17864174165211697832131-41-0-577-1023-crop-1796828277209485203588.jpg"

# Tin 21: Trần Quyết Chiến thắng Sam Van Etten vào vòng đấu chính gặp Cho Myung-woo
TN_BIL_TQC_1 = "https://images2.thanhnien.vn/zoom/1200_630/528068263637045248/2026/12/9/tac09-17968330881061131280213-199-0-1485-2457-crop-1796833171516912993736.jpeg"
TN_BIL_TQC_2 = "https://images2.thanhnien.vn/zoom/1200_630/528068263637045248/2026/12/9/doi-dau-tren-ban-bida-kich-tinh-1796844074253343794313-27-0-831-1536-crop-17968440986111134078461.png"
TN_BIL_TQC_3 = "https://images2.thanhnien.vn/zoom/1200_630/528068263637045248/2026/12/9/a75q0992-1796822216135467579489-69-0-1409-2560-crop-17968229550321383473828.jpeg"

# Tin 22 & 23: FIFA khen bóng đá trẻ VN / U23 2027 / Troussier & Tiền đạo nội tịt ngòi V-League
TT_FIFA_U17 = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/10/dai-nhan-go-hoa-u17-viet-nam-17954751924072106936324-232-446-1096-2098-crop-17968618121921656653741.jpeg"
TN_U23_2027 = "https://images2.thanhnien.vn/zoom/1200_630/528068263637045248/2026/12/9/photo-1796832051106-17968320518651764161314-180-0-1430-2000-crop-17968321530741687996349.jpeg"
DT_TROUSSIER = "https://cdnphoto.dantri.com.vn/M0mT3hH1Hu_9HMpnFg60O1eduQk=/zoom/1200_630/2026/12/09/hlv-troussier-tai-xuat-sau-hon-1-nam-chia-tay-doi-tuyen-viet-nam-1750349207723-cropped-1796817169314.jpg"
TN_STRIKERS_VN = "https://images2.thanhnien.vn/zoom/1200_630/528068263637045248/2026/12/9/17965569787556104418889209612752g43561440497664087238110c1e7683862da7f014d67a9110bc4-17967805711511281020456-67-0-1667-2560-crop-17967808062381226073714.jpg"

# Tin 24: Đề xuất đặt cược hợp pháp Ngoại hạng Anh tại Việt Nam
TN_BETTING_PL = "https://images2.thanhnien.vn/zoom/1200_630/528068263637045248/2026/12/9/2026-11-22t171723z1601273662up1embm1c0x56rtrmadp3soccer-england-liv-mun-17967841934341805077818-85-0-1685-2560-crop-17967844043101605306616.jpg"

# Tin 25: Các tin thể thao khác (Coverflow 3D)
TN_TPHCM_SEAGAMES = "https://images2.thanhnien.vn/zoom/1200_630/528068263637045248/2026/12/9/nha-thi-dau-phu-tho-17942232296451287332332-17968080589501173125629-18-0-658-1024-crop-17968080844472085574856.jpg"
TT_CR_JR_67 = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/9/edit-ronaldo-con-cha-17967927932521534134666-30-0-660-1203-crop-17967928113021809388951-49-0-630-1109-crop-1796797048853997219343.png"
VNE_JESS_HILL = "https://i1-thethao.vnecdn.net/2026/12/09/jess-hill-maraton-araba-cekti-7980-4071-1796781927.jpg?w=1200&h=675&q=100&dpr=1&fit=crop&s=6odcF9EWd2Di7FPeBGFi-A"
VNE_JESS_HILL_2 = "https://iv1.vnecdn.net/thethao/images/web/2026/12/09/nu-tien-si-keo-oto-het-cu-ly-marathon-1796780482.jpg?w=900&h=540&q=100&dpr=1&fit=crop&s=IKrYNTeSGABkJZd0mJ46hg"


# ── CẢNH MỞ ĐẦU (INTRO ID 00): SHUTTER TRAILER + OPEN-LOOP HOOK (ZERO-SPOILER) ──
INTRO_DATA: Dict[str, Any] = {
    "id": 0,
    "group": "MỞ ĐẦU BẢN TIN • 10.12",
    "title": "Toàn cảnh thể thao 10/12",
    "intro_mode": "shutter_trailer",
    "open_loop": True,
    "hide_title": True,
    "post_pause_sec": 0.75,
    "summary": (
        "Sân Emirates rạng sáng nay vừa chứng kiến cơn mưa sáu bàn thắng ngay trong hiệp một, cùng một kỷ lục Champions League bị xô đổ. "
        "Tại Anfield, đêm tri ân cố tiền đạo Diogo Jota lại khép lại bằng cú sốc phút cuối, trong lúc Old Trafford rúng động trước tin đồn tỷ đô từ Trung Đông. "
        "Ở trong nước, đoàn TP.HCM bứt phá vượt mốc 500 huy chương, giữa loạt trận bán kết bóng chuyền nghẹt thở tới ván năm và cuộc chiến trên bàn billiards Ai Cập. "
        "Hãy cùng Điểm Đọc theo dõi toàn cảnh bản tin thể thao ngay sau đây."
    ),
    "voice_segments": [
        {
            "voice_preset": "primary",
            "text": "Sân Emirates rạng sáng nay vừa chứng kiến cơn mưa sáu bàn thắng ngay trong hiệp một, cùng một kỷ lục Champions League bị xô đổ.",
        },
        {
            "voice_preset": "secondary",
            "text": (
                "Tại Anfield, đêm tri ân cố tiền đạo Diogo Jota lại khép lại bằng cú sốc phút cuối, "
                "trong lúc Old Trafford rúng động trước tin đồn tỷ đô từ Trung Đông."
            ),
        },
        {
            "voice_preset": "primary",
            "text": (
                "Ở trong nước, đoàn TP.HCM bứt phá vượt mốc 500 huy chương, "
                "giữa loạt trận bán kết bóng chuyền nghẹt thở tới ván năm và cuộc chiến trên bàn billiards Ai Cập."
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
    "credit": "Sky Sports / BBC Sport / Thanh Niên / Tuổi Trẻ",
    "voice_preset": "mixed",
    "stat_badges": {
        "1": {"label": "CHAMPIONS LEAGUE", "value": "ĐÊM RỰC LỬA"},
        "2": {"label": "ANFIELD & OLD TRAFFORD", "value": "BIẾN ĐỘNG DỮ DỘI"},
        "3": {"label": "THỂ THAO VIỆT NAM", "value": "VƯỢT MỐC 500 HC"},
        "4": {"label": "BẢN TIN 10.12", "value": "ĐIỂM ĐỌC THỂ THAO"},
    },
    "slots": [
        _slot("sentence", 1, [_url(SKY_RM_MBAPPE), _url(BBC_RM_MBAPPE)], "Sky Sports / BBC Sport", "Đại chiến Arsenal và Real Madrid tại Champions League"),
        _slot("sentence", 2, [_url(SKY_LIV_POR), _url(VNE_MU_SAUDI_1)], "Sky Sports / VnExpress", "Đêm Anfield tri ân Jota và biến động tỷ đô tại Old Trafford"),
        _slot("sentence", 3, [_url(TT_DH_1), _url(TN_BIL_TQC_1)], "Tuổi Trẻ / Thanh Niên", "Đại hội Thể thao toàn quốc 2026 và World Cup billiards Ai Cập"),
        _slot("sentence", 4, [_url(TN_CATPHCM_OLAHA), _url(DT_VB_BK)], "Thanh Niên / Dân Trí", "Chuyển tiếp vào toàn cảnh bản tin thể thao 10/12"),
    ],
}


# ── 24 BẢN TIN CHÍNH ĐỘC LẬP + MỤC 25 CÁC TIN THỂ THAO KHÁC ──
NEWS_SPECS: List[Dict[str, Any]] = [
    # ═══════════════ CỤM 1: BÓNG ĐÁ & THỂ THAO THẾ GIỚI (01–14) ═══════════════
    {
        "id": 1,
        "group": "CHAMPIONS LEAGUE",
        "title": "Real Madrid hạ Arsenal 4-2, Mbappé phá kỷ lục ghi bàn của Messi",
        "summary": (
            "Rạng sáng 10 tháng 12 trên sân Emirates, Real Madrid của huấn luyện viên José Mourinho đánh bại Arsenal 4-2 ở lượt sáu Champions League. "
            "Tất cả sáu bàn thắng đều đến trong hiệp một bùng nổ, với cú đúp của Kylian Mbappé cùng các pha lập công từ Yan Diomande và Jude Bellingham. "
            "Cú đúp này đưa Mbappé chạm mốc 78 bàn tại Champions League trước tuổi 28, chính thức xô đổ kỷ lục cũ 77 bàn của Lionel Messi. "
            "Thắng lợi thuyết phục giúp Real Madrid giữ mạch toàn thắng sáu trận với 18 điểm tuyệt đối, trở thành đội đầu tiên vào thẳng vòng một tám."
        ),
        "source": "UEFA / BBC Sport / Sky Sports / The Guardian / VnExpress",
        "news_source": "SKY SPORTS / BBC SPORT",
        "credit": "Sky Sports / BBC Sport / VnExpress",
        "voice_preset": "primary",
        "sentence_charts": {
            "2": {
                "kind": "match_scoreboard",
                "league": "LƯỢT 6 CHAMPIONS LEAGUE • EMIRATES",
                "title": "Hiệp một sáu bàn giúp Real Madrid toàn thắng sáu trận",
                "venue": "LONDON, ANH",
                "status": "KẾT THÚC",
                "home": {"name": "Arsenal", "score": 2, "color": "#EF4444", "note": "11 điểm • Chuỗi 6 trận không thắng"},
                "away": {"name": "Real Madrid", "score": 4, "color": "#06B6D4", "note": "18 điểm • Đội đầu tiên vào vòng 1/8"},
                "events": [
                    {"minute": "02' 19'", "player": "Kylian Mbappé lập cú đúp (78 bàn C1)", "team": "Real Madrid"},
                    {"minute": "04' 45+3'", "player": "Yan Diomande & Jude Bellingham", "team": "Real Madrid"},
                    {"minute": "14' 38'", "player": "Martin Ødegaard & Viktor Gyökeres", "team": "Arsenal"},
                ],
                "exit_fx": "slide_left_blur",
            },
        },
        "slots": [
            _slot("title", 0, [_url(SKY_RM_MBAPPE), _url(BBC_RM_MBAPPE)], "Sky Sports / BBC Sport", "Kylian Mbappé rực sáng giúp Real Madrid hạ Arsenal 4-2"),
            _slot("sentence", 1, [_url(SKY_RM_MOURINHO), _url(VNE_ARS_RM_1)], "Sky Sports / VnExpress", "HLV José Mourinho cùng Real Madrid thắng lớn tại sân Emirates"),
            _slot("sentence", 2, [_url(DT_MBAPPE_1), _url(BBC_RM_RUTHLESS)], "Dân Trí / BBC Sport", "Hiệp một bùng nổ với sáu bàn thắng được ghi từ cả hai đội"),
            _slot("sentence", 3, [_url(TT_MBAPPE_1), _url(VNE_ARS_RM_2)], "Tuổi Trẻ / VnExpress", "Mbappé chạm mốc 78 bàn trước tuổi 28, vượt kỷ lục của Messi"),
            _slot("sentence", 4, [_url(DT_RM_1), _url(BBC_ARS_RM)], "Dân Trí / BBC Sport", "Real Madrid trở thành đội đầu tiên chắc suất vào thẳng vòng 1/8"),
        ],
    },
    {
        "id": 2,
        "group": "BÓNG ĐÁ ANH",
        "title": "Thủng lưới 4 bàn trong hiệp một, Arsenal chạm kỷ lục buồn 63 năm",
        "summary": (
            "Thất bại trước Real Madrid đẩy Arsenal chạm cột mốc phòng ngự tệ nhất suốt 63 năm qua ngay tại thánh địa của mình. "
            "Đây là lần đầu tiên từ tháng 10 năm 1963 Pháo thủ để thủng lưới bốn bàn ngay trong hiệp một trên sân nhà, và là lần đầu với một đội bóng Anh tại cúp châu Âu. "
            "Trận thua này còn kéo dài chuỗi chỉ hòa và thua của Arsenal trên mọi đấu trường lên sáu trận liên tiếp, dài nhất dưới thời Mikel Arteta. "
            "Phát biểu sau trận, huấn luyện viên người Tây Ban Nha thừa nhận đối thủ quá vượt trội ở các pha chuyển trạng thái và chúc mừng Real Madrid."
        ),
        "source": "BBC Sport / The Guardian / Goal / VnExpress",
        "news_source": "BBC SPORT / THE GUARDIAN",
        "credit": "BBC Sport / Sky Sports / VnExpress",
        "voice_preset": "secondary",
        "sentence_charts": {
            "2": {
                "kind": "hud_kpi_card",
                "badge": "THỐNG KÊ ĐÁNG BÁO ĐỘNG • ARSENAL",
                "big_value": "63 NĂM & 6 TRẬN",
                "label": "Lần đầu từ tháng 10/1963 Arsenal thủng lưới 4 bàn ngay hiệp 1 trên sân nhà",
                "sub": "Chuỗi 6 trận liền không thắng dài nhất dưới thời HLV Mikel Arteta",
                "exit_fx": "zoom_dissolve",
            },
        },
        "slots": [
            _slot("title", 0, [_url(BBC_ARS_63Y), _url(BBC_ARS_STUNNED)], "BBC Sport", "Arsenal trải qua hiệp một đáng quên trước Real Madrid"),
            _slot("sentence", 1, [_url(SKY_ARS_BLOG), _url(BBC_ARS_63Y)], "Sky Sports / BBC Sport", "Hàng thủ Pháo thủ chạm cột mốc buồn kéo dài suốt 63 năm"),
            _slot("sentence", 2, [_url(BBC_ARS_STUNNED), _url(VNE_ARS_RM_3)], "BBC Sport / VnExpress", "Arsenal thành đội bóng Anh đầu tiên nhận 4 bàn thua hiệp 1 ở châu Âu"),
            _slot("sentence", 3, [_url(VNE_ARTETA_1), _url(BBC_ARS_RM)], "VnExpress / BBC Sport", "Chuỗi 6 trận không thắng gây sức ép lớn lên thầy trò Arteta"),
            _slot("sentence", 4, [_url(SKY_RM_MOURINHO), _url(VNE_ARTETA_1)], "Sky Sports / VnExpress", "HLV Mikel Arteta thừa nhận sức mạnh chuyển trạng thái của đối thủ"),
        ],
    },
    {
        "id": 3,
        "group": "CHAMPIONS LEAGUE",
        "title": "Liverpool thua ngược Porto phút 89 trong đêm tri ân cố tiền đạo Diogo Jota",
        "summary": (
            "Rạng sáng 10 tháng 12 tại Anfield, Liverpool và Porto cùng tổ chức nghi thức tri ân đầy xúc động cho cố tiền đạo Diogo Jota cùng em trai André Silva. "
            "Hai đội trưởng trao áo đấu kỷ niệm cho gia đình trước khi khán giả vỗ tay tưởng niệm ở phút 20, nhắc nhớ ngôi sao từng khoác áo cả hai câu lạc bộ. "
            "Trên sân, tiền vệ Florian Wirtz mở tỷ số cho Liverpool ở phút 60, nhưng đội chủ nhà lại đánh rơi thế trận trong mười phút cuối. "
            "Hai pha lập công của Pepê và Borja Sainz ở phút 80 và 89 giúp Porto thắng ngược 2-1, đánh dấu lần đầu thắng trên đất Anh và thắng Liverpool sau 11 cuộc đối đầu."
        ),
        "source": "Liverpool FC / BBC Sport / The Guardian / VnExpress / Dân Trí",
        "news_source": "THE GUARDIAN / BBC SPORT",
        "credit": "Sky Sports / BBC Sport / Dân Trí",
        "voice_preset": "primary",
        "sentence_charts": {
            "4": {
                "kind": "match_scoreboard",
                "league": "LƯỢT 6 CHAMPIONS LEAGUE • ANFIELD",
                "title": "Porto tạo ngược dòng lịch sử trong 10 phút cuối",
                "venue": "LIVERPOOL, ANH",
                "status": "KẾT THÚC",
                "home": {"name": "Liverpool", "score": 1, "color": "#EF4444", "note": "Thua ngược dù dẫn trước từ phút 60"},
                "away": {"name": "FC Porto", "score": 2, "color": "#06B6D4", "note": "Thắng lần đầu tại Anh & sau 11 trận"},
                "events": [
                    {"minute": "60'", "player": "Florian Wirtz mở tỷ số", "team": "Liverpool"},
                    {"minute": "80'", "player": "Pepê gỡ hòa 1-1", "team": "FC Porto"},
                    {"minute": "89'", "player": "Borja Sainz ấn định 2-1", "team": "FC Porto"},
                ],
                "exit_fx": "clip_wipe_left",
            },
        },
        "slots": [
            _slot("title", 0, [_url(SKY_LIV_POR), _url(BBC_LIV_POR_1)], "Sky Sports / BBC Sport", "Porto ăn mừng chiến thắng lịch sử 2-1 trước Liverpool tại Anfield"),
            _slot("sentence", 1, [_url(VNE_LIV_POR_1), _url(BBC_LIV_POR_2)], "VnExpress / BBC Sport", "Không khí tri ân Diogo Jota đầy xúc động trước giờ bóng lăn"),
            _slot("sentence", 2, [_url(VNE_LIV_POR_2), _url(TT_LIV_POR)], "VnExpress / Tuổi Trẻ", "Khán đài Anfield tưởng niệm cầu thủ từng gắn bó với cả hai đội"),
            _slot("sentence", 3, [_url(BBC_LIV_POR_3), _url(DT_LIV_POR)], "BBC Sport / Dân Trí", "Florian Wirtz mở tỷ số nhưng Liverpool chùng xuống cuối trận"),
            _slot("sentence", 4, [_url(DT_LIV_POR), _url(SKY_LIV_POR)], "Dân Trí / Sky Sports", "Borja Sainz ghi bàn phút 89 mang về trận thắng đầu tiên tại Anh cho Porto"),
        ],
    },
    {
        "id": 4,
        "group": "CHAMPIONS LEAGUE",
        "title": "Dortmund hạ Inter Milan phút bù giờ và xác định 6 đội đầu tiên giành vé đi tiếp",
        "summary": (
            "Trên sân Signal Iduna Park, Borussia Dortmund tạo màn ngược dòng nghẹt thở trước Inter Milan để giành trọn ba điểm ở lượt sáu Champions League. "
            "Federico Dimarco đưa đại diện nước Ý dẫn trước ở phút 44, trước khi Serhou Guirassy gỡ hòa từ chấm phạt đền phút 63 và Maximilian Beier ấn định thắng lợi 2-1 ở phút bù giờ thứ năm. "
            "Khép lại lượt trận thứ sáu, giải đấu đã xác định sáu câu lạc bộ đầu tiên chắc suất vào vòng loại trực tiếp. "
            "Bên cạnh Real Madrid vào thẳng vòng một tám, năm đội gồm Barcelona, PSG, Borussia Dortmund, Como và Real Betis ít nhất đã bảo đảm suất đá vòng play-off."
        ),
        "source": "UEFA / Bundesliga / Dân Trí / Sky Sports",
        "news_source": "UEFA / SKY SPORTS / DÂN TRÍ",
        "credit": "Sky Sports / BBC Sport",
        "voice_preset": "secondary",
        "sentence_charts": {
            "4": {
                "kind": "stat_bars",
                "kicker": "6 ĐỘI ĐẦU TIÊN CÓ VÉ KNOCK-OUT CHAMPIONS LEAGUE",
                "title": "Điểm số nhóm đội sớm giành quyền đi tiếp sau lượt 6",
                "unit": "Tối đa 18 điểm tuyệt đối sau 6 lượt",
                "items": [
                    {"label": "Real Madrid (Vào thẳng vòng 1/8)", "value": 100, "display": "18 điểm • Toàn thắng", "highlight": True},
                    {"label": "Barcelona (Tối thiểu vòng play-off)", "value": 83, "display": "15 điểm", "color": "linear-gradient(90deg, #38BDF8, #06B6D4)"},
                    {"label": "Dortmund (Hạ Inter 2-1 phút 90+5)", "value": 65, "display": "Chắc suất đi tiếp", "color": "linear-gradient(90deg, #F59E0B, #FBBF24)"},
                ],
                "exit_fx": "fold_vertical",
            },
        },
        "slots": [
            _slot("title", 0, [_url(SKY_BVB_INT), _ddgs("Borussia Dortmund Inter Milan Champions League")], "Sky Sports", "Maximilian Beier ghi bàn phút 90+5 giúp Dortmund thắng Inter 2-1"),
            _slot("sentence", 1, [_ddgs("Signal Iduna Park Borussia Dortmund Champions League"), _url(SKY_BVB_INT)], "UEFA / Sky Sports", "Borussia Dortmund lội ngược dòng đầy kịch tính trên sân nhà"),
            _slot("sentence", 2, [_url(SKY_BVB_INT), _ddgs("Serhou Guirassy Borussia Dortmund penalty")], "Sky Sports", "Dimarco mở tỷ số trước khi Guirassy và Beier giúp Dortmund thắng ngược"),
            _slot("sentence", 3, [_url(DT_RM_1), _url(BBC_RM_RUTHLESS)], "Dân Trí / BBC Sport", "Sáu đội bóng đầu tiên sớm vượt qua vòng phân hạng sau lượt sáu"),
            _slot("sentence", 4, [_ddgs("UEFA Champions League trophy matchball"), _url(DT_RM_1)], "UEFA / Dân Trí", "Real Madrid vào thẳng vòng 1/8 cùng năm đội chắc suất play-off"),
        ],
    },
    {
        "id": 5,
        "group": "BÓNG ĐÁ ANH",
        "title": "Nhà đầu tư Arab Saudi thăm dò mua lại Man Utd với mức giá tới 10 tỷ USD",
        "summary": (
            "Theo tiết lộ của nhật báo The Telegraph, một nhóm nhà đầu tư từ Arab Saudi đã tiến hành các cuộc thảo luận sơ bộ về khả năng mua lại Manchester United. "
            "Thương vụ tiềm năng này định giá đội chủ sân Old Trafford trong khoảng từ 6,16 đến 7,7 tỷ bảng Anh, tương đương 8 đến 10 tỷ USD. "
            "Thông tin đàm phán lập tức đẩy cổ phiếu của Quỷ đỏ trên sàn chứng khoán tăng mạnh, giữa lúc câu lạc bộ đang chật vật tìm lại vị thế. "
            "Động thái từ Trung Đông cũng phủ thêm dấu hỏi lên tương lai quyền kiểm soát của gia đình Glazer, cũng như vai trò cổ đông thiểu số của tỷ phú Jim Ratcliffe."
        ),
        "source": "VnExpress / Sky Sports / The Telegraph",
        "news_source": "THE TELEGRAPH / VNEXPRESS",
        "credit": "VnExpress / Sky Sports",
        "voice_preset": "primary",
        "sentence_charts": {
            "2": {
                "kind": "hud_kpi_card",
                "badge": "TIN CHUYỂN NHƯỢNG QUYỀN SỞ HỮU • MAN UTD",
                "big_value": "8 – 10 TỶ USD",
                "label": "Mức định giá dự kiến từ nhóm nhà đầu tư Arab Saudi (6,16 – 7,7 tỷ bảng)",
                "sub": "Đẩy giá cổ phiếu Man Utd tăng vọt và tạo sức ép lên nhà Glazer cùng Jim Ratcliffe",
                "exit_fx": "collapse_down",
            },
        },
        "slots": [
            _slot("title", 0, [_url(VNE_MU_SAUDI_1), _url(SKY_MU_GLAZER)], "VnExpress / Sky Sports", "Sân Old Trafford trước thông tin nhà đầu tư Arab Saudi thăm dò mua lại"),
            _slot("sentence", 1, [_url(VNE_MU_SAUDI_2), _url(VNE_MU_SAUDI_1)], "VnExpress", "Các cuộc thảo luận sơ bộ về khả năng đổi chủ tại Manchester United"),
            _slot("sentence", 2, [_url(SKY_MU_GLAZER), _ddgs("Old Trafford Manchester United stadium exterior")], "Sky Sports", "Thương vụ được định giá khoảng 8 đến 10 tỷ USD"),
            _slot("sentence", 3, [_url(VNE_MU_SAUDI_1), _url(SKY_MU_GLAZER)], "VnExpress / Sky Sports", "Cổ phiếu Man Utd tăng mạnh ngay sau tin đồn từ truyền thông Anh"),
            _slot("sentence", 4, [_url(SKY_MU_GLAZER), _url(VNE_MU_SAUDI_2)], "Sky Sports / VnExpress", "Tương lai của nhà Glazer và Sir Jim Ratcliffe tiếp tục bị đặt dấu hỏi"),
        ],
    },
    {
        "id": 6,
        "group": "NGOẠI HẠNG ANH",
        "title": "Hàng thủ Man Utd chạm mốc tệ nhất 62 năm, HLV Pochettino tìm gặp Sir Alex",
        "summary": (
            "Về mặt chuyên môn, hàng phòng ngự Manchester United vừa chạm thống kê đáng quên nhất suốt 62 năm sau trận hòa RB Leipzig vừa qua. "
            "Quỷ đỏ đã trải qua 17 trận liên tiếp trên mọi đấu trường không thể giữ sạch lưới, chuỗi trận tệ nhất kể từ năm 1964 dưới thời huyền thoại Matt Busby. "
            "Trước sức ép nặng nề sau khi mới tiếp quản ghế nóng từ tháng 11, huấn luyện viên Mauricio Pochettino tiết lộ ông đã tìm gặp riêng Sir Alex Ferguson để xin lời khuyên. "
            "Cựu thuyền trưởng huyền thoại khuyên Pochettino không nên xem kỳ chuyển nhượng tháng Giêng là phép màu, mà hãy tập trung nâng tầm nhóm cầu thủ hiện có."
        ),
        "source": "VnExpress / Thanh Niên / The Guardian / TNT Sports",
        "news_source": "THE GUARDIAN / VNEXPRESS",
        "credit": "VnExpress / Thanh Niên / Sky Sports",
        "voice_preset": "secondary",
        "sentence_charts": {
            "2": {
                "kind": "hud_kpi_card",
                "badge": "BÁO ĐỘNG HÀNG THỦ MAN UTD",
                "big_value": "17 TRẬN THỦNG LƯỚI",
                "label": "Chuỗi không giữ sạch lưới dài nhất kể từ năm 1964 (62 năm qua)",
                "sub": "Sir Alex Ferguson khuyên Mauricio Pochettino đừng trông chờ phép màu tháng Giêng",
                "exit_fx": "slide_left_blur",
            },
        },
        "slots": [
            _slot("title", 0, [_url(VNE_MU_DEF_1), _url(TN_MU_POCH)], "VnExpress / Thanh Niên", "Hàng thủ Man Utd thủng lưới 17 trận liên tiếp"),
            _slot("sentence", 1, [_url(SKY_MU_HEAVEN), _url(VNE_MU_DEF_2)], "Sky Sports / VnExpress", "Thống kê phòng ngự tệ nhất của Quỷ đỏ sau trận gặp RB Leipzig"),
            _slot("sentence", 2, [_url(VNE_MU_DEF_2), _url(SKY_MU_HEAVEN)], "VnExpress / Sky Sports", "Lần đầu từ năm 1964 Man Utd trải qua chuỗi 17 trận không sạch lưới"),
            _slot("sentence", 3, [_url(TN_MU_POCH), _ddgs("Alex Ferguson Mauricio Pochettino Manchester United")], "Thanh Niên", "HLV Mauricio Pochettino tìm gặp huyền thoại Sir Alex Ferguson xin lời khuyên"),
            _slot("sentence", 4, [_url(VNE_MU_DEF_1), _url(TN_MU_POCH)], "VnExpress / Thanh Niên", "Ưu tiên hàng đầu là phục hồi thể trạng và chất lượng đội hình hiện tại"),
        ],
    },
    {
        "id": 7,
        "group": "BÓNG ĐÁ THẾ GIỚI",
        "title": "Christian Eriksen chính thức giải nghệ ở tuổi 34 sau hai lần biến cố tim mạch",
        "summary": (
            "Tiền vệ kỳ cựu người Đan Mạch Christian Eriksen vừa chính thức tuyên bố giã từ sự nghiệp sân cỏ ở tuổi 34 vào ngày 9 tháng 12. "
            "Quyết định khó khăn được đưa ra, sau khi anh gặp sự cố ngừng tim lần thứ hai ngay trên sân ở trận giao hữu gặp Ukraine hồi tháng 6, khiến máy khử rung tim kích hoạt. "
            "Trong video chia sẻ với người hâm mộ, cựu ngôi sao Man Utd khẳng định không bác sĩ nào ép buộc, mà bản thân tự nhận thấy đã đến lúc dừng lại vì gia đình. "
            "Eriksen khép lại hành trình 16 năm đầy nghị lực với kỷ lục 151 lần khoác áo đội tuyển Đan Mạch, cùng dấu ấn tại Ajax, Tottenham, Inter Milan và Man Utd."
        ),
        "source": "BBC Sport / The Guardian / Tuổi Trẻ / Dân Trí",
        "news_source": "BBC SPORT / TUỔI TRẺ",
        "credit": "BBC Sport / Tuổi Trẻ / Dân Trí",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(BBC_ERIKSEN), _url(TT_ERIKSEN)], "BBC Sport / Tuổi Trẻ", "Christian Eriksen tuyên bố giải nghệ ở tuổi 34"),
            _slot("sentence", 1, [_url(DT_ERIKSEN), _url(BBC_ERIKSEN)], "Dân Trí / BBC Sport", "Tiền vệ Đan Mạch khép lại sự nghiệp thi đấu đỉnh cao ngày 9 tháng 12"),
            _slot("sentence", 2, [_url(TT_ERIKSEN), _ddgs("Christian Eriksen Denmark national team")], "Tuổi Trẻ", "Biến cố tim mạch hồi tháng 6 khiến anh đặt sức khỏe lên hàng đầu"),
            _slot("sentence", 3, [_url(BBC_ERIKSEN), _url(DT_ERIKSEN)], "BBC Sport / Dân Trí", "Eriksen tự đưa ra quyết định giải nghệ trong đoạn video xúc động"),
            _slot("sentence", 4, [_url(DT_ERIKSEN), _url(TT_ERIKSEN)], "Dân Trí / Tuổi Trẻ", "Biểu tượng bóng đá Đan Mạch với kỷ lục 151 trận cho đội tuyển quốc gia"),
        ],
    },
    {
        "id": 8,
        "group": "BÓNG ĐÁ ANH",
        "title": "HLV trưởng Norwich City Philippe Clement tạm nghỉ vì mắc ung thư tuyến tụy",
        "summary": (
            "Làng bóng đá Anh đón nhận thông tin kém vui, khi câu lạc bộ Norwich City xác nhận huấn luyện viên Philippe Clement bị chẩn đoán mắc ung thư tuyến tụy. "
            "Kết quả được công bố ngày 9 tháng 12, sau hàng loạt cuộc kiểm tra y tế chuyên sâu của chiến lược gia 52 tuổi tại Anh và quê nhà Bỉ. "
            "Theo thông báo từ đội bóng đang thi đấu ở giải hạng Nhất Anh, ông Clement sẽ tạm rời băng ghế chỉ đạo để bắt đầu ngay phác đồ hóa trị và phẫu thuật. "
            "Trong thời gian huấn luyện viên người Bỉ điều trị, trợ lý Ryan Garry sẽ đảm nhiệm vai trò tạm quyền dẫn dắt Norwich City."
        ),
        "source": "BBC Sport / The Guardian / Sky Sports",
        "news_source": "BBC SPORT / SKY SPORTS",
        "credit": "Sky Sports / BBC Sport",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(SKY_CLEMENT), _url(BBC_CLEMENT)], "Sky Sports / BBC Sport", "HLV Philippe Clement của Norwich City mắc ung thư tuyến tụy"),
            _slot("sentence", 1, [_ddgs("Norwich City Carrow Road stadium football"), _url(BBC_CLEMENT)], "BBC Sport", "Norwich City công bố tình hình sức khỏe của nhà cầm quân 52 tuổi"),
            _slot("sentence", 2, [_url(SKY_CLEMENT), _ddgs("Philippe Clement Norwich City manager")], "Sky Sports", "Kết quả chẩn đoán được xác nhận sau các đợt kiểm tra tại Anh và Bỉ"),
            _slot("sentence", 3, [_ddgs("Norwich City players match Championship"), _url(BBC_CLEMENT)], "BBC Sport / Sky Sports", "Ông tạm nghỉ công tác huấn luyện để hóa trị và phẫu thuật"),
            _slot("sentence", 4, [_url(SKY_CLEMENT), _ddgs("Norwich City football team")], "Sky Sports", "Trợ lý Ryan Garry tạm quyền dẫn dắt đội bóng trong thời gian tới"),
        ],
    },
    {
        "id": 9,
        "group": "QUYỀN ANH HẠNG NẶNG",
        "title": "Họp báo hỗn loạn trước đại chiến Fury gặp Joshua và màn cúp máy của Dana White",
        "summary": (
            "Buổi họp báo cuối cùng tại Xứ Wales trước trận tranh đai giữa Tyson Fury và Anthony Joshua vừa diễn ra đầy căng thẳng và hỗn loạn. "
            "Tyson Fury thắng màn tung đồng xu để giành quyền lên đài sau, trước khi hai võ sĩ khơi lại những hiềm khích suốt mười năm bằng hàng loạt lời công kích gay gắt. "
            "Không khí sự kiện còn bị gián đoạn trớ trêu, bởi một âm thanh đùa cợt bất ngờ lọt qua đường dây phát sóng của người dẫn chương trình. "
            "Cùng ngày trên truyền hình trực tiếp, ông trùm UFC Dana White cũng nổi nóng cúp máy rời phỏng vấn sau màn khiêu khích liên tục từ ông bầu Eddie Hearn."
        ),
        "source": "BBC Sport / The Guardian / Sky Sports / VnExpress",
        "news_source": "SKY SPORTS / BBC SPORT",
        "credit": "Sky Sports / BBC Sport / VnExpress",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(SKY_FURY_AJ), _url(VNE_FURY_AJ_1)], "Sky Sports / VnExpress", "Tyson Fury và Anthony Joshua đối đầu căng thẳng tại buổi họp báo cuối"),
            _slot("sentence", 1, [_url(BBC_FURY_AJ), _url(VNE_FURY_AJ_2)], "BBC Sport / VnExpress", "Cuộc chạm mặt đầy sóng gió của hai võ sĩ hạng nặng tại Xứ Wales"),
            _slot("sentence", 2, [_url(SKY_FURY_HEARN), _url(SKY_FURY_AJ)], "Sky Sports", "Fury thắng tung đồng xu và tranh cãi dữ dội với ê-kíp của Joshua"),
            _slot("sentence", 3, [_url(VNE_FURY_AJ_1), _url(BBC_FURY_AJ)], "VnExpress / BBC Sport", "Buổi họp báo bị gián đoạn bởi sự cố âm thanh ngoài ý muốn"),
            _slot("sentence", 4, [_url(BBC_HEARN_WHITE), _url(SKY_FURY_HEARN)], "BBC Sport / Sky Sports", "Dana White bỏ ngang cuộc phỏng vấn truyền hình sau màn đấu khẩu với Eddie Hearn"),
        ],
    },
    {
        "id": 10,
        "group": "BÓNG ĐÁ ANH",
        "title": "Hai ngôi sao Chelsea bị mời khỏi khách sạn 5 sao tại London vì dắt theo 12 cô gái",
        "summary": (
            "Truyền thông Anh đồng loạt đưa tin, hai cầu thủ Chelsea là Cole Palmer và Morgan Rogers vừa vướng vào lùm xùm ngoài sân cỏ tại thủ đô London. "
            "Theo tờ The Sun, rạng sáng sau một buổi đi chơi, bộ đôi này cùng vài người bạn và nhóm 12 phụ nữ tìm cách nhận phòng tại khách sạn năm sao ở khu Mayfair. "
            "Khi nhân viên lễ tân từ chối cho đoàn người vào phòng bằng thẻ của Cole Palmer, đôi bên xảy ra tranh cãi căng thẳng buộc quản lý phải báo cảnh sát. "
            "Lực lượng chức năng có mặt yêu cầu nhóm cầu thủ rời khỏi khách sạn để giữ trật tự, rất may không có ai bị bắt giữ hay vướng cáo buộc hình sự."
        ),
        "source": "Dân Trí / The Sun / Daily Express",
        "news_source": "THE SUN / DÂN TRÍ",
        "credit": "Dân Trí",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(DT_CHELSEA_HOTEL), _url(DT_CHELSEA_HOTEL_2)], "Dân Trí", "Cole Palmer và Morgan Rogers vướng lùm xùm tại khách sạn 5 sao London"),
            _slot("sentence", 1, [_ddgs("Cole Palmer Chelsea football match"), _url(DT_CHELSEA_HOTEL_2)], "Dân Trí", "Hai ngôi sao Chelsea gây chú ý với vụ việc ngoài sân cỏ"),
            _slot("sentence", 2, [_ddgs("Morgan Rogers Chelsea football"), _ddgs("1 Hotel Mayfair London exterior")], "Dân Trí / The Sun", "Bộ đôi cùng nhóm bạn và 12 cô gái bị từ chối nhận phòng rạng sáng"),
            _slot("sentence", 3, [_url(DT_CHELSEA_HOTEL), _ddgs("1 Hotel Mayfair London")], "Dân Trí", "Tranh cãi nổ ra khiến nhân viên khách sạn phải gọi cảnh sát"),
            _slot("sentence", 4, [_ddgs("Chelsea FC Stamford Bridge"), _url(DT_CHELSEA_HOTEL_2)], "Dân Trí", "Nhóm cầu thủ rời đi ngay sau đó và không bị truy cứu hình sự"),
        ],
    },
    {
        "id": 11,
        "group": "BÓNG RỔ NBA",
        "title": "Wembanyama và Jayson Tatum đưa Spurs đối đầu Celtics tại chung kết NBA Cup 2026",
        "summary": (
            "Hai trận bán kết giải Emirates NBA Cup 2026 vừa khép lại với những màn trình diễn chói sáng từ hai ngôi sao hàng đầu giải đấu. "
            "Trung phong Victor Wembanyama ghi tới 35 điểm, gồm 20 điểm ngay trong hiệp đầu tiên, cộng thêm 14 lần bắt bóng bật bảng giúp San Antonio Spurs hạ Memphis Grizzlies 109-91. "
            "Ở nhánh đấu còn lại, tiền phong Jayson Tatum tỏa sáng với 33 điểm cùng bảy cú ném ba điểm thành công để dẫn dắt Boston Celtics vượt qua Atlanta Hawks 111-97. "
            "Kết quả này đưa Spurs có năm thứ hai liên tiếp vào chung kết, đối đầu Celtics tại nhà thi đấu Hinkle Fieldhouse ở Indianapolis."
        ),
        "source": "NBC Sports / Basketball Reference",
        "news_source": "NBC SPORTS",
        "credit": "NBC Sports / NBA",
        "voice_preset": "primary",
        "sentence_charts": {
            "2": {
                "kind": "stat_bars",
                "kicker": "BÁN KẾT EMIRATES NBA CUP 2026",
                "title": "Màn trình diễn của hai ngôi sao đưa đội nhà vào chung kết",
                "unit": "Thống kê cá nhân & tỷ số bán kết",
                "items": [
                    {"label": "Victor Wembanyama (Spurs 109-91 Grizzlies)", "value": 100, "display": "35 điểm • 14 rebounds", "highlight": True},
                    {"label": "Jayson Tatum (Celtics 111-97 Hawks)", "value": 94, "display": "33 điểm • 7 quả 3 điểm", "color": "linear-gradient(90deg, #10B981, #34D399)"},
                ],
                "exit_fx": "zoom_dissolve",
            },
        },
        "slots": [
            _slot("title", 0, [_ddgs("Victor Wembanyama San Antonio Spurs 2026"), _ddgs("Jayson Tatum Boston Celtics")], "NBC Sports / NBA", "Wembanyama và Jayson Tatum hẹn nhau ở chung kết NBA Cup 2026"),
            _slot("sentence", 1, [_ddgs("Boston Celtics Jayson Tatum NBA 2026"), _ddgs("Victor Wembanyama Spurs")], "NBC Sports", "Hai trận bán kết NBA Cup khép lại với ưu thế thuộc về Spurs và Celtics"),
            _slot("sentence", 2, [_ddgs("Victor Wembanyama dunk Spurs"), _ddgs("San Antonio Spurs Memphis Grizzlies")], "NBC Sports", "Wembanyama ghi 35 điểm giúp San Antonio Spurs thắng Grizzlies 109-91"),
            _slot("sentence", 3, [_ddgs("Jayson Tatum three pointer Celtics"), _ddgs("Boston Celtics Atlanta Hawks")], "NBC Sports", "Jayson Tatum ném 7 quả ba điểm đưa Boston Celtics vào chung kết"),
            _slot("sentence", 4, [_ddgs("Hinkle Fieldhouse Indianapolis basketball"), _ddgs("Victor Wembanyama Jayson Tatum")], "NBC Sports", "Spurs và Celtics sẽ tranh cúp vô địch tại Indianapolis"),
        ],
    },
    {
        "id": 12,
        "group": "CẦU LÔNG THẾ GIỚI",
        "title": "Khởi tranh BWF World Tour Finals 2026: Số một thế giới nhận cú sốc ngày ra quân",
        "summary": (
            "Giải cầu lông tổng kết năm BWF World Tour Finals 2026 với tổng quỹ thưởng 3,5 triệu USD đã chính thức khởi tranh ngày 9 tháng 12 tại Hàng Châu. "
            "Ngay lượt trận mở màn bảng B đơn nam, tay vợt Ấn Độ Lakshya Sen tạo nên cú sốc lớn khi đánh bại tay vợt số một thế giới Kunlavut Vitidsarn. "
            "Sen thi đấu bùng nổ để kết thúc trận đấu chỉ trong hai ván chóng vánh sau 35 phút tranh tài. "
            "Trong khi đó ở bảng A nội dung đơn nữ, cựu vô địch thế giới P.V. Sindhu thi đấu đầy nỗ lực nhưng vẫn thua sát nút 19-21 và 18-21 trước tay vợt Trung Quốc Chen Yu Fei."
        ),
        "source": "BWF Badminton / Sportsline",
        "news_source": "BWF / SPORTSLINE",
        "credit": "BWF Badminton",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_ddgs("Lakshya Sen badminton BWF"), _ddgs("Kunlavut Vitidsarn badminton")], "BWF", "Lakshya Sen gây sốc khi hạ số 1 thế giới Kunlavut Vitidsarn"),
            _slot("sentence", 1, [_ddgs("BWF World Tour Finals Hangzhou badminton"), _ddgs("Lakshya Sen badminton")], "BWF", "Giải đấu tổng kết năm tổng thưởng 3,5 triệu USD khai màn tại Hàng Châu"),
            _slot("sentence", 2, [_ddgs("Kunlavut Vitidsarn BWF"), _ddgs("Lakshya Sen BWF 2026")], "BWF", "Cú địa chấn tại bảng B đơn nam ngay trong ngày thi đấu đầu tiên"),
            _slot("sentence", 3, [_ddgs("Lakshya Sen smash badminton"), _ddgs("BWF World Tour Finals court")], "BWF", "Tay vợt Ấn Độ hạ gục đối thủ hàng đầu chỉ sau 35 phút"),
            _slot("sentence", 4, [_ddgs("PV Sindhu Chen Yu Fei badminton"), _ddgs("Chen Yu Fei badminton")], "BWF", "P.V. Sindhu thất bại sát nút trong hai ván trước Chen Yu Fei"),
        ],
    },
    {
        "id": 13,
        "group": "SNOOKER THẾ GIỚI",
        "title": "Nữ cơ thủ Bai Yulu làm nên lịch sử khi đánh bại số một thế giới Wu Yize",
        "summary": (
            "Làng bi-a snooker thế giới vừa chứng kiến cột mốc chưa từng có tại giải Snooker Shoot Out diễn ra ở Blackpool nước Anh. "
            "Nữ cơ thủ người Trung Quốc Bai Yulu thi đấu bản lĩnh, vượt qua nhà đương kim vô địch thế giới kiêm số một thế giới Wu Yize với điểm số 67-47. "
            "Chiến thắng ấn tượng giúp cô trở thành nữ vận động viên đầu tiên, đánh bại một tay cơ số một thế giới ở giải đấu tính điểm chuyên nghiệp. "
            "Khoảnh khắc lịch sử này ngay lập tức nhận được nhiều lời tán dương từ giới chuyên môn và người hâm mộ bộ môn snooker quốc tế."
        ),
        "source": "BBC Sport / Sky Sports",
        "news_source": "SKY SPORTS / BBC SPORT",
        "credit": "Sky Sports",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(SKY_BAI_YULU)], "Sky Sports", "Nữ cơ thủ Bai Yulu tạo nên cột mốc lịch sử tại Snooker Shoot Out"),
            _slot("sentence", 1, [_ddgs("snooker table arena Blackpool Shoot Out"), _ddgs("professional snooker match")], "Sky Sports", "Giải Snooker Shoot Out tại Blackpool chứng kiến bất ngờ lớn"),
            _slot("sentence", 2, [_url(SKY_BAI_YULU), _ddgs("Bai Yulu snooker player")], "Sky Sports", "Bai Yulu đánh bại số 1 thế giới Wu Yize với tỷ số 67-47"),
            _slot("sentence", 3, [_ddgs("Wu Yize snooker player"), _ddgs("snooker cue ball green baize")], "Sky Sports", "Lần đầu tiên một nữ cơ thủ thắng tay cơ số một thế giới ở giải tính điểm"),
            _slot("sentence", 4, [_url(SKY_BAI_YULU)], "Sky Sports", "Chiến tích vang dội mở ra trang mới cho snooker nữ chuyên nghiệp"),
        ],
    },
    {
        "id": 14,
        "group": "U17 WORLD CUP 2026",
        "title": "Đại diện châu Phi thách thức ba ông lớn châu Âu ở bán kết U17 World Cup 2026",
        "summary": (
            "Tối nay 10 tháng 12 tại Qatar, vòng bán kết giải FIFA U17 World Cup 2026 sẽ chính thức diễn ra với hai cặp đấu rất được chờ đợi. "
            "Lúc 20 giờ, ngựa ô châu Phi U17 Senegal bước vào thử thách cực đại trước ứng viên hàng đầu U17 Tây Ban Nha. "
            "Hai giờ sau đó vào lúc 22 giờ, bóng đá châu Âu chứng kiến màn nội chiến nảy lửa giữa U17 Pháp và U17 Ý để tranh tấm vé còn lại. "
            "Theo điều lệ giải năm nay, nếu hai đội hòa nhau sau 90 phút thi đấu chính thức, trận đấu sẽ bước thẳng vào loạt sút luân lưu 11 mét mà không đá hiệp phụ."
        ),
        "source": "Thanh Niên / Dân Trí / FIFA",
        "news_source": "THANH NIÊN / DÂN TRÍ",
        "credit": "Thanh Niên / Dân Trí",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(TN_U17_SF), _url(DT_U17_SF_1)], "Thanh Niên / Dân Trí", "Hai cặp đấu bán kết U17 World Cup 2026 diễn ra tối 10 tháng 12"),
            _slot("sentence", 1, [_url(DT_U17_SF_1), _url(DT_U17_SF_2)], "Dân Trí", "Ba đại diện châu Âu cùng U17 Senegal tranh tài tại Qatar"),
            _slot("sentence", 2, [_url(DT_U17_SF_2), _url(DT_U17_SF_1)], "Dân Trí", "U17 Senegal đối đầu U17 Tây Ban Nha vào lúc 20 giờ tối nay"),
            _slot("sentence", 3, [_url(TN_U17_SF), _url(DT_U17_SF_2)], "Thanh Niên / Dân Trí", "Màn đại chiến châu Âu giữa U17 Pháp và U17 Ý lúc 22 giờ"),
            _slot("sentence", 4, [_url(DT_U17_SF_1), _url(TN_U17_SF)], "Dân Trí / Thanh Niên", "Hai đội sẽ đá thẳng luân lưu nếu bất phân thắng bại sau 90 phút"),
        ],
    },

    # ═══════════════ CỤM 2: THỂ THAO VIỆT NAM & KHU VỰC (15–24) ═══════════════
    {
        "id": 15,
        "group": "SHOPEE CUP 2026",
        "title": "Olaha Mạnh Đức ghi bàn, CLB Công an TP.HCM vẫn hòa tiếc nuối tại Singapore",
        "summary": (
            "Tối 9 tháng 12 trên sân Bishan ở Singapore, câu lạc bộ Công an TP.HCM có chuyến làm khách trước Tampines Rovers ở lượt ba bảng A Shopee Cup. "
            "Tiền đạo nhập tịch Olaha Mạnh Đức tỏa sáng đưa đại diện Việt Nam vươn lên dẫn trước 1-0 ở phút 55 sau pha dứt điểm gọn gàng. "
            "Tuy nhiên sự thiếu tập trung ở hàng thủ khiến đội khách để Kohya Kazama gỡ hòa 1-1 cho Tampines Rovers ở phút 70. "
            "Phát biểu sau trận, huấn luyện viên Phùng Thanh Phương bày tỏ sự tiếc nuối khi các học trò bỏ lỡ nhiều cơ hội ngon ăn để định đoạt trận đấu."
        ),
        "source": "Thanh Niên / VnExpress / Tuổi Trẻ / Dân Trí",
        "news_source": "THANH NIÊN / VNEXPRESS",
        "credit": "Thanh Niên / Tuổi Trẻ / VnExpress",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(TN_CATPHCM_OLAHA), _url(VNE_CATPHCM)], "Thanh Niên / VnExpress", "CLB Công an TP.HCM hòa 1-1 trên sân Tampines Rovers"),
            _slot("sentence", 1, [_url(TN_CATPHCM_MATCH), _url(DT_CATPHCM)], "Thanh Niên / Dân Trí", "Trận đấu lượt ba bảng A Shopee Cup trên sân Bishan tối 9 tháng 12"),
            _slot("sentence", 2, [_url(TT_CATPHCM_OLAHA), _url(TN_CATPHCM_OLAHA)], "Tuổi Trẻ / Thanh Niên", "Olaha Mạnh Đức ăn mừng bàn mở tỷ số ở phút 55"),
            _slot("sentence", 3, [_url(VNE_CATPHCM), _url(DT_CATPHCM)], "VnExpress / Dân Trí", "Kohya Kazama ghi bàn gỡ hòa cho đội chủ nhà Singapore phút 70"),
            _slot("sentence", 4, [_url(TT_CATPHCM_PTP), _url(TN_CATPHCM_MATCH)], "Tuổi Trẻ / Thanh Niên", "HLV Phùng Thanh Phương tiếc nuối vì đội bỏ lỡ nhiều cơ hội"),
        ],
    },
    {
        "id": 16,
        "group": "SHOPEE CUP 2026",
        "title": "CLB Công an Hà Nội hướng tới chiến thắng trước Svay Rieng trên sân Hàng Đẫy tối 10/12",
        "summary": (
            "Vào lúc 19 giờ 30 tối nay 10 tháng 12, câu lạc bộ Công an Hà Nội sẽ tiếp đón hiện tượng Svay Rieng của Campuchia ở lượt ba bảng A Shopee Cup. "
            "Trước giờ bóng lăn, huấn luyện viên Mano Polking khẳng định mục tiêu của đội bóng ngành công an là giành trọn ba điểm để củng cố vị thế đua vô địch. "
            "Nhà cầm quân người Brazil cũng úp mở khả năng tung tiền vệ Nguyễn Quang Hải vào sân nhằm gia tăng sức sáng tạo cho hàng công. "
            "Với điểm tựa sân nhà Hàng Đẫy cùng phong độ cao của tiền đạo Alan, Công an Hà Nội được đánh giá nắm nhiều lợi thế để giải mã đối thủ."
        ),
        "source": "Thanh Niên / Tuổi Trẻ / VOV",
        "news_source": "THANH NIÊN / TUỔI TRẺ",
        "credit": "Thanh Niên / Tuổi Trẻ",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(TN_CAHN_1), _url(TT_CAHN_POLKING)], "Thanh Niên / Tuổi Trẻ", "CLB Công an Hà Nội sẵn sàng đấu Svay Rieng lúc 19 giờ 30 tối 10 tháng 12"),
            _slot("sentence", 1, [_url(TN_CAHN_2), _url(TN_CAHN_1)], "Thanh Niên", "Lượt trận thứ ba bảng A giải vô địch các câu lạc bộ Đông Nam Á"),
            _slot("sentence", 2, [_url(TT_CAHN_POLKING), _url(TN_CAHN_2)], "Tuổi Trẻ / Thanh Niên", "HLV Mano Polking quyết tâm giành ba điểm trên sân Hàng Đẫy"),
            _slot("sentence", 3, [_url(TN_CAHN_1), _url(TT_CAHN_POLKING)], "Thanh Niên / Tuổi Trẻ", "Khả năng ra sân của Quang Hải được bỏ ngỏ trước giờ thi đấu"),
            _slot("sentence", 4, [_url(TN_CAHN_2), _url(TN_CAHN_1)], "Thanh Niên", "Tiền đạo Alan được kỳ vọng bùng nổ giúp đại diện V-League chiến thắng"),
        ],
    },
    {
        "id": 17,
        "group": "ĐẠI HỘI THỂ THAO 2026",
        "title": "TP.HCM vượt 500 huy chương, lực sĩ Hải Phòng phá kỷ lục quốc gia mức tạ 206 kg",
        "summary": (
            "Tính đến tối 9 tháng 12 tại Đại hội Thể thao toàn quốc lần thứ X, đoàn chủ nhà TP.HCM vững vàng dẫn đầu với 190 huy chương vàng và tổng 532 huy chương. "
            "Đứng thứ hai là đoàn Hà Nội với 159 huy chương vàng trong tổng số 418 huy chương, tiếp theo là Quân đội với 76 huy chương vàng. "
            "Đoàn Hải Phòng bứt phá ấn tượng lên hạng tư với 62 huy chương vàng, xếp ngay trên Công an Nhân dân với 54 huy chương vàng. "
            "Trên sàn cử tạ ngày 9 tháng 12, lực sĩ Trần Đình Thắng của Hải Phòng giành huy chương vàng hạng 110 kg nam, phá kỷ lục quốc gia lẫn Đại hội với mức cử đẩy 206 kg."
        ),
        "source": "Tuổi Trẻ / Báo Hải Phòng / Thanh Niên",
        "news_source": "TUỔI TRẺ / BÁO HẢI PHÒNG",
        "credit": "Tuổi Trẻ / Thanh Niên",
        "voice_preset": "primary",
        "sentence_charts": {
            "2": {
                "kind": "stat_bars",
                "kicker": "BẢNG TỔNG SẮP ĐẠI HỘI THỂ THAO TOÀN QUỐC • TỐI 09/12",
                "title": "Top 5 đoàn dẫn đầu huy chương vàng",
                "unit": "Tính đến 19h30 ngày 9/12/2026",
                "items": [
                    {"label": "1. TP.HCM (Tổng 532 huy chương)", "value": 100, "display": "190 HCV", "highlight": True},
                    {"label": "2. Hà Nội (Tổng 418 huy chương)", "value": 84, "display": "159 HCV", "color": "linear-gradient(90deg, #38BDF8, #06B6D4)"},
                    {"label": "3. Quân đội", "value": 40, "display": "76 HCV", "color": "linear-gradient(90deg, #10B981, #34D399)"},
                    {"label": "4. Hải Phòng (Trần Đình Thắng 206 kg)", "value": 33, "display": "62 HCV", "color": "linear-gradient(90deg, #F59E0B, #FBBF24)"},
                    {"label": "5. Công an Nhân dân", "value": 28, "display": "54 HCV", "color": "linear-gradient(90deg, #64748B, #94A3B8)"},
                ],
                "exit_fx": "clip_wipe_left",
            },
        },
        "slots": [
            _slot("title", 0, [_url(TT_DH_1), _url(TN_DH_PHUTHO)], "Tuổi Trẻ / Thanh Niên", "Đoàn TP.HCM vượt mốc 500 huy chương tại Đại hội Thể thao toàn quốc 2026"),
            _slot("sentence", 1, [_url(TN_DH_PHUTHO), _url(TT_DH_1)], "Thanh Niên / Tuổi Trẻ", "TP.HCM dẫn đầu với 190 HCV và tổng cộng 532 huy chương"),
            _slot("sentence", 2, [_url(TT_DH_DOAN), _ddgs("Đại hội Thể thao toàn quốc 2026 TP.HCM")], "Tuổi Trẻ", "Hà Nội và Quân đội giữ vững hai vị trí kế tiếp trên bảng tổng sắp"),
            _slot("sentence", 3, [_ddgs("bơi lội Đại hội Thể thao toàn quốc"), _url(TN_DH_PHUTHO)], "Thanh Niên", "Hải Phòng bứt phá mạnh mẽ lên vị trí thứ tư toàn đoàn"),
            _slot("sentence", 4, [_url(TT_DH_1), _ddgs("cử tạ Việt Nam thi đấu Đại hội")], "Báo Hải Phòng / Tuổi Trẻ", "Trần Đình Thắng chinh phục mức tạ cử đẩy 206 kg lập kỷ lục quốc gia"),
        ],
    },
    {
        "id": 18,
        "group": "ĐẠI HỘI THỂ THAO 2026",
        "title": "Bóng chuyền Quân đội thắng kép cả nam và nữ trước chủ nhà TP.HCM để vào chung kết",
        "summary": (
            "Hai trận bán kết bóng chuyền trong nhà ngày 9 tháng 12 tại Nhà thi đấu Rạch Miễu, diễn ra kịch tính giữa các đội Quân đội và chủ nhà TP.HCM. "
            "Ở nội dung nữ, đối chuyền Hoàng Thị Kiều Trinh thi đấu nổi bật giúp đội nữ Quân đội thắng nhanh TP.HCM 3-0 với các tỷ số 25-18, 25-22 và 25-16. "
            "Trong khi đó ở bán kết nam, dù dẫn trước hai ván rồi bị TP.HCM gỡ hòa 2-2, các chàng trai Quân đội vẫn thắng 15-10 ở ván năm để khép lại trận đấu 3-2. "
            "Chiều nay 10 tháng 12, hai suất chung kết còn lại sẽ được định đoạt, qua cặp bán kết nữ Hà Nội gặp Tây Ninh và nam Công an Nhân dân đấu Ninh Bình."
        ),
        "source": "Thanh Niên / Tuổi Trẻ / Dân Trí / Bongdaplus",
        "news_source": "THANH NIÊN / DÂN TRÍ",
        "credit": "Thanh Niên / Tuổi Trẻ / Dân Trí",
        "voice_preset": "secondary",
        "sentence_charts": {
            "3": {
                "kind": "match_scoreboard",
                "league": "BÁN KẾT BÓNG CHUYỀN NAM • RẠCH MIỄU",
                "title": "Nam Quân đội thắng nghẹt thở TP.HCM sau 5 ván đấu",
                "venue": "TP. HỒ CHÍ MINH",
                "status": "KẾT THÚC",
                "home": {"name": "Quân đội (Nam)", "score": 3, "color": "#06B6D4", "note": "Vào chung kết • Nữ cũng thắng 3-0"},
                "away": {"name": "TP.HCM (Nam)", "score": 2, "color": "#F59E0B", "note": "Gỡ hòa 2-2 nhưng thua 10-15 ván 5"},
                "events": [
                    {"minute": "Ván 1-2", "player": "Quân đội dẫn 25-20, 25-23", "team": "Quân đội"},
                    {"minute": "Ván 3-4", "player": "TP.HCM gỡ hòa 25-23, 25-20", "team": "TP.HCM"},
                    {"minute": "Ván 5", "player": "Quân đội thắng quyết định 15-10", "team": "Quân đội"},
                ],
                "exit_fx": "fold_vertical",
            },
        },
        "slots": [
            _slot("title", 0, [_url(TN_VB_KIEU_TRINH), _url(DT_VB_BK)], "Thanh Niên / Dân Trí", "Cả nam và nữ Quân đội đều thắng chủ nhà TP.HCM ở bán kết"),
            _slot("sentence", 1, [_url(DT_VB_BK), _url(TN_VB_KIEU_TRINH)], "Dân Trí / Thanh Niên", "Các trận bán kết đầy duyên nợ tại Nhà thi đấu Rạch Miễu ngày 9 tháng 12"),
            _slot("sentence", 2, [_url(TN_VB_KIEU_TRINH), _ddgs("Hoàng Thị Kiều Trinh bóng chuyền Quân đội")], "Thanh Niên", "Hoàng Thị Kiều Trinh đưa đội nữ Quân đội thắng trắng 3-0"),
            _slot("sentence", 3, [_url(DT_VB_BK), _ddgs("bóng chuyền nam Quân đội Nguyễn Ngọc Thuân")], "Dân Trí / Bongdaplus", "Đội nam Quân đội vượt qua TP.HCM với tỷ số 3-2 sau ván năm căng thẳng"),
            _slot("sentence", 4, [_url(TT_VB_TAY_NINH), _url(DT_VB_BK)], "Tuổi Trẻ / Dân Trí", "Nữ Hà Nội tái đấu Tây Ninh và nam Công an Nhân dân gặp Ninh Bình ngày 10 tháng 12"),
        ],
    },
    {
        "id": 19,
        "group": "ĐẠI HỘI THỂ THAO 2026",
        "title": "Đoàn Công an Nhân dân giành 4 trên 5 HCV pickleball giữa tranh cãi vợt sai quy định",
        "summary": (
            "Ngay trong lần đầu tiên môn pickleball góp mặt tại Đại hội Thể thao toàn quốc 2026, đoàn Công an Nhân dân đã khẳng định sức mạnh vượt trội. "
            "Sở hữu dàn tay vợt hàng đầu như Trương Vinh Hiển, Đỗ Minh Quân, Huỳnh Phương Đài Trang và Sophia Ngọc Nhi, đoàn thâu tóm 4 trong tổng số 5 huy chương vàng. "
            "Tấm huy chương vàng duy nhất không thuộc về Công an Nhân dân là nội dung đơn nam của tay vợt Phúc Huỳnh thuộc đoàn TP.HCM. "
            "Tuy vậy giải đấu cũng dậy sóng tranh luận, sau án xử thua 0-2 ở bán kết đôi nữ đối với cặp vận động viên Hải Phòng vì dùng vợt sai tem kiểm định."
        ),
        "source": "Thanh Niên / Dân Trí / Lao Động",
        "news_source": "THANH NIÊN / DÂN TRÍ",
        "credit": "Thanh Niên / Dân Trí",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(TN_PICKLE_CAND), _url(DT_PICKLE_1)], "Thanh Niên / Dân Trí", "Đoàn Công an Nhân dân giành 4 trên 5 HCV môn pickleball"),
            _slot("sentence", 1, [_url(DT_PICKLE_1), _url(TN_PICKLE_CAND)], "Dân Trí / Thanh Niên", "Môn pickleball khép lại ấn tượng tại Đại hội Thể thao toàn quốc 2026"),
            _slot("sentence", 2, [_url(TN_PICKLE_CAND), _url(DT_PICKLE_2)], "Thanh Niên / Dân Trí", "Dàn sao của Công an Nhân dân thống trị cả bốn nội dung"),
            _slot("sentence", 3, [_ddgs("Phúc Huỳnh pickleball Việt Nam"), _url(TN_PICKLE_CAND)], "Thanh Niên", "Phúc Huỳnh mang về tấm HCV đơn nam cho đoàn TP.HCM"),
            _slot("sentence", 4, [_url(DT_PICKLE_2), _url(DT_PICKLE_1)], "Dân Trí", "Án xử thua đôi nữ Hải Phòng vì lỗi tem vợt gây nhiều tranh luận"),
        ],
    },
    {
        "id": 20,
        "group": "CỜ VUA QUỐC TẾ",
        "title": "Vượt hơn 800 ứng viên, Lê Quang Liêm được FIDE bổ nhiệm vào Ủy ban Huấn luyện",
        "summary": (
            "Bên cạnh phong độ thi đấu ấn tượng giúp trở lại hạng 15 thế giới với hệ số Elo 2731, đại kiện tướng Lê Quang Liêm vừa đón tin vui lớn từ FIDE. "
            "Liên đoàn Cờ vua thế giới chính thức bổ nhiệm kỳ thủ số một Việt Nam làm thành viên Ủy ban Huấn luyện nhiệm kỳ mới. "
            "Theo công bố từ Tuổi Trẻ, anh đã vượt qua hơn 800 hồ sơ ứng viên từ các liên đoàn quốc gia và châu lục trên toàn cầu, để lọt vào danh sách 24 chuyên gia hàng đầu. "
            "Lê Quang Liêm cũng là đại diện duy nhất của khu vực Đông Nam Á góp mặt trong cơ quan chuyên môn giàu uy tín này."
        ),
        "source": "Tuổi Trẻ / Thể Thao Văn Hóa / FIDE",
        "news_source": "TUỔI TRẺ / FIDE",
        "credit": "Tuổi Trẻ",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(TT_LQL_FIDE), _ddgs("Lê Quang Liêm cờ vua FIDE")], "Tuổi Trẻ", "Lê Quang Liêm được FIDE bổ nhiệm vào Ủy ban Huấn luyện thế giới"),
            _slot("sentence", 1, [_ddgs("Lê Quang Liêm đại kiện tướng cờ vua"), _url(TT_LQL_FIDE)], "Tuổi Trẻ / FIDE", "Kỳ thủ Việt Nam vừa trở lại top 15 thế giới với Elo 2731"),
            _slot("sentence", 2, [_url(TT_LQL_FIDE), _ddgs("FIDE World Chess Federation")], "Tuổi Trẻ", "Anh chính thức gia nhập hội đồng chuyên môn của Liên đoàn Cờ vua thế giới"),
            _slot("sentence", 3, [_ddgs("Le Quang Liem chess tournament"), _url(TT_LQL_FIDE)], "Tuổi Trẻ", "Vượt qua hơn 800 ứng viên để góp mặt trong nhóm 24 chuyên gia"),
            _slot("sentence", 4, [_url(TT_LQL_FIDE), _ddgs("Le Quang Liem Webster University chess")], "Tuổi Trẻ", "Đại diện duy nhất của Đông Nam Á trong Ủy ban Huấn luyện FIDE"),
        ],
    },
    {
        "id": 21,
        "group": "BILLIARDS QUỐC TẾ",
        "title": "Trần Quyết Chiến ngược dòng thắng người khổng lồ Hà Lan, hẹn đấu số 1 thế giới",
        "summary": (
            "Đêm 9 tháng 12 ở vòng loại cuối World Cup billiards Hurghada tại Ai Cập, Trần Quyết Chiến có màn ngược dòng mãn nhãn trước tay cơ cao hai mét không hai Sam Van Etten. "
            "Dù bị dẫn trước tới 0-9 ngay đầu trận, cơ thủ số một Việt Nam vẫn bình tĩnh tung lượt cơ ghi tám điểm để thắng chung cuộc 40-29 và đứng nhất bảng C. "
            "Chiến thắng giúp Quyết Chiến hội ngộ ba đồng hương vào thẳng gồm Bao Phương Vinh, Chiêm Hồng Thái và Trần Thanh Lực ở vòng đấu chính hôm 10 tháng 12, nơi anh đối đầu số một thế giới Cho Myung-woo. "
            "Ở bảng đấu khác, tay cơ Phạm Quốc Thuận thắng một và thua một trước Ruben Legazpi nên dừng bước đáng tiếc ở hạng 17 chung cuộc."
        ),
        "source": "Thanh Niên / Lao Động / UMB",
        "news_source": "THANH NIÊN / LAO ĐỘNG",
        "credit": "Thanh Niên / UMB",
        "voice_preset": "primary",
        "sentence_charts": {
            "2": {
                "kind": "hud_kpi_card",
                "badge": "WORLD CUP BILLIARDS HURGHADA 2026 • AI CẬP",
                "big_value": "40 – 29 (4 CƠ THỦ)",
                "label": "Trần Quyết Chiến ngược dòng từ 0-9 trước Sam Van Etten để đứng nhất bảng C",
                "sub": "Cùng Bao Phương Vinh, Chiêm Hồng Thái, Trần Thanh Lực vào vòng 32 tay cơ mạnh nhất",
                "exit_fx": "zoom_dissolve",
            },
        },
        "slots": [
            _slot("title", 0, [_url(TN_BIL_TQC_1), _url(TN_BIL_TQC_2)], "Thanh Niên", "Trần Quyết Chiến ngược dòng thắng Sam Van Etten vào vòng đấu chính"),
            _slot("sentence", 1, [_url(TN_BIL_TQC_3), _url(TN_BIL_TQC_1)], "Thanh Niên", "Tay cơ Việt Nam vượt qua vòng loại cuối cùng tối 9 tháng 12 tại Ai Cập"),
            _slot("sentence", 2, [_url(TN_BIL_TQC_1), _url(TN_BIL_TQC_3)], "Thanh Niên", "Ngược dòng từ thế bị dẫn 0-9 bằng sê-ri 8 điểm để thắng 40-29"),
            _slot("sentence", 3, [_url(TN_BIL_TQC_2), _ddgs("Bao Phương Vinh billiards carom")], "Thanh Niên", "Bốn cơ thủ Việt Nam tranh tài vòng chính ngày 10 tháng 12, Quyết Chiến gặp Cho Myung-woo"),
            _slot("sentence", 4, [_ddgs("Phạm Quốc Thuận billiards carom"), _url(TN_BIL_TQC_3)], "Thanh Niên", "Phạm Quốc Thuận xếp hạng 17 chung cuộc và dừng bước sát vòng chính"),
        ],
    },
    {
        "id": 22,
        "group": "BÓNG ĐÁ VIỆT NAM",
        "title": "FIFA biểu dương bóng đá trẻ Việt Nam, báo Indonesia khen ngợi nền móng nhân sự",
        "summary": (
            "Tối 9 tháng 12, trang chủ Liên đoàn Bóng đá thế giới FIFA đăng tải bài viết đánh giá cao bước tiến của các đội tuyển trẻ, trong đó đặc biệt nhắc tên U17 Việt Nam. "
            "FIFA ấn tượng với tinh thần thi đấu kiên cường của các tân binh Việt Nam trong lần đầu dự U17 World Cup 2026 tại Qatar, cùng những bàn thắng đẹp vào lưới đối thủ mạnh. "
            "Cùng ngày, tờ Super Ball của Indonesia nhận định, bóng đá Việt Nam đang gặt hái trái ngọt dài hạn nhờ quyết định trẻ hóa lứa cầu thủ từ thời huấn luyện viên Philippe Troussier. "
            "Theo đánh giá của giới chuyên môn trong nước, nền tảng giàu thể hình và kinh nghiệm giúp U23 Việt Nam hứa hẹn tạo thành tập thể rất mạnh cho các chiến dịch năm 2027."
        ),
        "source": "Tuổi Trẻ / Thanh Niên / Dân Trí",
        "news_source": "TUỔI TRẺ / THANH NIÊN",
        "credit": "Tuổi Trẻ / Thanh Niên / Dân Trí",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(TT_FIFA_U17), _url(TN_U23_2027)], "Tuổi Trẻ / Thanh Niên", "FIFA dành lời khen ngợi cho bước tiến của bóng đá trẻ Việt Nam"),
            _slot("sentence", 1, [_ddgs("U17 Vietnam FIFA World Cup 2026"), _url(TN_U23_2027)], "Tuổi Trẻ", "Trang chủ FIFA biểu dương màn trình diễn của U17 Việt Nam tại Qatar"),
            _slot("sentence", 2, [_url(TT_FIFA_U17), _ddgs("U17 Việt Nam thi đấu quốc tế")], "Tuổi Trẻ", "Dấu ấn chuyên môn từ lứa cầu thủ trẻ trong lần đầu dự sân chơi thế giới"),
            _slot("sentence", 3, [_url(DT_TROUSSIER), _url(TN_U23_2027)], "Dân Trí / Thanh Niên", "Báo Indonesia nhìn nhận lứa trẻ Việt Nam hưởng lợi từ nền móng trước đây"),
            _slot("sentence", 4, [_url(TN_U23_2027), _url(TT_FIFA_U17)], "Thanh Niên / Tuổi Trẻ", "Thế hệ U23 giàu thể hình sẵn sàng cho các giải đấu lớn năm 2027"),
        ],
    },
    {
        "id": 23,
        "group": "BÓNG ĐÁ VIỆT NAM",
        "title": "Báo động hàng công đội tuyển Việt Nam khi tiền đạo nội vắng bóng ở top ghi bàn V-League",
        "summary": (
            "Trái ngược với tín hiệu tích cực ở các tuyến trẻ, hàng công đội tuyển Việt Nam lại đang gây lo âu lớn từ thống kê giải vô địch quốc gia V-League 2026–2027. "
            "Theo số liệu của ban tổ chức sau mười vòng đấu đầu tiên, không có bất kỳ tiền đạo nội nào đang khoác áo đội tuyển quốc gia góp mặt trong top mười chân sút dẫn đầu. "
            "Phần lớn danh sách ghi bàn đều thuộc về ngoại binh hoặc các tiền vệ, trong lúc nhiều tiền đạo chủ lực gặp chấn thương dài hạn hoặc sa sút phong độ tại câu lạc bộ. "
            "Thực trạng khan hiếm bàn thắng của chân sút nội, đặt ra bài toán nhân sự không nhỏ cho ban huấn luyện trước các trận đấu quan trọng sắp tới."
        ),
        "source": "Thanh Niên",
        "news_source": "THANH NIÊN",
        "credit": "Thanh Niên",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(TN_STRIKERS_VN), _ddgs("đội tuyển Việt Nam V-League")], "Thanh Niên", "Các tiền đạo nội vắng bóng ở nhóm đầu ghi bàn V-League"),
            _slot("sentence", 1, [_ddgs("V-League 2026 bóng đá Việt Nam"), _ddgs("sân vận động Hàng Đẫy V-League")], "Thanh Niên", "Nỗi lo hàng công đội tuyển Việt Nam từ thực tế giải quốc nội"),
            _slot("sentence", 2, [_url(TN_STRIKERS_VN), _ddgs("tiền đạo Việt Nam ghi bàn V-League")], "Thanh Niên", "Sau 10 vòng đấu chưa có tiền đạo đội tuyển nào lọt top 10 ghi bàn"),
            _slot("sentence", 3, [_ddgs("ngoại binh V-League thi đấu"), _ddgs("bóng đá V-League câu lạc bộ")], "Thanh Niên", "Ngoại binh chiếm ưu thế áp đảo trên danh sách dội bom của giải"),
            _slot("sentence", 4, [_url(TN_STRIKERS_VN), _ddgs("đội tuyển bóng đá Việt Nam tập luyện")], "Thanh Niên", "Thách thức tìm kiếm phong độ ghi bàn cho hàng công đội tuyển quốc gia"),
        ],
    },
    {
        "id": 24,
        "group": "CHÍNH SÁCH THỂ THAO",
        "title": "Đề xuất đặt cược hợp pháp Ngoại hạng Anh tại Việt Nam với hạn mức 10 triệu đồng mỗi ngày",
        "summary": (
            "Bộ Tài chính đang hoàn thiện dự thảo nghị định mới thay thế Nghị định năm 2017, nhằm tháo gỡ nút thắt cho hoạt động kinh doanh đặt cược bóng đá quốc tế. "
            "Điểm đáng chú ý nhất là đề xuất mở rộng danh mục cho phép đặt cược các giải vô địch hàng đầu châu Âu như Ngoại hạng Anh, La Liga, Serie A và Bundesliga. "
            "Bên cạnh điểm bán truyền thống và điện thoại, dự thảo bổ sung phương thức phân phối qua internet với hạn mức tối đa 10 triệu đồng mỗi người mỗi ngày. "
            "Nếu được cấp có thẩm quyền thông qua theo đúng lộ trình, nghị định mới dự kiến sẽ chính thức có hiệu lực trước ngày 1 tháng 3 năm 2027."
        ),
        "source": "Thanh Niên / Dân Trí",
        "news_source": "THANH NIÊN / DÂN TRÍ",
        "credit": "Thanh Niên",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(TN_BETTING_PL), _ddgs("Premier League football match England")], "Thanh Niên", "Đề xuất mở đặt cược hợp pháp Ngoại hạng Anh và các giải hàng đầu châu Âu"),
            _slot("sentence", 1, [_ddgs("Premier League match ball stadium"), _ddgs("bóng đá Ngoại hạng Anh")], "Thanh Niên / Dân Trí", "Bộ Tài chính hoàn thiện dự thảo nghị định mới về đặt cược thể thao"),
            _slot("sentence", 2, [_url(TN_BETTING_PL), _ddgs("Premier League La Liga Serie A Bundesliga")], "Thanh Niên", "Danh mục mở rộng tới Ngoại hạng Anh, La Liga, Serie A, Bundesliga"),
            _slot("sentence", 3, [_ddgs("sân vận động bóng đá Ngoại hạng Anh"), _ddgs("football fans stadium England")], "Dân Trí", "Đề xuất cho phép đặt cược qua internet tối đa 10 triệu đồng mỗi ngày"),
            _slot("sentence", 4, [_url(TN_BETTING_PL), _ddgs("trận đấu Ngoại hạng Anh tối cuối tuần")], "Thanh Niên / Dân Trí", "Nghị định mới dự kiến có hiệu lực từ trước tháng 3 năm 2027"),
        ],
    },

    # ═══════════════ MỤC 25: CÁC TIN THỂ THAO KHÁC (CÂU LIÊN KẾT GIỌNG NAM -> GIỌNG NỮ ĐỌC TIN) ═══════════════
    {
        "id": 25,
        "group": "CÁC TIN THỂ THAO KHÁC",
        "title": "Điểm nhanh các tin thể thao đáng chú ý khác",
        "title_voice_preset": "primary",
        "spoken_title": "Đó là 24 tin thể thao nổi bật nhất hôm nay. Tiếp theo đây, mời quý vị cùng điểm nhanh các tin thể thao bên lề đáng chú ý khác.",
        "summary": (
            "Ở các trận đấu còn lại thuộc lượt sáu Champions League rạng sáng 10 tháng 12, Lens đại thắng Bodø/Glimt 4-0 nhờ cú đúp bàn thắng và hai kiến tạo của Florian Thauvin, còn Shakhtar Donetsk hạ Slovan Bratislava 3-0. "
            "Cùng lượt trận này, Lille thắng tối thiểu Stuttgart 1-0 nhờ bàn sớm của Ayase Ueda, PSV Eindhoven hòa Atlético Madrid 1-1, Real Betis hòa Como 0-0, trong khi LASK hòa Fenerbahçe 2-2. "
            "Quay về Đại hội Thể thao toàn quốc 2026, nhà vô địch ASIAD Trần Thị Ngọc Yến cùng đồng đội Đồng Tháp thắng Bắc Ninh 2-0 giành huy chương vàng cầu mây đôi nữ. "
            "Bên cạnh đó, thành phố Hồ Chí Minh tự tin hướng tới đăng cai SEA Games, nhờ hạ tầng hiện đại và giá trị truyền thông hơn một triệu USD từ đại hội. "
            "Trên mạng xã hội quốc tế, con trai siêu sao Cristiano Ronaldo gây chú ý khi chọn áo số 67 theo trào lưu giới trẻ trong ngày ra mắt đội U18 Al Nassr. "
            "Tại giải nhà nghề Mỹ MLS, đội trưởng Vancouver Whitecaps Ryan Gauld góp một bàn cùng ba kiến tạo giúp đội thắng San Jose Earthquakes 4-2 để vào chung kết miền Tây. "
            "Ở Australia, nữ tiến sĩ Jess Hill kéo theo chiếc ôtô hoàn thành cự ly marathon hơn 42 kilômét, mất hơn 14 giờ để gây quỹ cho vận động viên khuyết tật. "
            "Khép lại bản tin, giải võ tổng hợp UFC công bố sự kiện Cleveland tháng 2 năm 2027 với trận giải nghệ của cựu vô địch Cody Garbrandt, trong lúc Alex Pereira chuẩn bị đối đầu Sergei Pavlovich tại UFC 335."
        ),
        "source": "UEFA / BBC Sport / The Guardian / Thanh Niên / Tuổi Trẻ / VnExpress",
        "news_source": "TỔNG HỢP QUỐC TẾ & VIỆT NAM",
        "credit": "UEFA / Tuổi Trẻ / Thanh Niên / VnExpress",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(TN_TPHCM_SEAGAMES), _url(VNE_JESS_HILL)], "Thanh Niên / VnExpress", "Tổng hợp các tin thể thao bên lề đáng chú ý khác"),
            _slot("sentence", 1, [_ddgs("RC Lens Florian Thauvin football"), _ddgs("Shakhtar Donetsk Champions League")], "UEFA / Fox Sports", "Lens thắng đậm 4-0 và Shakhtar Donetsk đánh bại Slovan Bratislava 3-0"),
            _slot("sentence", 2, [_ddgs("LOSC Lille Ayase Ueda VfB Stuttgart"), _ddgs("Atletico Madrid PSV Champions League")], "UEFA / Bundesliga", "Lille hạ Stuttgart, PSV hòa Atlético Madrid và Real Betis chia điểm Como"),
            _slot("sentence", 3, [_ddgs("Trần Thị Ngọc Yến cầu mây Việt Nam"), _url(TN_TPHCM_SEAGAMES)], "Webthethao / Thanh Niên", "Trần Thị Ngọc Yến giành HCV cầu mây đôi nữ tại Đại hội 2026"),
            _slot("sentence", 4, [_url(TN_TPHCM_SEAGAMES), _ddgs("nhà thi đấu Phú Thọ TP.HCM")], "Thanh Niên", "TP.HCM tự tin đăng cai SEA Games nhờ thành công từ Đại hội toàn quốc"),
            _slot("sentence", 5, [_url(TT_CR_JR_67), _ddgs("Cristiano Ronaldo Jr Al Nassr")], "Tuổi Trẻ", "Cristiano Ronaldo Jr. khoác áo số 67 trong ngày ra mắt U18 Al Nassr"),
            _slot("sentence", 6, [_ddgs("Ryan Gauld Vancouver Whitecaps MLS"), _ddgs("Vancouver Whitecaps celebration MLS")], "BBC Sport", "Ryan Gauld góp 1 bàn 3 kiến tạo đưa Vancouver Whitecaps vào chung kết miền Tây"),
            _slot("sentence", 7, [_url(VNE_JESS_HILL), _url(VNE_JESS_HILL_2)], "VnExpress", "Nữ tiến sĩ Australia kéo ôtô suốt cự ly marathon để làm từ thiện"),
            _slot("sentence", 8, [_ddgs("Alex Pereira UFC heavyweight"), _ddgs("Cody Garbrandt UFC octagon")], "UFC / Sportsnet", "UFC công bố sự kiện Cleveland 2027 và cặp đấu của Alex Pereira"),
        ],
    },
]
