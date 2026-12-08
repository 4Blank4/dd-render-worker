# -*- coding: utf-8 -*-
"""
daily_08_12_data.py — Dữ liệu kịch bản & kế hoạch hình ảnh bản tin 16:9 ngày 08.12.2026
Tuân thủ quy chuẩn:
  - Mở đầu (00): Shutter Trailer (intro_mode='shutter_trailer', ngày 08 chẵn)
    & Thoại Open-Loop Hook (22–28s, Zero-Spoiler, post_pause_sec=0.75)
  - 23 bản tin chính độc lập (01–23): Thế giới & Tin nóng trước (01–15) -> Việt Nam & Khu vực sau (16–23),
    1 sự kiện / 1 vấn đề = 1 tin (Anti-Bundling), luân phiên Nam/Nữ
  - Mục 24 (CÁC TIN THỂ THAO KHÁC): Câu liên kết giọng Nam -> Giọng Nữ Ngọc Huyền điểm nhanh 10 tin bên lề
  - Thị giác v2.5 chống khuôn mẫu: chỉ gắn `sentence_charts` có chọn lọc cho 10 tin giàu số liệu/quote nhất,
    13 tin còn lại giữ thuần ảnh báo chí đa tầng
  - Tin 13 (Thando Mngomeni qua đời): áp dụng Memorial Grayscale trong prepare_daily_08_12.py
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


# ── URL ảnh báo chí sạch HD 07.12 – 08.12.2026 (Việt Nam & Thế giới) ──

# Tin 01: IFR điều tra lãnh đạo Man City
VNE_MC_IFR = "https://i1-thethao.vnecdn.net/2026/12/08/ap26340605223373-1796682449-7101-1796682654.jpg?w=1200&h=675&q=100&dpr=1&fit=crop&s=DoRT-vd7otdmoHCPG3k5aw"
DT_MC_1 = "https://cdnphoto.dantri.com.vn/DpLlQtUhHY-AfgtEuWBdkTw18Yg=/zoom/1200_630/2026/12/07/man-city-cropped-cropped-1796657963582.jpg"
DT_MC_2 = "https://cdnphoto.dantri.com.vn/rIDRw9C3OILxY008xgPjgJeAFus=/thumb_w/1020/2026/12/07/man-city-1796656884221.jpg"
DT_MC_3 = "https://cdnphoto.dantri.com.vn/r4iCmoxswsg1BQ_2f-E5jx3dD1s=/thumb_w/1020/2026/12/07/man-city-2-1796656883576.jpg"
DT_MC_4 = "https://cdnphoto.dantri.com.vn/cQmXU60-mHPAcs8utr8h2z8F77I=/thumb_w/1020/2026/12/07/man-city-3-1796657101825.jpg"
BBC_MC_EXEC = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/2538/live/75119ab0-f266-11f1-96a0-edd3735fea89.jpg"
SKY_MC_MARESCA = "https://e0.365dm.com/26/10/1600x900/skysports-enzo-maresca-man-city_7371895.jpg?20261009101900&outputformat=webp"
GUA_MC_IFR = "https://i.guim.co.uk/img/media/ed72fe83264627a4f9fcd667cbdd7bf7407f3fdb/0_0_5184_3456/master/5184.jpg?width=1200&dpr=1&s=none&crop=none"

# Tin 02: Jeff Bezos được duyệt mua 38% cổ phần Liverpool
GUA_LIV_BEZOS = "https://i.guim.co.uk/img/media/cc66d9fe7934f5467c442e53947402b9aff8f76d/458_0_4583_3667/master/4583.jpg?width=1200&dpr=1&s=none&crop=none"
GUA_LIV_ANFIELD = "https://i.guim.co.uk/img/media/65b0be97ef33fc79d74968b4c6a16b1a5c65de7d/0_0_5448_3649/master/5448.jpg?width=1200&dpr=1&s=none&crop=none"

# Tin 03: CĐV tới nhà CEO Man Utd Omar Berrada & tin đồn Saudi 10 tỷ USD
VNE_MU_BERRADA = "https://i1-thethao.vnecdn.net/2026/12/08/ap26339515356986-1796681267-3293-1796681387.jpg?w=1200&h=675&q=100&dpr=1&fit=crop&s=OBH-_exYXhA-qCvBqrQ-dA"
VNE_MU_PROTEST = "https://i1-thethao.vnecdn.net/2026/12/08/Man-Utd-Coventry-2829-1796685187.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=An_GpneXFbA4klMJBy7WIw"
TT_MU_RATCLIFFE = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/7/man-united-jim-ratcliffe-1796642939695165699505.jpg"
TT_MU_SAUDI = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/7/6zjhtqbwj2opb4xtopshqnnqvb5sizi6j6a2lpwmikkvxre6pe-wbmmkcevr3tkz7yuc8yopgzmkzj49f7-olgb7hcy1g0ugilgjjb00f3j94e9vbcp720hdpywtb0uavullfdxumiywui-17966434713411247917630.jpg"
DT_MU_FAN = "https://cdnphoto.dantri.com.vn/zegMgk4fJnSnHLGZkeyinFSJNkc=/zoom/1200_630/2026/12/07/112931951-16349049-image-a-701796568690338-cropped-1796631825505.jpg"

# Tin 04: Pochettino chỉ trích Ngoại hạng Anh vụ Leny Yoro
BBC_YORO_1 = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/fc4c/live/e8495120-f23a-11f1-99a1-253766e7ad8b.jpg"
BBC_YORO_2 = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/1343/live/1ea01110-f253-11f1-99b6-a35a62fa4264.jpg"
BBC_POCH = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/561c/live/2c8292a0-eeda-11ee-b0e1-b9dd5ac46984.jpg"

# Tin 05: Bốc thăm Vòng 3 FA Cup 2026/27
SKY_FACUP_CHELSEA_MU = "https://e0.365dm.com/26/12/1600x900/skysports-chelsea-manchester-united_7427338.jpg?20261207191118&outputformat=webp"
BBC_FACUP_TROPHY = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/edc6/live/ec874e80-f272-11f1-bd79-bb64d71299ee.jpg"
BBC_FACUP_STADIUM = "https://ichef.bbci.co.uk/ace/standard/3840/cpsprodpb/91b6/live/4a573810-8e3b-11f0-9cf6-cbf3e73ce2b9.jpg"
GUA_FACUP_DRAW = "https://i.guim.co.uk/img/media/d38c2a6567bdae4dbc1e3fd92134b03a02912b57/418_0_4191_3352/master/4191.jpg?width=1200&dpr=1&s=none&crop=none"

# Tin 06: Pháp phá âm mưu bắt cóc Kylian Mbappé
VNE_MBAPPE_1 = "https://i1-thethao.vnecdn.net/2026/12/08/ap26340619444480-1796679338-5764-1796679370.jpg?w=1200&h=675&q=100&dpr=1&fit=crop&s=EfvOQvsmCRBKRcyLkfL51w"
TT_MBAPPE_1 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/7/mbappe-bat-coc-17966465509341470321684.jpg"
TT_MBAPPE_2 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/7/6uotkrhkurihuojxazyzldndjrunt2siocwzhrbogxer7ntinzlu8mc70uw7mm0qadvokwlohj1b2ityh0ffurevvmhwzsgbghjlgojs9ztr5eg8bfjz4pgwai4oscla0c3dwyl05xakhhi-1796646996057957010432.jpg"

# Tin 07: U17 Nhật Bản 0-1 U17 Pháp
TN_U17_JPN_FRA = "https://images2.thanhnien.vn/528068263637045248/2026/12/7/93970563910605559670691619146405746724707644n-1796655458297899050763.jpeg"
TT_U17_JPN = "https://cdn2.tuoitre.vn/471584752817336320/2026/11/20/u17-nhat-ban-de-bep-uae-truoc-tran-gap-u17-viet-nam-23918-edited-1743816948590-179517922569077906736.jpg"
DT_U17_JPN = "https://cdnphoto.dantri.com.vn/WMlFBUybwosMgcD_e8vdp-5JD_w=/thumb_w/980/2026/12/06/u17nhat1fifa6-12-26-1796575625107.jpeg"

# Tin 08: U17 World Cup luân lưu: Tây Ban Nha, Ý, Senegal
TN_U17_ESP_1 = "https://images2.thanhnien.vn/528068263637045248/2026/12/7/9396499411873738753649543869845903187810361n-1796667888919705174791.jpeg"
TN_U17_SEN = "https://images2.thanhnien.vn/528068263637045248/2026/12/7/93316447616046116947635853634911452164318175n-17966678888672016567049.jpeg"
DT_U17_ITA = "https://cdnphoto.dantri.com.vn/UvNjDBdn9aWAeda8UTWWTD1zVGY=/zoom/1200_630/2026/12/08/u17y1fifa7-12-26-cropped-cropped-1796670299982.jpg"
DT_U17_ESP = "https://cdnphoto.dantri.com.vn/8zNLcRNRL9Tq-q_VYFDMoWgXhc8=/thumb_w/1020/2026/12/08/u17tbn1fifa7-12-26-cropped-1796670276874.jpg"

# Tin 09: Trước thềm lượt 6 Champions League
VNE_UCL_RODRI = "https://i1-thethao.vnecdn.net/2026/12/07/rodri-1796655666.jpg?w=1200&h=0&q=100&dpr=1&fit=crop&s=pagfgGGQ46rVD8-auBULTw"
VNE_UCL_VILLA_PSG = "https://i1-thethao.vnecdn.net/2026/12/07/A-nh-ma-n-hi-nh-2026-12-07-lu-c-21-1796655379.png?w=1200&h=0&q=100&dpr=1&fit=crop&s=CqbP33K7zY8Xej3sQydGYA"
VNE_UCL_ARS_RM = "https://i1-thethao.vnecdn.net/2026/12/07/A-nh-ma-n-hi-nh-2026-12-07-lu-c-22-1796656019.png?w=1200&h=0&q=100&dpr=1&fit=crop&s=YN49QJz5z3p-T5SNF4fSqQ"
GUA_PSG_VITINHA = "https://i.guim.co.uk/img/media/980effb85e5870718ffe98080ed519f4585d91d6/425_0_2354_1883/master/2354.jpg?width=1200&dpr=1&s=none&crop=none"

# Tin 10: Ván 11 Vua cờ Thế giới 2026
GUA_CHESS_1 = "https://i.guim.co.uk/img/media/5a5ee6078899ce02f417d6c12113c1533ec7d616/0_0_8256_5504/master/8256.jpg?width=1200&dpr=1&s=none&crop=none"
GUA_CHESS_2 = "https://i.guim.co.uk/img/media/b096138852d451a7a23e846bd8eddb91f34935f2/0_0_7898_5265/master/7898.jpg?width=1200&dpr=1&s=none&crop=none"
GUA_CHESS_3 = "https://i.guim.co.uk/img/media/634e7f953caf353caca71d8cac94a946e84c4fc1/0_0_7670_5113/master/7670.jpg?width=1200&dpr=1&s=none&crop=none"

# Tin 11: Bê bối MLB Emmanuel Clase & Luis Ortiz
BBC_MLB_CLASE = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/23f3/live/19e22920-f27a-11f1-afc8-1fa1277e7603.jpg"
GUA_MLB_CLASE = "https://i.guim.co.uk/img/media/c762fb0f7eaf7696370f301a85555a307161fa2e/461_0_4612_3689/master/4612.jpg?width=1200&dpr=1&s=none&crop=none"

# Tin 12: F1 hậu Abu Dhabi GP
SKY_F1_MAX = "https://e0.365dm.com/26/12/1600x900/skysports-max-verstappen-red-bull_7427102.jpg?20261207135605&outputformat=webp"
SKY_F1_NORRIS = "https://e0.365dm.com/26/12/1600x900/skysports-mclaren-lando-norris_7427005.jpg?20261207120458&outputformat=webp"
SKY_F1_RBR_MCL = "https://e0.365dm.com/26/12/1600x900/skysports-red-bull-mclaren_7427166.jpg?20261207150507&outputformat=webp"
GUA_F1_MAX = "https://i.guim.co.uk/img/media/445efbc43b783f4c9426d50d5a831676cbbace2b/265_0_3824_3060/master/3824.jpg?width=1200&dpr=1&s=none&crop=none"

# Tin 13: Thando Mngomeni qua đời (Grayscale)
BBC_THANDO_1 = "https://ichef.bbci.co.uk/ace/standard/928/cpsprodpb/5d63/live/99961960-f25c-11f1-96a0-edd3735fea89.jpg"
BBC_THANDO_2 = "https://ichef.bbci.co.uk/ace/standard/976/cpsprodpb/a743/live/681bd460-6ee0-11f1-8e1d-bbbb1017d210.png"

# Tin 14: Rangers 2-1 Hibernian VAR hỗn loạn
SKY_RAN_NADERI = "https://e0.365dm.com/26/12/1600x900/skysports-rangers-gers-ryan-naderi_7427374.jpg?20261207204129&outputformat=webp"
BBC_RAN_VAR = "https://ichef.bbci.co.uk/ace/standard/2048/cpsprodpb/3356/live/fb239da0-f28a-11f1-8165-b54a730d8d42.jpg"
BBC_RAN_CELT = "https://ichef.bbci.co.uk/ace/standard/3840/cpsprodpb/48e4/live/f52dca30-f26a-11f1-a094-5fdc692f3e33.jpg"

# Tin 15: Fury vs Joshua & Jake Paul
SKY_PAUL_AJ = "https://e0.365dm.com/25/12/1600x900/skysports-jake-paul-anthony-joshua_7117570.jpg?20251222141217&outputformat=webp"
VNE_JOSHUA = "https://i1-thethao.vnecdn.net/2026/12/03/Joshua1-1796047636-4543-1796305328.webp?w=1020&h=0&q=100&dpr=1&fit=crop&s=u9Is-e3ASh_ycyP3HR6F3Q"
VNE_FURY_CLEAN = "https://i1-thethao.vnecdn.net/2026/12/03/A-nh-ma-n-hi-nh-2026-11-30-lu-8927-4984-1796305328.png?w=1020&h=0&q=100&dpr=1&fit=crop&s=A3RQTLVARiSCMR6lHv1-9Q"

# Tin 16: V-League Thể Công Viettel 1-1 SHB Đà Nẵng
TN_TCV_DN_1 = "https://images2.thanhnien.vn/528068263637045248/2026/12/7/da-nang-the-cong-1796646069120135097967.jpg"
TN_TCV_DN_2 = "https://images2.thanhnien.vn/528068263637045248/2026/12/7/da-nang-the-cong-1-17966472184351124610730.jpg"
TT_TCV_HLV = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/7/hlv-the-cong-viettel-1796655267503304713557.jpeg"
TT_TCV_MATCH = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/7/250a8954-17966519416021730412730.jpg"
VNE_TCV_DN = "https://i1-thethao.vnecdn.net/2026/12/07/933270428-1630761562426689-594-4827-1138-1796650198.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=4Rhn2wvPZKr_ot9aZJdylg"

# Tin 17: Quang Hải & BXH AFC
TT_QUANG_HAI = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/7/quang-hai-175777217001555270986-82-0-1023-1798-crop-1796628013320487878617.jpeg"
TN_CAHN_AFC = "https://images2.thanhnien.vn/528068263637045248/2026/11/24/cahn-vissel-kobe-3-17955278454542070901397.jpg"
TN_TCV_AFC = "https://images2.thanhnien.vn/528068263637045248/2026/10/28/the-cong-viettel-seoul-1-17931956651181807231690.jpg"
TN_CAHN_NB = "https://images2.thanhnien.vn/528068263637045248/2026/12/7/17965604422846064834878214080769g43893191277290216347ca28ec3d91d92ffacb0829680b14951-17966384967601268651012.jpg"

# Tin 18: CLB Công an TP.HCM sang Singapore dự Shopee Cup
TN_CATPHCM_1 = "https://images2.thanhnien.vn/528068263637045248/2026/12/7/leo-and-olaha-clb-17966594799472121331909.jpg"
TN_CATPHCM_2 = "https://images2.thanhnien.vn/528068263637045248/2026/12/7/ngo-dang-khoa-narvaez-clb-17966594797411384276063.jpg"
TN_CATPHCM_3 = "https://images2.thanhnien.vn/528068263637045248/2026/12/7/phung-thanh-phuong-leo-clb-17966594798741914550424.jpg"

# Tin 19: Đại hội Thể thao toàn quốc 2026 & Cử tạ Trần Minh Trí
TN_WEIGHT_1 = "https://images2.thanhnien.vn/528068263637045248/2026/12/7/2-1796651959183591399264.jpg"
TN_WEIGHT_2 = "https://images2.thanhnien.vn/528068263637045248/2026/12/7/tnw-3-17966525784242086324742.jpg"

# Tin 20: Bóng chuyền nữ Đại hội: Thanh Thúy đưa Tây Ninh vào bán kết
TN_VB_TT_1 = "https://images2.thanhnien.vn/528068263637045248/2026/12/7/tnw-179664320493749514889221558536664951488922155853666ef3b7d9173a36453bdd82c48bfaff45a-1796644313725330602569.jpg"
TN_VB_TT_2 = "https://images2.thanhnien.vn/528068263637045248/2026/12/7/tnw-179664320505449514889221558536664951488922155853666d517e49a8188b445095e8b6dd8113071-17966443142771582953549.jpg"
TT_VB_TN_1 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/7/bong-chuyen-nu-tay-ninh-dai-hoi-the-thao-toan-quoc-1-17966496085791721366646.jpeg"
TT_VB_TN_2 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/7/bong-chuyen-nu-tay-ninh-dai-hoi-the-thao-toan-quoc-3-17966496085881142362442.jpeg"

# Tin 21: Pickleball Đại hội: Trương Vinh Hiển / Ngọc Nhi
TN_PICK_1 = "https://images2.thanhnien.vn/528068263637045248/2026/12/7/1796645060811700887423127361576170088742312736157616e2fb77ba1b65948a287c9468c48f92c-17966471232361378540469.jpg"
TN_PICK_2 = "https://images2.thanhnien.vn/528068263637045248/2026/12/7/17966450610357008874231273615761700887423127361576102f030051d880c803e766bfa87a7c583-17966471233151337143256.jpg"
TN_PICK_3 = "https://images2.thanhnien.vn/528068263637045248/2026/12/7/1796645096052700887423127361576170088742312736157619e0f3dee129aaa224e509b3d08c0e2c9-17966471233921312019082.jpg"

# Tin 22: Billiards World Cup Ai Cập
TN_BIL_NDQ = "https://images2.thanhnien.vn/528068263637045248/2026/12/7/ndq-1-1796672866287286235204.jpeg"
TN_BIL_NCL = "https://images2.thanhnien.vn/528068263637045248/2026/12/7/ncl-1-1796672866255964406942.jpeg"
TN_BIL_TQC = "https://images2.thanhnien.vn/528068263637045248/2026/12/7/1-17966517966481692411379.jpg"

# Tin 23: Xạ thủ Trịnh Thu Vinh World Cup Final
VNE_TTV_1 = "https://i1-thethao.vnecdn.net/2026/12/07/09-1796623433-3179-1796623560.png?w=1200&h=675&q=100&dpr=1&fit=crop&s=A6ZyfEW4EpC3pEOpXaWmsQ"
VNE_TTV_2 = "https://i1-thethao.vnecdn.net/2026/12/07/09-6520-1796623559.png?w=1020&h=0&q=100&dpr=1&fit=crop&s=VUHRHao2TcGOb2HIp36wyw"

# Tin 24: Các tin thể thao khác
TT_ROWING = "https://cdn2.tuoitre.vn/471584752817336320/2026/9/24/rowing-asiad-20-1790236199111764170380.jpg"
TT_WC_ALLIANCE = "https://cdn2.tuoitre.vn/471584752817336320/2026/8/25/infantino-thai-lan-2-17876580830771226015291.jpg"
TT_THOM_HAYE = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/7/thom-haye-1789912507012169-17966829287451713402116.jpeg"
TN_VIETKIEU = "https://images2.thanhnien.vn/528068263637045248/2026/12/7/17965662269636104418889209612752g43561440497664087235a7e1e38df2d0a5370f879c2acfc40d9-17966120810041813947251.jpg"
TN_BETTING = "https://images2.thanhnien.vn/528068263637045248/2026/12/7/1-17966515614171193659544.jpg"
TT_XIANGQI = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/8/hoc-tro-edit-1796691218058699527471.jpeg"
VNE_CARLSEN = "https://i1-thethao.vnecdn.net/2026/12/07/carlsen-1796620111-7853-1796621928.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=lq6JcIwrZoWzoXqBauBvRA"
BBC_SPOTY_KANE = "https://ichef.bbci.co.uk/ace/standard/1920/cpsprodpb/4644/live/4b4f7a30-efcd-11f1-99b6-a35a62fa4264.jpg"
SKY_KNIGHT = "https://e0.365dm.com/26/07/1600x900/skysports-heather-knight-england_7296052.jpg?20260712165657&outputformat=webp"
GUA_KNICKS_TRUMP = "https://i.guim.co.uk/img/media/260ab873e5e2c8d2ccafcb05642df43d9c3955cb/0_0_4952_3303/master/4952.jpg?width=1200&dpr=1&s=none&crop=none"
SKY_JALEN_HURTS = "https://e0.365dm.com/26/10/1600x900/skysports-jalen-hurts-philadelphia-eagles_7377791.jpg?20261015191840&outputformat=webp"
SKY_MCDANIEL = "https://e0.365dm.com/26/12/1600x900/skysports-mike-mcdaniel-los-angeles-chargers_7427268.jpg?20261207173001&outputformat=webp"
VNE_QUANG_HUY = "https://i1-thethao.vnecdn.net/2026/12/07/489493198408664207160246312790-5250-1973-1796616799.jpg?w=1200&h=675&q=100&dpr=1&fit=crop&s=Of12SO_fj4k0S3sMfz5uHQ"
TN_KEWELL_MOTO = "https://images2.thanhnien.vn/528068263637045248/2026/12/7/img9121-1796638699293632395346.jpeg"


# ── CẢNH MỞ ĐẦU (INTRO ID 00): SHUTTER TRAILER (Ngày chẵn 08) + OPEN-LOOP HOOK ──
INTRO_DATA: Dict[str, Any] = {
    "id": 0,
    "group": "MỞ ĐẦU BẢN TIN • 08.12",
    "title": "Toàn cảnh thể thao 08/12",
    "intro_mode": "shutter_trailer",
    "open_loop": True,
    "hide_title": True,
    "post_pause_sec": 0.75,
    "summary": (
        "Bóng đá Anh rung chuyển khi cơ quan quản lý độc lập mở hồ sơ xem xét tư cách dàn lãnh đạo Man City, "
        "còn một tỷ phú công nghệ vừa được duyệt mua cổ phần Liverpool. "
        "Cùng lúc tại Manchester, làn sóng phản đối của cổ động viên Man Utd đã tìm tới tận nhà riêng giám đốc điều hành, "
        "trong khi cảnh sát Pháp vừa phá một âm mưu nhắm vào Kylian Mbappé. "
        "Trên sân cỏ, vòng tứ kết U17 World Cup 2026 và vòng 10 V-League đều chứng kiến những kịch bản nghẹt thở đến phút cuối. "
        "Hãy cùng Điểm Đọc theo dõi chi tiết ngay sau đây."
    ),
    "voice_segments": [
        {
            "voice_preset": "primary",
            "text": (
                "Bóng đá Anh rung chuyển khi cơ quan quản lý độc lập mở hồ sơ xem xét tư cách dàn lãnh đạo Man City, "
                "còn một tỷ phú công nghệ vừa được duyệt mua cổ phần Liverpool."
            ),
        },
        {
            "voice_preset": "secondary",
            "text": (
                "Cùng lúc tại Manchester, làn sóng phản đối của cổ động viên Man Utd đã tìm tới tận nhà riêng giám đốc điều hành, "
                "trong khi cảnh sát Pháp vừa phá một âm mưu nhắm vào Kylian Mbappé."
            ),
        },
        {
            "voice_preset": "primary",
            "text": (
                "Trên sân cỏ, vòng tứ kết U17 World Cup 2026 và vòng 10 V-League đều chứng kiến những kịch bản nghẹt thở đến phút cuối."
            ),
        },
        {
            "voice_preset": "secondary",
            "is_bridge": True,
            "text": "Hãy cùng Điểm Đọc theo dõi chi tiết ngay sau đây.",
        },
    ],
    "source": "BBC Sport / The Guardian / Sky Sports / VnExpress / Tuổi Trẻ / Thanh Niên",
    "news_source": "ĐIỂM ĐỌC THỂ THAO",
    "credit": "AP / The Guardian / Tuổi Trẻ / Thanh Niên",
    "voice_preset": "mixed",
    "stat_badges": {
        "1": {"label": "NGOẠI HẠNG ANH", "value": "SÓNG GIÓ THƯỢNG TẦNG"},
        "2": {"label": "TÂM ĐIỂM CHÂU ÂU", "value": "BIẾN ĐỘNG BẤT NGỜ"},
        "3": {"label": "U17 & V-LEAGUE", "value": "KỊCH BẢN PHÚT CUỐI"},
        "4": {"label": "BẢN TIN 08.12", "value": "ĐIỂM ĐỌC THỂ THAO"},
    },
    "slots": [
        _slot("sentence", 1, [_url(VNE_MC_IFR), _url(GUA_LIV_BEZOS)], "AP / The Guardian", "Sóng gió lãnh đạo Man City và thương vụ Liverpool"),
        _slot("sentence", 2, [_url(VNE_MU_BERRADA), _url(VNE_MBAPPE_1)], "AP / Le Parisien", "Sóng gió tại Man Utd và vụ bắt giữ ở Pháp"),
        _slot("sentence", 3, [_url(TN_U17_JPN_FRA), _url(TN_TCV_DN_1)], "Thanh Niên / FIFA", "Tứ kết U17 World Cup và vòng 10 V-League"),
        _slot("sentence", 4, [_url(GUA_CHESS_1), _url(TN_WEIGHT_1)], "The Guardian / Thanh Niên", "Chuyển tiếp vào toàn cảnh bản tin thể thao 08/12"),
    ],
}


# ── 23 BẢN TIN CHÍNH ĐỘC LẬP + MỤC 24 CÁC TIN THỂ THAO KHÁC ──
NEWS_SPECS: List[Dict[str, Any]] = [
    # ═══════════════ CỤM 1: BÓNG ĐÁ & THỂ THAO THẾ GIỚI (01–15) ═══════════════
    {
        "id": 1,
        "group": "NGOẠI HẠNG ANH",
        "title": "Lãnh đạo Man City nguy cơ bị cấm điều hành bóng đá Anh",
        "summary": (
            "Ngày 7 tháng 12, Cơ quan Quản lý Bóng đá Độc lập Anh chính thức mở cuộc đánh giá tư cách đối với các lãnh đạo cấp cao của Man City. "
            "Động thái này diễn ra ngay sau khi cơ quan quản lý, tiếp cận toàn văn phán quyết dài 958 trang từ ủy ban độc lập Ngoại hạng Anh. "
            "Ba nhân vật chịu chỉ trích nặng nhất là Chủ tịch Khaldoon Al Mubarak, Giám đốc điều hành Ferran Soriano và thành viên hội đồng quản trị Simon Pearce. "
            "Nếu bị kết luận không đáp ứng tiêu chuẩn đạo đức, nhóm quan chức này có thể bị cấm tham gia điều hành bóng đá tại Anh. "
            "Trong khi đó, huấn luyện viên Enzo Maresca khẳng định ông hoàn toàn tin tưởng ban lãnh đạo, và chưa từng biết về dự thảo phán quyết hồi tháng 7."
        ),
        "source": "BBC Sport / The Guardian / VnExpress",
        "news_source": "BBC SPORT / THE GUARDIAN",
        "credit": "AP / The Guardian / Dân Trí",
        "voice_preset": "primary",
        "sentence_charts": {
            "3": {
                "kind": "split_contrast",
                "kicker": "CUỘC ĐIỀU TRA CỦA CƠ QUAN QUẢN LÝ BÓNG ĐÁ ANH",
                "title": "Ba lãnh đạo Man City bị nêu tên trong hồ sơ 958 trang",
                "subtitle": "Cơ quan Quản lý Bóng đá Độc lập Anh xem xét tư cách điều hành",
                "center_tag": "958 TRANG",
                "left": {
                    "badge": "HỘI ĐỒNG QUẢN TRỊ",
                    "title": "Khaldoon Al Mubarak & Simon Pearce",
                    "value": "Đánh giá tư cách",
                    "note": "Báo cáo cáo buộc phê duyệt và trực tiếp vận hành kế hoạch tài trợ ngụy trang.",
                },
                "right": {
                    "badge": "ĐIỀU HÀNH & SÂN CỎ",
                    "title": "Ferran Soriano & Enzo Maresca",
                    "value": "Tín nhiệm tuyệt đối",
                    "note": "CEO đối mặt đánh giá của cơ quan quản lý; HLV Maresca khẳng định tin tưởng CLB.",
                },
                "exit_fx": "slide_left_blur",
            },
        },
        "slots": [
            _slot("title", 0, [_url(VNE_MC_IFR), _url(DT_MC_1)], "AP / Dân Trí", "Cơ quan Quản lý Bóng đá Độc lập Anh điều tra lãnh đạo Man City"),
            _slot("sentence", 1, [_url(BBC_MC_EXEC), _url(DT_MC_2)], "BBC Sport / Dân Trí", "Chủ tịch Khaldoon Al Mubarak và ban lãnh đạo Man City"),
            _slot("sentence", 2, [_url(GUA_MC_IFR), _url(DT_MC_3)], "The Guardian / Dân Trí", "Toàn văn phán quyết 958 trang từ ủy ban độc lập"),
            _slot("sentence", 3, [_url(DT_MC_4), _url(VNE_MC_IFR)], "Dân Trí / AP", "Ba nhân vật chịu chỉ trích nặng nhất trong báo cáo"),
            _slot("sentence", 4, [_url(DT_MC_1), _url(BBC_MC_EXEC)], "Dân Trí / BBC Sport", "Nguy cơ bị cấm tham gia điều hành bóng đá tại Anh"),
            _slot("sentence", 5, [_url(SKY_MC_MARESCA), _ddgs("Enzo Maresca Manchester City press conference")], "Sky Sports", "HLV Enzo Maresca lên tiếng bảo vệ ban lãnh đạo Man City"),
        ],
    },
    {
        "id": 2,
        "group": "NGOẠI HẠNG ANH",
        "title": "Tỷ phú Jeff Bezos được phê duyệt mua 38 phần trăm cổ phần Liverpool",
        "summary": (
            "Liên minh đầu tư mang tên 1892 Holdings vừa chính thức được Ngoại hạng Anh phê duyệt, để mua 38 phần trăm cổ phần câu lạc bộ Liverpool. "
            "Nhóm này quy tụ nhà sáng lập Amazon Jeff Bezos cùng đồng sáng lập mạng xã hội Facebook Eduardo Saverin, do doanh nhân Amit Bhatia đứng đầu. "
            "Thương vụ trị giá khoảng 2 tỷ bảng Anh cho phần cổ phần thiểu số này, kèm điều khoản cho phép họ mua lại toàn bộ đội bóng sau 12 tháng. "
            "Nếu thương vụ thâu tóm hoàn tất vào năm tới, giá trị của đội chủ sân Anfield sẽ chạm ngưỡng từ 5,3 đến 6 tỷ bảng Anh."
        ),
        "source": "The Guardian / BBC Sport / Forbes",
        "news_source": "THE GUARDIAN / BBC SPORT",
        "credit": "The Guardian / PA / Getty Images",
        "voice_preset": "secondary",
        "sentence_charts": {
            "3": {
                "kind": "hud_kpi_card",
                "badge": "THƯƠNG VỤ CHẤN ĐỘNG ANFIELD",
                "big_value": "38% • 2 TỶ BẢNG",
                "label": "Liên minh 1892 Holdings của Jeff Bezos và Eduardo Saverin mua cổ phần Liverpool",
                "sub": "Kèm quyền chọn mua đứt toàn bộ CLB sau 12 tháng, định giá lên tới 6 tỷ bảng",
                "exit_fx": "zoom_dissolve",
            },
        },
        "slots": [
            _slot("title", 0, [_url(GUA_LIV_BEZOS), _url(GUA_LIV_ANFIELD)], "The Guardian / PA", "Jeff Bezos và liên minh 1892 Holdings mua cổ phần Liverpool"),
            _slot("sentence", 1, [_url(GUA_LIV_ANFIELD), _ddgs("Liverpool Anfield stadium Premier League")], "The Guardian", "Ngoại hạng Anh phê duyệt thương vụ 38 phần trăm cổ phần tại Anfield"),
            _slot("sentence", 2, [_url(GUA_LIV_BEZOS), _ddgs("Jeff Bezos businessman portrait")], "The Guardian / PA", "Liên minh có tỷ phú Jeff Bezos và đồng sáng lập Facebook"),
            _slot("sentence", 3, [_ddgs("Fenway Sports Group Liverpool Anfield ownership"), _url(GUA_LIV_ANFIELD)], "Getty Images / The Guardian", "Quyền chọn mua đứt toàn bộ cổ phần từ FSG sau 12 tháng"),
            _slot("sentence", 4, [_ddgs("Anfield Liverpool stadium aerial view"), _url(GUA_LIV_BEZOS)], "PA / The Guardian", "Định giá Liverpool chạm mốc kỷ lục từ 5,3 đến 6 tỷ bảng"),
        ],
    },
    {
        "id": 3,
        "group": "NGOẠI HẠNG ANH",
        "title": "Cổ động viên tìm tới tận nhà CEO Man Utd giữa tin đồn thâu tóm 10 tỷ USD",
        "summary": (
            "Làn sóng phẫn nộ tại Manchester United leo thang nghiêm trọng, khi một cổ động viên tìm đến tận nhà riêng Giám đốc điều hành Omar Berrada để chất vấn. "
            "Lực lượng an ninh đã kịp thời ngăn chặn người này bên ngoài cổng, trong lúc nhóm cổ động viên quá khích dọa tiếp tục ngăn cản các trận đấu tại Old Trafford. "
            "Giữa bầu không khí căng thẳng, truyền thông Anh tiết lộ một liên minh các nhà đầu tư tư nhân từ Saudi Arabia đang xem xét mua lại đội bóng. "
            "Nhóm tỷ phú Qatar từng thất bại cách đây 3 năm cũng theo dõi sát diễn biến, trong bối cảnh gia đình Glazer định giá câu lạc bộ lên tới 10 tỷ USD."
        ),
        "source": "VnExpress / Tuổi Trẻ / Dân Trí",
        "news_source": "VNEXPRESS / TUỔI TRẺ",
        "credit": "AP / Tuổi Trẻ / Dân Trí",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(VNE_MU_BERRADA), _url(TT_MU_SAUDI)], "AP / Tuổi Trẻ", "Cổ động viên tới tận nhà CEO Man Utd giữa tin đồn đổi chủ"),
            _slot("sentence", 1, [_url(DT_MU_FAN), _url(VNE_MU_BERRADA)], "Dân Trí / AP", "Cổ động viên tìm đến nhà riêng CEO Omar Berrada chất vấn"),
            _slot("sentence", 2, [_url(VNE_MU_PROTEST), _url(DT_MU_FAN)], "AP / Dân Trí", "Lực lượng an ninh chặn đứng và nhóm biểu tình dọa tiếp tục hành động"),
            _slot("sentence", 3, [_url(TT_MU_SAUDI), _ddgs("Old Trafford stadium Manchester United sunset")], "Tuổi Trẻ", "Liên minh tư nhân Saudi Arabia cân nhắc hỏi mua Man Utd"),
            _slot("sentence", 4, [_url(TT_MU_RATCLIFFE), _ddgs("Glazer family Jim Ratcliffe Manchester United")], "Tuổi Trẻ", "Gia đình Glazer định giá CLB lên tới 10 tỷ USD"),
        ],
    },
    {
        "id": 4,
        "group": "NGOẠI HẠNG ANH",
        "title": "Pochettino chỉ trích Ngoại hạng Anh vì chấn thương của trung vệ Leny Yoro",
        "summary": (
            "Huấn luyện viên Mauricio Pochettino bày tỏ sự thất vọng sâu sắc với ban tổ chức Ngoại hạng Anh, sau khi trung vệ trẻ Leny Yoro dính chấn thương gân kheo. "
            "Hậu vệ người Pháp phải rời sân sớm ngay đầu trận thắng Coventry City 3-1 và dự kiến sẽ vắng mặt trong nhiều tuần tới. "
            "Trước giờ bóng lăn, toàn đội Manchester United bị mắc kẹt trên xe buýt suốt 3 tiếng vì làn sóng biểu tình bên ngoài đại bản doanh Carrington. "
            "Do trận đấu đã lùi 95 phút, ban tổ chức chỉ cho cầu thủ vỏn vẹn 21 phút khởi động trước khi khai cuộc, khiến Pochettino cho rằng đó là nguyên nhân trực tiếp."
        ),
        "source": "BBC Sport / The Guardian",
        "news_source": "BBC SPORT / THE GUARDIAN",
        "credit": "Getty Images / PA / BBC Sport",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(BBC_YORO_1), _url(BBC_POCH)], "BBC Sport / Getty Images", "Pochettino chỉ trích Ngoại hạng Anh vụ chấn thương của Leny Yoro"),
            _slot("sentence", 1, [_url(BBC_POCH), _ddgs("Mauricio Pochettino Manchester United touchline")], "BBC Sport", "HLV Mauricio Pochettino thất vọng với ban tổ chức giải đấu"),
            _slot("sentence", 2, [_url(BBC_YORO_1), _url(BBC_YORO_2)], "BBC Sport", "Trung vệ Leny Yoro ôm đùi rời sân sớm vì chấn thương gân kheo"),
            _slot("sentence", 3, [_url(VNE_MU_PROTEST), _ddgs("Manchester United team bus Carrington")], "AP", "Cầu thủ phải ngồi trên xe buýt 3 tiếng vì bị chặn lối ra"),
            _slot("sentence", 4, [_url(BBC_YORO_2), _url(BBC_POCH)], "BBC Sport", "Thời gian khởi động chỉ vỏn vẹn 21 phút trước trận gặp Coventry"),
        ],
    },
    {
        "id": 5,
        "group": "CÚP FA ANH",
        "title": "Bốc thăm vòng 3 Cúp FA: Man Utd làm khách trên sân của Chelsea",
        "summary": (
            "Lễ bốc thăm vòng 3 Cúp FA mùa giải 2026-2027 rạng sáng 8 tháng 12 đã tạo ra tâm điểm, khi Chelsea chạm trán Manchester United tại Stamford Bridge. "
            "Cuộc đối đầu này đánh dấu lần đầu tiên huấn luyện viên Mauricio Pochettino trở lại sân cũ, kể từ khi chia tay đội bóng thành London vào tháng 5 năm 2024. "
            "Trong số 6 cặp đấu toàn Ngoại hạng Anh, Liverpool cũng gặp thử thách khó khăn khi hành quân đến sân của Nottingham Forest. "
            "Ở nhánh đấu nhẹ nhàng hơn, đương kim vô địch Man City làm khách trước Exeter City, còn Arsenal đối đầu Bradford City; "
            "trong khi ở trận đá muộn vòng 2, Notts County vượt qua Guiseley với tỷ số 4-2."
        ),
        "source": "BBC Sport / Sky Sports / The Guardian",
        "news_source": "BBC SPORT / SKY SPORTS",
        "credit": "Sky Sports / BBC Sport / The Guardian",
        "voice_preset": "primary",
        "sentence_charts": {
            "1": {
                "kind": "stat_bars",
                "kicker": "BỐC THĂM VÒNG 3 CÚP FA 2026–2027",
                "title": "Những cặp đấu tâm điểm dự kiến diễn ra ngày 9 và 10 tháng 1",
                "unit": "Các đại diện Ngoại hạng Anh",
                "items": [
                    {"label": "Chelsea vs Man Utd", "value": 100, "display": "Đại chiến tâm điểm", "highlight": True},
                    {"label": "Nottingham Forest vs Liverpool", "value": 88, "display": "Toàn Ngoại hạng Anh", "color": "linear-gradient(90deg, #38BDF8, #06B6D4)"},
                    {"label": "Exeter City vs Man City", "value": 74, "display": "Nhà ĐKVĐ làm khách", "color": "linear-gradient(90deg, #38BDF8, #06B6D4)"},
                    {"label": "Bradford City vs Arsenal", "value": 70, "display": "Đội giữ kỷ lục 14 cúp", "color": "linear-gradient(90deg, #F59E0B, #FBBF24)"},
                ],
                "exit_fx": "collapse_down",
            },
        },
        "slots": [
            _slot("title", 0, [_url(SKY_FACUP_CHELSEA_MU), _url(BBC_FACUP_TROPHY)], "Sky Sports / BBC Sport", "Chelsea đối đầu Man Utd ở vòng 3 Cúp FA 2026-2027"),
            _slot("sentence", 1, [_url(BBC_FACUP_TROPHY), _url(SKY_FACUP_CHELSEA_MU)], "BBC Sport / Sky Sports", "Lá thăm đưa Chelsea chạm trán Manchester United tại Stamford Bridge"),
            _slot("sentence", 2, [_url(BBC_POCH), _ddgs("Mauricio Pochettino Stamford Bridge Chelsea")], "BBC Sport", "Pochettino có lần đầu trở lại Stamford Bridge đối đầu đội cũ"),
            _slot("sentence", 3, [_url(BBC_FACUP_STADIUM), _ddgs("Nottingham Forest Liverpool City Ground")], "BBC Sport", "Liverpool gặp Nottingham Forest trong 6 cặp toàn Ngoại hạng Anh"),
            _slot("sentence", 4, [_url(GUA_FACUP_DRAW), _url(BBC_FACUP_TROPHY)], "The Guardian / BBC Sport", "Man City gặp Exeter City còn Arsenal hành quân tới Bradford City"),
            _slot("sentence", 5, [_ddgs("Notts County FA Cup football celebration"), _url(BBC_FACUP_TROPHY)], "PA / BBC Sport", "Notts County đánh bại Guiseley 4-2 ở trận muộn vòng 2"),
        ],
    },
    {
        "id": 6,
        "group": "AN NINH THỂ THAO",
        "title": "Cảnh sát Pháp phá âm mưu bắt cóc Kylian Mbappé chỉ đạo từ trong nhà tù",
        "summary": (
            "Nhật báo Le Parisien ngày 7 tháng 12 tiết lộ, cảnh sát Pháp vừa triệt phá một nhóm thanh thiếu niên âm mưu bắt cóc ngôi sao Kylian Mbappé. "
            "Sáu nghi phạm trong độ tuổi từ 15 đến 18 đã bị bắt giữ đồng loạt, tại nhiều địa phương gần thủ đô Paris để phục vụ điều tra. "
            "Kẻ cầm đầu được xác định là phạm nhân 18 tuổi Clément L, kẻ sử dụng 2 chiếc điện thoại lén tuồn vào nhà tù Villepinte để chỉ đạo qua Snapchat. "
            "Khi khám xét thiết bị, nhà chức trách thu giữ danh sách 26 địa chỉ của các ngôi sao bóng đá, ca sĩ và doanh nhân, với khoảng 50 lần trinh sát hiện trường."
        ),
        "source": "VnExpress / Tuổi Trẻ / Le Parisien",
        "news_source": "VNEXPRESS / TUỔI TRẺ",
        "credit": "AP / Tuổi Trẻ / Le Parisien",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(VNE_MBAPPE_1), _url(TT_MBAPPE_1)], "AP / Tuổi Trẻ", "Phá âm mưu bắt cóc tiền đạo Kylian Mbappé từ trong nhà tù"),
            _slot("sentence", 1, [_url(TT_MBAPPE_1), _url(VNE_MBAPPE_1)], "Tuổi Trẻ / AP", "Cảnh sát Pháp triệt phá đường dây nhắm vào Kylian Mbappé"),
            _slot("sentence", 2, [_ddgs("Kylian Mbappe Real Madrid France stadium"), _url(VNE_MBAPPE_1)], "AP / Tuổi Trẻ", "Sáu nghi phạm từ 15 đến 18 tuổi bị bắt gần thủ đô Paris"),
            _slot("sentence", 3, [_url(TT_MBAPPE_2), _ddgs("Villepinte prison France security")], "Le Parisien / Tuổi Trẻ", "Phạm nhân Clément L điều hành qua Snapchat từ trong nhà tù Villepinte"),
            _slot("sentence", 4, [_url(VNE_MBAPPE_1), _url(TT_MBAPPE_1)], "AP", "Thu giữ danh sách 26 địa chỉ người nổi tiếng và 50 lần trinh sát"),
        ],
    },
    {
        "id": 7,
        "group": "U17 WORLD CUP 2026",
        "title": "U17 Nhật Bản áp đảo hiệp một nhưng vẫn thua nghiệt ngã U17 Pháp",
        "summary": (
            "Ở trận tứ kết mở màn U17 World Cup 2026 tối 7 tháng 12 tại Qatar, U17 Nhật Bản nhận thất bại cay đắng 0-1 trước U17 Pháp. "
            "Đại diện châu Á chơi lấn lướt hoàn toàn trong hiệp một với 54 phần trăm thời lượng kiểm soát bóng, còn U17 Pháp không tung nổi cú sút nào. "
            "Tính cả trận, đội bóng xứ mặt trời mọc dứt điểm tới 15 lần, nhiều gấp 3 đối thủ, nhưng lại gục ngã bởi pha lập công của Noah Loufoundou ở phút 85. "
            "Phút 89, U17 Nhật Bản đưa được bóng vào lưới nhưng bị từ chối vì lỗi việt vị, khiến bóng đá châu Á kéo dài chuỗi hơn 30 năm vắng bóng ở bán kết."
        ),
        "source": "Thanh Niên / Tuổi Trẻ / Dân Trí",
        "news_source": "THANH NIÊN / TUỔI TRẺ",
        "credit": "FIFA / Thanh Niên / Tuổi Trẻ",
        "voice_preset": "primary",
        "sentence_charts": {
            "3": {
                "kind": "match_scoreboard",
                "league": "TỨ KẾT U17 WORLD CUP 2026 • QATAR",
                "title": "U17 Pháp thắng nhọc U17 Nhật Bản ở phút 85",
                "venue": "DOHA, QATAR",
                "status": "KẾT THÚC",
                "home": {"name": "U17 Nhật Bản", "score": 0, "color": "#38BDF8", "note": "15 cú sút • Bị từ chối bàn phút 89"},
                "away": {"name": "U17 Pháp", "score": 1, "color": "#3B82F6", "note": "0 cú sút hiệp 1 • Vào bán kết gặp Ý"},
                "events": [
                    {"minute": "H1", "player": "Nhật Bản kiểm soát bóng 54%", "team": "U17 Nhật Bản"},
                    {"minute": "85'", "player": "Noah Loufoundou ghi bàn", "team": "U17 Pháp"},
                    {"minute": "89'", "player": "Bàn thắng bị từ chối (Việt vị)", "team": "U17 Nhật Bản"},
                ],
                "exit_fx": "clip_wipe_left",
            },
        },
        "slots": [
            _slot("title", 0, [_url(TN_U17_JPN_FRA), _url(TT_U17_JPN)], "FIFA / Tuổi Trẻ", "U17 Nhật Bản dừng bước ở tứ kết trước U17 Pháp"),
            _slot("sentence", 1, [_url(DT_U17_JPN), _url(TN_U17_JPN_FRA)], "FIFA / Dân Trí", "U17 Nhật Bản thua 0-1 trước U17 Pháp tối 7 tháng 12"),
            _slot("sentence", 2, [_url(TT_U17_JPN), _ddgs("Japan U17 football team Qatar World Cup")], "Tuổi Trẻ / FIFA", "Đại diện châu Á áp đảo hiệp một khiến Pháp không có cú sút nào"),
            _slot("sentence", 3, [_url(TN_U17_JPN_FRA), _ddgs("France U17 football celebration World Cup")], "FIFA / Thanh Niên", "Noah Loufoundou ghi bàn quyết định cho Pháp ở phút 85"),
            _slot("sentence", 4, [_url(DT_U17_JPN), _url(TT_U17_JPN)], "FIFA / Tuổi Trẻ", "Châu Á nối dài chuỗi hơn 30 năm chưa vào bán kết U17 World Cup"),
        ],
    },
    {
        "id": 8,
        "group": "U17 WORLD CUP 2026",
        "title": "Tây Ban Nha, Ý và Senegal vào bán kết U17 World Cup sau loạt luân lưu",
        "summary": (
            "Ba cặp tứ kết còn lại của U17 World Cup 2026 kết thúc rạng sáng 8 tháng 12, đều phải phân định thắng thua trên chấm 11 mét kịch tính. "
            "Gây ấn tượng mạnh nhất là U17 Tây Ban Nha khi bị U17 Argentina dẫn trước hai bàn, nhưng vùng lên gỡ hòa 2-2 vào các phút 81 và 88 rồi thắng luân lưu 4-3. "
            "Ở cặp đấu cân tài cân sức khác, U17 Ý hòa U17 Brazil 0-0 sau 90 phút trước khi giành chiến thắng 3-2 trên chấm luân lưu. "
            "Trong trận nội chiến châu Phi, U17 Senegal cũng bị Mali dẫn 0-2 nhưng gỡ hòa 2-2 và thắng luân lưu 6-5 nhờ tài cản phá của thủ môn dự bị Assane Sarr. "
            "Như vậy, hai cặp bán kết ngày 10 tháng 12 là Tây Ban Nha gặp Senegal và Pháp chạm trán Ý."
        ),
        "source": "Thanh Niên / Dân Trí / FIFA",
        "news_source": "THANH NIÊN / DÂN TRÍ / FIFA",
        "credit": "FIFA / Thanh Niên / Dân Trí",
        "voice_preset": "secondary",
        "sentence_charts": {
            "5": {
                "kind": "stat_bars",
                "kicker": "CỤC DIỆN TỨ KẾT U17 WORLD CUP 2026",
                "title": "Bốn đội xuất sắc giành vé vào bán kết ngày 10 tháng 12",
                "unit": "Kết quả vòng tứ kết",
                "items": [
                    {"label": "U17 Tây Ban Nha vs Argentina", "value": 96, "display": "2-2 (4-3 PEN)", "highlight": True},
                    {"label": "U17 Senegal vs Mali", "value": 92, "display": "2-2 (6-5 PEN)", "color": "linear-gradient(90deg, #10B981, #34D399)"},
                    {"label": "U17 Ý vs Brazil", "value": 86, "display": "0-0 (3-2 PEN)", "color": "linear-gradient(90deg, #38BDF8, #06B6D4)"},
                    {"label": "U17 Pháp vs Nhật Bản", "value": 82, "display": "Thắng 1-0 (85')", "color": "linear-gradient(90deg, #3B82F6, #60A5FA)"},
                ],
                "exit_fx": "fold_vertical",
            },
        },
        "slots": [
            _slot("title", 0, [_url(TN_U17_ESP_1), _url(DT_U17_ITA)], "FIFA / Thanh Niên", "Xác định đủ 4 đội vào bán kết U17 World Cup 2026"),
            _slot("sentence", 1, [_url(DT_U17_ESP), _url(TN_U17_ESP_1)], "FIFA / Dân Trí", "Ba trận tứ kết cùng giải quyết thắng thua trên chấm 11m"),
            _slot("sentence", 2, [_url(TN_U17_ESP_1), _ddgs("Spain U17 football celebration World Cup")], "FIFA / Thanh Niên", "U17 Tây Ban Nha ngược dòng gỡ 2-2 và hạ Argentina 4-3"),
            _slot("sentence", 3, [_url(DT_U17_ITA), _ddgs("Italy Brazil U17 World Cup football")], "FIFA / Dân Trí", "U17 Ý đánh bại U17 Brazil 3-2 trên loạt sút luân lưu"),
            _slot("sentence", 4, [_url(TN_U17_SEN), _ddgs("Senegal U17 football celebration")], "FIFA / Thanh Niên", "U17 Senegal vượt qua Mali 6-5 trên chấm luân lưu"),
            _slot("sentence", 5, [_url(DT_U17_ESP), _url(DT_U17_ITA)], "FIFA / Dân Trí", "Châu Âu chiếm 3 trên 4 suất bán kết U17 World Cup"),
        ],
    },
    {
        "id": 9,
        "group": "CHAMPIONS LEAGUE",
        "title": "Lượt 6 Champions League: Barcelona đụng độ Man City tại Camp Nou",
        "summary": (
            "Lượt trận thứ 6 vòng phân hạng Champions League chính thức khởi tranh đêm 8 và rạng sáng 9 tháng 12 với hàng loạt cặp đại chiến. "
            "Tâm điểm lúc 3 giờ sáng 9 tháng 12 là cuộc so tài trên sân Camp Nou, giữa Barcelona đang có chuỗi 8 trận toàn thắng và đội khách Man City. "
            "Trận đấu còn đánh dấu cột mốc lần thứ 50 huấn luyện viên Hansi Flick cầm quân tại Champions League, cùng ngày tiền vệ Rodri tái ngộ đội bóng cũ. "
            "Cùng giờ, Aston Villa sở hữu chuỗi 15 trận bất bại sân nhà ở cúp châu Âu, tiếp đón PSG cũng đang bất bại 15 trận liên tiếp tại giải đấu, "
            "trước khi Arsenal chạm trán Real Madrid vào đêm hôm sau."
        ),
        "source": "VnExpress / Tuổi Trẻ / The Guardian",
        "news_source": "VNEXPRESS / TUỔI TRẺ",
        "credit": "AFP / Reuters / The Guardian",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(VNE_UCL_RODRI), _url(VNE_UCL_ARS_RM)], "AFP / Reuters", "Tâm điểm lượt 6 vòng phân hạng Champions League tuần này"),
            _slot("sentence", 1, [_url(VNE_UCL_ARS_RM), _ddgs("UEFA Champions League stadium night floodlights")], "Reuters / UEFA", "Lượt trận thứ 6 Champions League diễn ra đêm 8 và 9 tháng 12"),
            _slot("sentence", 2, [_ddgs("Camp Nou Barcelona stadium night"), _url(VNE_UCL_RODRI)], "AFP", "Barcelona tiếp đón Man City trên sân Camp Nou lúc 3 giờ sáng 9 tháng 12"),
            _slot("sentence", 3, [_url(VNE_UCL_RODRI), _ddgs("Hansi Flick Barcelona coach Champions League")], "AFP / Getty Images", "Cột mốc 50 trận Champions League của HLV Hansi Flick và ngày tái ngộ của Rodri"),
            _slot("sentence", 4, [_url(VNE_UCL_VILLA_PSG), _url(GUA_PSG_VITINHA)], "Reuters / The Guardian", "Aston Villa chạm trán PSG tại Villa Park ở cặp đấu cân tài"),
            _slot("sentence", 5, [_url(GUA_PSG_VITINHA), _url(VNE_UCL_ARS_RM)], "The Guardian / Reuters", "Arsenal tiếp đón Real Madrid vào rạng sáng 10 tháng 12"),
        ],
    },
    {
        "id": 10,
        "group": "CỜ VUA THẾ GIỚI",
        "title": "Ván 11 Vua cờ Thế giới 2026: Gukesh lần đầu thắng Sindarov để cứu vãn ngôi vương",
        "summary": (
            "Đương kim vô địch thế giới Gukesh Dommaraju vừa thắp lại hy vọng bảo vệ danh hiệu, sau chiến thắng nghẹt thở ở ván 11 tại Geneva tối 7 tháng 12. "
            "Cầm quân đen và đối mặt nguy cơ bị dẫn cách biệt, kỳ thủ Ấn Độ kiên trì ép tàn cuộc xe tốt suốt 68 nước đi trong gần 5 giờ 30 phút để đánh bại Javokhir Sindarov. "
            "Đây là thắng lợi đầu tiên của Gukesh trước Sindarov sau 14 lần đối đầu cờ tiêu chuẩn, đồng thời mới là thất bại thứ tư của kỳ thủ Uzbekistan sau 77 ván năm nay. "
            "Kết quả này rút ngắn tỷ số trận chung kết tổng trị giá 2,5 triệu USD xuống còn 5-6 khi hai bên chỉ còn 3 ván đấu cuối cùng."
        ),
        "source": "The Guardian / FIDE",
        "news_source": "THE GUARDIAN / FIDE",
        "credit": "FIDE / The Guardian / EPA",
        "voice_preset": "secondary",
        "sentence_charts": {
            "4": {
                "kind": "hud_kpi_card",
                "badge": "GIẢI VUA CỜ THẾ GIỚI 2026 • GENEVA",
                "big_value": "5 – 6 (CÒN 3 VÁN)",
                "label": "Gukesh Dommaraju cầm quân đen thắng Javokhir Sindarov sau 68 nước ở ván 11",
                "sub": "Chiến thắng cờ tiêu chuẩn đầu tiên sau 14 lần gặp, phá cơ hội vô địch sớm của Sindarov",
                "exit_fx": "zoom_dissolve",
            },
        },
        "slots": [
            _slot("title", 0, [_url(GUA_CHESS_1), _url(GUA_CHESS_2)], "FIDE / The Guardian", "Gukesh thắng ván 11 trước Sindarov ở giải Vua cờ 2026"),
            _slot("sentence", 1, [_url(GUA_CHESS_2), _url(GUA_CHESS_1)], "FIDE / The Guardian", "Gukesh níu giữ cơ hội bảo vệ ngôi vương tại Geneva"),
            _slot("sentence", 2, [_url(GUA_CHESS_3), _url(GUA_CHESS_2)], "FIDE / EPA", "Kỳ thủ Ấn Độ thắng sau 68 nước đi kéo dài gần 5,5 tiếng"),
            _slot("sentence", 3, [_url(GUA_CHESS_1), _url(GUA_CHESS_3)], "FIDE / The Guardian", "Chiến thắng cờ tiêu chuẩn đầu tiên trước Sindarov sau 14 lần gặp"),
            _slot("sentence", 4, [_url(GUA_CHESS_2), _url(GUA_CHESS_1)], "FIDE / The Guardian", "Tỷ số rút ngắn xuống 5-6 khi trận chung kết còn 3 ván"),
        ],
    },
    {
        "id": 11,
        "group": "BÓNG CHÀY MLB",
        "title": "Hai cầu thủ bóng chày Cleveland Guardians bị kết tội bán độ cá cược",
        "summary": (
            "Thể thao Mỹ rúng động ngày 7 tháng 12, khi tòa án liên bang tại Brooklyn tuyên hai cầu thủ của đội Cleveland Guardians phạm tội liên quan đến đường dây cá cược. "
            "Cầu thủ ném bóng ngôi sao Emmanuel Clase bị kết tội trên toàn bộ cáo buộc thông đồng với dân cá độ, nhằm dàn xếp các cú ném bóng hỏng có chủ đích. "
            "Đồng đội của anh là Luis Ortiz cũng bị kết án với tội danh rửa tiền trong đường dây cá cược có quy mô hơn 400000 USD. "
            "Đây là lần đầu tiên trong lịch sử giải bóng chày nhà nghề Mỹ MLB, có cầu thủ bị kết án hình sự vì dàn xếp diễn biến trận đấu."
        ),
        "source": "BBC Sport / The Guardian",
        "news_source": "BBC SPORT / THE GUARDIAN",
        "credit": "Getty Images / AP / The Guardian",
        "voice_preset": "primary",
        "sentence_charts": {
            "3": {
                "kind": "editorial_quote",
                "kicker": "PHÁN QUYẾT TẠI TÒA ÁN LIÊN BANG BROOKLYN",
                "title": "Hồi chuông cảnh báo về cá cược hợp pháp tại giải MLB",
                "quote": "Phán quyết lịch sử phơi bày sức ảnh hưởng của các đường dây cá độ lên từng cú ném, trong bối cảnh nhiều giải thể thao Mỹ bắt tay với nhà cái.",
                "author": "Bản tin The Guardian",
                "role": "Phân tích sau phiên tòa ngày 7/12/2026",
                "source_tag": "THE GUARDIAN",
                "is_portrait": False,
                "exit_fx": "slide_left_blur",
            },
        },
        "slots": [
            _slot("title", 0, [_url(BBC_MLB_CLASE), _url(GUA_MLB_CLASE)], "AP / The Guardian", "Emmanuel Clase và Luis Ortiz bị kết tội bán độ tại Mỹ"),
            _slot("sentence", 1, [_url(GUA_MLB_CLASE), _url(BBC_MLB_CLASE)], "The Guardian / AP", "Tòa án liên bang Brooklyn tuyên án ngày 7 tháng 12"),
            _slot("sentence", 2, [_url(BBC_MLB_CLASE), _ddgs("Emmanuel Clase Cleveland Guardians pitching")], "Getty Images / BBC Sport", "Emmanuel Clase phạm toàn bộ tội danh dàn xếp cú ném"),
            _slot("sentence", 3, [_ddgs("Luis Ortiz Cleveland Guardians baseball"), _url(GUA_MLB_CLASE)], "AP / The Guardian", "Luis Ortiz bị kết tội rửa tiền trong đường dây hơn 400000 USD"),
            _slot("sentence", 4, [_ddgs("Major League Baseball stadium night"), _url(BBC_MLB_CLASE)], "Getty Images / AP", "Án hình sự đầu tiên kiểu này trong lịch sử MLB"),
        ],
    },
    {
        "id": 12,
        "group": "CÔNG THỨC 1",
        "title": "Max Verstappen chê thẳng xe Red Bull 2026, McLaren cân nhắc khiếu nại FIA",
        "summary": (
            "Ngay sau khi khép lại mùa giải bằng chiến thắng tại Abu Dhabi, nhà vô địch bốn lần Max Verstappen tuyên bố bỏ buổi chạy thử cuối năm ngày 8 tháng 12. "
            "Tay đua người Hà Lan khẳng định anh không muốn chạm lại chiếc xe Red Bull năm nay thêm lần nào nữa, đồng thời công khai chỉ trích bộ quy chuẩn động cơ mới của F1. "
            "Trong khi đó, đội đua McLaren đang xem xét gửi đơn đề nghị xem xét lại án phạt thời gian dành cho Lando Norris sau va chạm với George Russell. "
            "Án phạt này đã khiến McLaren đánh mất vị trí thứ ba trên bảng xếp hạng các đội đua vào tay chính Red Bull."
        ),
        "source": "Sky Sports / The Guardian",
        "news_source": "SKY SPORTS / THE GUARDIAN",
        "credit": "Sky Sports / Getty Images / The Guardian",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(SKY_F1_MAX), _url(SKY_F1_NORRIS)], "Sky Sports", "Verstappen bỏ buổi chạy thử và McLaren cân nhắc khiếu nại FIA"),
            _slot("sentence", 1, [_url(GUA_F1_MAX), _url(SKY_F1_MAX)], "The Guardian / Sky Sports", "Max Verstappen rút khỏi buổi chạy thử hậu mùa tại Yas Marina"),
            _slot("sentence", 2, [_ddgs("Max Verstappen Red Bull Racing F1 car"), _url(GUA_F1_MAX)], "Getty Images / The Guardian", "Tay đua Hà Lan thẳng thắn chê quy chuẩn động cơ mới của F1"),
            _slot("sentence", 3, [_url(SKY_F1_NORRIS), _ddgs("Lando Norris McLaren F1 Abu Dhabi")], "Sky Sports", "McLaren cân nhắc nộp đơn xem xét lại án phạt của Lando Norris"),
            _slot("sentence", 4, [_url(SKY_F1_RBR_MCL), _url(SKY_F1_NORRIS)], "Sky Sports", "Án phạt khiến McLaren mất hạng 3 đồng đội vào tay Red Bull"),
        ],
    },
    {
        "id": 13,
        "group": "TƯỞNG NIỆM",
        "title": "Cựu tuyển thủ Nam Phi Thando Mngomeni bị sát hại tại Johannesburg",
        "summary": (
            "Bóng đá Nam Phi bàng hoàng trước tin cựu tiền vệ đội tuyển quốc gia Thando Mngomeni được phát hiện bị sát hại tại thành phố Johannesburg. "
            "Cảnh sát địa phương xác nhận thi thể cầu thủ 43 tuổi được tìm thấy vào chiều 7 tháng 12 với nhiều vết đâm, chỉ vài giờ sau khi gia đình trình báo mất tích. "
            "Theo thông tin ban đầu, Mngomeni rời nhà vào tối Chủ Nhật để đi thăm bạn nhưng không trở về nhà và mất hoàn toàn liên lạc. "
            "Lực lượng chức năng đã mở cuộc điều tra vụ án mạng, trong bối cảnh người hâm mộ Nam Phi gửi nhiều lời tri ân tới cựu ngôi sao của câu lạc bộ Mamelodi Sundowns."
        ),
        "source": "BBC Football",
        "news_source": "BBC FOOTBALL",
        "credit": "BBC Sport / Getty Images",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(BBC_THANDO_1), _ddgs("FNB Stadium Johannesburg South Africa")], "BBC Sport", "Tưởng niệm cựu tuyển thủ Nam Phi Thando Mngomeni"),
            _slot("sentence", 1, [_ddgs("Mamelodi Sundowns South Africa football"), _url(BBC_THANDO_1)], "Getty Images / BBC Sport", "Cựu tiền vệ tuyển Nam Phi qua đời ở tuổi 43 tại Johannesburg"),
            _slot("sentence", 2, [_url(BBC_THANDO_1), _ddgs("Bafana Bafana South Africa football")], "BBC Sport", "Cảnh sát xác nhận phát hiện thi thể nạn nhân chiều 7 tháng 12"),
            _slot("sentence", 3, [_ddgs("Johannesburg South Africa football stadium"), _url(BBC_THANDO_1)], "Getty Images / BBC Sport", "Gia đình trình báo mất tích từ tối Chủ Nhật sau khi mất liên lạc"),
            _slot("sentence", 4, [_url(BBC_THANDO_1), _ddgs("South Africa national football team tribute")], "BBC Sport", "Người hâm mộ và CLB Mamelodi Sundowns tưởng nhớ cố cầu thủ"),
        ],
    },
    {
        "id": 14,
        "group": "BÓNG ĐÁ SCOTLAND",
        "title": "Đêm VAR hỗn loạn tại Scotland: Rangers thắng Hibernian đòi lại ngôi đầu",
        "summary": (
            "Rangers vừa đòi lại ngôi đầu giải vô địch quốc gia Scotland với khoảng cách 2 điểm nhiều hơn Celtic, sau thắng lợi 2-1 đầy hỗn loạn trước Hibernian. "
            "Tiền đạo Ryan Naderi lập cú đúp bàn thắng từ chấm phạt đền, trong trận đấu mà công nghệ VAR liên tục trở thành tâm điểm tranh cãi. "
            "Ở quả phạt đền thứ hai trong hiệp hai, thủ môn Raphael Sallinger đẩy được cú sút nhưng VAR bắt lỗi di chuyển khỏi vạch vôi, giúp Naderi đá lại thành công. "
            "Trước đó, một cầu thủ đã phải nhận thẻ đỏ trực tiếp rồi lại được VAR xóa án, khép lại chuỗi 17 trận bất bại ấn tượng của thầy trò huấn luyện viên Derek McInnes."
        ),
        "source": "Sky Sports / BBC Sport",
        "news_source": "SKY SPORTS / BBC SPORT",
        "credit": "Sky Sports / BBC Sport / PA",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(SKY_RAN_NADERI), _url(BBC_RAN_VAR)], "Sky Sports / BBC Sport", "Rangers thắng Hibernian 2-1 đòi lại ngôi đầu bảng Scotland"),
            _slot("sentence", 1, [_url(BBC_RAN_CELT), _url(SKY_RAN_NADERI)], "BBC Sport / Sky Sports", "Rangers vươn lên hơn Celtic 2 điểm trên bảng xếp hạng"),
            _slot("sentence", 2, [_url(SKY_RAN_NADERI), _ddgs("Ryan Naderi Rangers penalty Hibernian")], "Sky Sports", "Ryan Naderi ghi cả 2 bàn thắng từ chấm phạt đền"),
            _slot("sentence", 3, [_url(BBC_RAN_VAR), _url(SKY_RAN_NADERI)], "BBC Sport / Sky Sports", "Quả phạt đền được đá lại sau khi VAR bắt lỗi thủ môn rời vạch"),
            _slot("sentence", 4, [_ddgs("Rangers FC Ibrox Stadium Glasgow"), _url(BBC_RAN_CELT)], "PA / BBC Sport", "Rangers nối dài mạch 17 trận bất bại giữa đêm VAR kịch tính"),
        ],
    },
    {
        "id": 15,
        "group": "QUYỀN ANH THẾ GIỚI",
        "title": "Nước Anh sục sôi trước đại chiến Fury gặp Joshua và lời thách đấu của Jake Paul",
        "summary": (
            "Không khí quyền Anh tại Cardiff đang nóng hơn bao giờ hết, trước cuộc so găng lịch sử giữa Tyson Fury và Anthony Joshua vào ngày 11 tháng 12. "
            "Trong buổi giao lưu với người hâm mộ, Anthony Joshua tỏ ra đầy hưng phấn khi cùng đám đông hòa giọng hát vang, sẵn sàng cho trận đấu được chờ đợi hơn một thập kỷ. "
            "Ở một diễn biến liên quan, võ sĩ mạng xã hội Jake Paul vừa tuyên bố muốn tái đấu với chính Anthony Joshua sau khi bình phục chấn thương gãy hàm. "
            "Tuy nhiên, Jake Paul đặt điều kiện phải đánh bại ngôi sao kickboxing Cedric Doumbé vào ngày 24 tháng 12 tại Dubai, và khẳng định sẽ giải nghệ nếu thua trận."
        ),
        "source": "BBC Sport / Sky Sports / VnExpress",
        "news_source": "BBC SPORT / SKY SPORTS",
        "credit": "Sky Sports / PA / Getty Images",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(VNE_JOSHUA), _url(VNE_FURY_CLEAN)], "Getty Images / VnExpress", "Đại chiến quyền Anh Tyson Fury gặp Anthony Joshua tại Cardiff"),
            _slot("sentence", 1, [_url(VNE_FURY_CLEAN), _ddgs("Tyson Fury heavyweight boxing ring")], "Getty Images", "Hai ngôi sao hạng nặng Anh quốc thượng đài ngày 11 tháng 12"),
            _slot("sentence", 2, [_ddgs("Anthony Joshua Cardiff boxing ring"), _url(VNE_JOSHUA)], "Getty Images / PA", "Anthony Joshua giao lưu đầy khí thế với khán giả tại Cardiff"),
            _slot("sentence", 3, [_url(SKY_PAUL_AJ), _ddgs("Jake Paul boxing training Dubai")], "Sky Sports", "Jake Paul muốn tái đấu Anthony Joshua sau khi khỏi chấn thương hàm"),
            _slot("sentence", 4, [_url(VNE_FURY_CLEAN), _url(VNE_JOSHUA)], "Getty Images", "Jake Paul sẽ giải nghệ nếu thua Cedric Doumbé ngày 24 tháng 12"),
        ],
    },

    # ═══════════════ CỤM 2: BÓNG ĐÁ & THỂ THAO VIỆT NAM (16–23) ═══════════════
    {
        "id": 16,
        "group": "V-LEAGUE 2026-2027",
        "title": "Thể Công Viettel hòa tranh cãi SHB Đà Nẵng, nối dài chuỗi 15 trận không thắng",
        "summary": (
            "Trận đấu muộn vòng 10 V-League tối 7 tháng 12 trên sân Chi Lăng khép lại với tỷ số hòa 1-1 đầy tiếc nuối, "
            "khi Thể Công Viettel để chủ nhà SHB Đà Nẵng chia điểm. "
            "Đội bóng áo lính mở tỷ số ở phút 54 nhờ cú sút xa đổi hướng của Khuất Văn Khang, nhưng bị gỡ hòa phút 71 sau tình huống phạt góc chạm lưng Võ Hữu Việt Hoàng. "
            "Bàn thua khiến các cầu thủ và huấn luyện viên Guilherme Almeida phản ứng dữ dội, vì cho rằng hậu vệ Đào Văn Nam bị đẩy ngã trước khi VAR công nhận bàn thắng. "
            "Kết quả này khiến Thể Công Viettel trải qua trận thứ 15 liên tiếp không thắng trên mọi đấu trường, chỉ tạm thoát đáy bảng khi có cùng 7 điểm nhưng hơn hiệu số Đồng Nai. "
            "Trên đỉnh bảng xếp hạng sau vòng 10, Thép Xanh Nam Định vững vàng ngôi đầu với 21 điểm, hơn nhóm Sông Lam Nghệ An, Công an Hà Nội và Hà Nội FC 3 điểm."
        ),
        "source": "Thanh Niên / Tuổi Trẻ / Dân Trí",
        "news_source": "THANH NIÊN / TUỔI TRẺ",
        "credit": "Thanh Niên / Tuổi Trẻ / VPF",
        "voice_preset": "secondary",
        "sentence_charts": {
            "4": {
                "kind": "stat_bars",
                "kicker": "BẢNG XẾP HẠNG V-LEAGUE SAU VÒNG 10",
                "title": "Thép Xanh Nam Định dẫn đầu, nhóm cuối bám đuổi sát sao",
                "unit": "Đơn vị: Điểm số sau vòng 10",
                "items": [
                    {"label": "1. Thép Xanh Nam Định", "value": 100, "display": "21 điểm", "color": "linear-gradient(90deg, #10B981, #34D399)"},
                    {"label": "2–4. SLNA, CAHN, Hà Nội FC", "value": 86, "display": "18 điểm", "color": "linear-gradient(90deg, #38BDF8, #06B6D4)"},
                    {"label": "11. SHB Đà Nẵng", "value": 52, "display": "11 điểm", "color": "linear-gradient(90deg, #64748B, #94A3B8)"},
                    {"label": "13. Thể Công Viettel", "value": 33, "display": "7 điểm (HS -5)", "highlight": True},
                    {"label": "14. TP.Đồng Nai", "value": 33, "display": "7 điểm (HS -11)", "color": "linear-gradient(90deg, #EF4444, #F87171)"},
                ],
                "exit_fx": "collapse_down",
            },
        },
        "slots": [
            _slot("title", 0, [_url(TN_TCV_DN_1), _url(TT_TCV_MATCH)], "Thanh Niên / Tuổi Trẻ", "Thể Công Viettel hòa SHB Đà Nẵng 1-1 trên sân Chi Lăng"),
            _slot("sentence", 1, [_url(TN_TCV_DN_2), _url(VNE_TCV_DN)], "Thanh Niên / VnExpress", "Trận đấu muộn vòng 10 V-League diễn ra tối 7 tháng 12"),
            _slot("sentence", 2, [_url(TT_TCV_MATCH), _url(TN_TCV_DN_1)], "Tuổi Trẻ / Thanh Niên", "Khuất Văn Khang mở tỷ số phút 54 trước khi Đà Nẵng gỡ hòa phút 71"),
            _slot("sentence", 3, [_url(TT_TCV_HLV), _ddgs("V-League referee VAR Vietnam football")], "Tuổi Trẻ", "HLV Guilherme Almeida phản ứng sau quyết định công nhận bàn thắng"),
            _slot("sentence", 4, [_url(VNE_TCV_DN), _url(TN_TCV_DN_2)], "VnExpress / Thanh Niên", "Thể Công Viettel nối dài 15 trận không thắng, đứng áp chót bảng"),
            _slot("sentence", 5, [_url(TN_TCV_DN_1), _ddgs("Thép Xanh Nam Định V-League football")], "Thanh Niên / VPF", "Thép Xanh Nam Định giữ ngôi đầu V-League với 21 điểm"),
        ],
    },
    {
        "id": 17,
        "group": "BÓNG ĐÁ VIỆT NAM",
        "title": "Quang Hải báo tin vui chấn thương giữa nỗi lo tụt hạng châu Á",
        "summary": (
            "Tiền vệ Nguyễn Quang Hải mang lại sự nhẹ nhõm cho người hâm mộ câu lạc bộ Công an Hà Nội, khi xác nhận anh chỉ bị chuột rút ở trận thắng Ninh Bình 1-0. "
            "Dù phải rời sân bằng cáng ở phút 85 sau tình huống tiếp đất, thủ quân đội bóng ngành công an không gặp chấn thương nặng và sẵn sàng tập luyện trở lại. "
            "Tuy nhiên trên bình diện châu lục, thành tích nghèo nàn với vỏn vẹn 2 điểm của Thể Công Viettel ở Cúp C2 châu Á đang kéo lùi điểm số của Việt Nam. "
            "Hiện tại, Công an Hà Nội trở thành điểm sáng hiếm hoi gánh vác điểm số, giúp bóng đá Việt Nam tránh nguy cơ bị các đối thủ Đông Nam Á vượt mặt trên bảng xếp hạng AFC."
        ),
        "source": "Thanh Niên / Tuổi Trẻ",
        "news_source": "THANH NIÊN / TUỔI TRẺ",
        "credit": "Tuổi Trẻ / Thanh Niên / Ngọc Lê",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(TT_QUANG_HAI), _url(TN_CAHN_AFC)], "Tuổi Trẻ / Thanh Niên", "Quang Hải chỉ bị chuột rút và điểm số CLB Việt Nam tại AFC"),
            _slot("sentence", 1, [_url(TN_CAHN_NB), _url(TT_QUANG_HAI)], "Thanh Niên / Tuổi Trẻ", "Quang Hải xác nhận chỉ bị chuột rút sau chiến thắng trước Ninh Bình"),
            _slot("sentence", 2, [_url(TT_QUANG_HAI), _url(TN_CAHN_NB)], "Tuổi Trẻ / Thanh Niên", "Đội trưởng CAHN không dính chấn thương nặng dù phải rời sân bằng cáng"),
            _slot("sentence", 3, [_url(TN_TCV_AFC), _ddgs("AFC Champions League Two football match")], "Thanh Niên", "Thất bại của Thể Công Viettel kéo lùi điểm số bóng đá Việt Nam"),
            _slot("sentence", 4, [_url(TN_CAHN_AFC), _url(TN_CAHN_NB)], "Thanh Niên", "CLB Công an Hà Nội là điểm sáng hiếm hoi giữ điểm trên bảng AFC"),
        ],
    },
    {
        "id": 18,
        "group": "SHOPEE CUP 2026",
        "title": "CLB Công an TP.HCM sang Singapore quyết giành ngôi đầu bảng Shopee Cup",
        "summary": (
            "Sáng 7 tháng 12, câu lạc bộ Công an TP.HCM đã có mặt tại Singapore để chuẩn bị cho chuyến làm khách trước Tampines Rovers, "
            "ở lượt trận thứ ba bảng A giải vô địch các câu lạc bộ Đông Nam Á. "
            "Trận đấu sẽ diễn ra lúc 18 giờ 30 ngày 9 tháng 12 trên sân vận động Bishan, nơi đội thắng sẽ độc chiếm vị trí dẫn đầu bảng đấu. "
            "Sau hai lượt trận đầu tiên, cả Công an TP.HCM và đại diện Singapore cùng sở hữu 4 điểm và hiệu số dương 1, nhưng đối thủ tạm xếp trên nhờ ghi nhiều bàn hơn. "
            "Với tinh thần hưng phấn sau trận thắng Buriram United nhờ cú sút phút 88 của Quốc Cường, đại diện Việt Nam đặt quyết tâm giành trọn 3 điểm ngay trên sân khách."
        ),
        "source": "Thanh Niên",
        "news_source": "THANH NIÊN",
        "credit": "Thanh Niên / CLB Công an TP.HCM",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(TN_CATPHCM_1), _url(TN_CATPHCM_2)], "Thanh Niên", "CLB Công an TP.HCM sang Singapore đấu Tampines Rovers"),
            _slot("sentence", 1, [_url(TN_CATPHCM_2), _url(TN_CATPHCM_1)], "Thanh Niên", "Đại diện Việt Nam đặt chân tới Singapore sáng 7 tháng 12"),
            _slot("sentence", 2, [_url(TN_CATPHCM_3), _ddgs("Bishan Stadium Singapore football")], "Thanh Niên", "Trận đấu trên sân Bishan lúc 18 giờ 30 ngày 9 tháng 12"),
            _slot("sentence", 3, [_url(TN_CATPHCM_1), _url(TN_CATPHCM_3)], "Thanh Niên", "Hai đội đang cùng có 4 điểm và hiệu số dương 1 tại bảng A"),
            _slot("sentence", 4, [_url(TN_CATPHCM_2), _url(TN_CATPHCM_1)], "Thanh Niên", "Thầy trò CLB Công an TP.HCM hướng tới chiến thắng để chiếm ngôi đầu"),
        ],
    },
    {
        "id": 19,
        "group": "ĐẠI HỘI THỂ THAO 2026",
        "title": "Đoàn TP.HCM chạm mốc 175 huy chương vàng, lực sĩ Trần Minh Trí phá kỷ lục cử tạ",
        "summary": (
            "Tính đến hết ngày thi đấu 7 tháng 12 tại Đại hội Thể thao toàn quốc 2026, đoàn chủ nhà TP.HCM tiếp tục dẫn đầu bảng tổng sắp với 175 huy chương vàng và tổng cộng 485 huy chương. "
            "Đứng thứ hai là đoàn Hà Nội với 147 huy chương vàng, còn đoàn Quân Đội giữ vị trí thứ ba với 71 huy chương vàng. "
            "Tâm điểm trên sàn đấu thuộc về lực sĩ 22 tuổi Trần Minh Trí của đơn vị An Giang, khi anh quyết định đôn từ hạng 65 kg sở trường lên tranh tài ở hạng 71 kg nam. "
            "Dù gặp nhiều đối thủ nặng ký, Trần Minh Trí vẫn xuất sắc thâu tóm 2 huy chương vàng, đạt mức cử giật 141 kg bằng kỷ lục và chinh phục 176 kg cử đẩy để phá kỷ lục đại hội."
        ),
        "source": "Thanh Niên / Báo Mới / 24h",
        "news_source": "THANH NIÊN / ĐẠI HỘI 2026",
        "credit": "Thanh Niên / Khả Hòa",
        "voice_preset": "primary",
        "sentence_charts": {
            "2": {
                "kind": "stat_bars",
                "kicker": "BẢNG TỔNG SẮP ĐẠI HỘI THỂ THAO TOÀN QUỐC (HẾT 07/12)",
                "title": "Top 5 đoàn dẫn đầu cuộc đua huy chương vàng",
                "unit": "Đơn vị: Huy chương vàng",
                "items": [
                    {"label": "1. TP. Hồ Chí Minh (Tổng 485 HC)", "value": 175, "display": "175 HCV", "highlight": True},
                    {"label": "2. Hà Nội (Tổng 383 HC)", "value": 147, "display": "147 HCV", "color": "linear-gradient(90deg, #38BDF8, #06B6D4)"},
                    {"label": "3. Quân Đội (Tổng 240 HC)", "value": 71, "display": "71 HCV", "color": "linear-gradient(90deg, #10B981, #34D399)"},
                    {"label": "4. Hải Phòng (Tổng 148 HC)", "value": 55, "display": "55 HCV", "color": "linear-gradient(90deg, #F59E0B, #FBBF24)"},
                    {"label": "5. Công An Nhân Dân (Tổng 150 HC)", "value": 50, "display": "50 HCV", "color": "linear-gradient(90deg, #64748B, #94A3B8)"},
                ],
                "exit_fx": "clip_wipe_left",
            },
        },
        "slots": [
            _slot("title", 0, [_url(TN_WEIGHT_1), _url(TN_WEIGHT_2)], "Thanh Niên", "Đô cử Trần Minh Trí phá kỷ lục cử tạ và bảng tổng sắp Đại hội 2026"),
            _slot("sentence", 1, [_url(TN_WEIGHT_2), _ddgs("Đại hội Thể thao toàn quốc 2026 TP HCM")], "Thanh Niên", "Đoàn TP.HCM chạm mốc 175 HCV đến hết ngày 7 tháng 12"),
            _slot("sentence", 2, [_url(TN_WEIGHT_1), _url(TN_WEIGHT_2)], "Thanh Niên", "Hà Nội đạt 147 HCV và Quân Đội đứng thứ ba với 71 HCV"),
            _slot("sentence", 3, [_url(TN_WEIGHT_2), _url(TN_WEIGHT_1)], "Thanh Niên", "Trần Minh Trí bất ngờ đôn lên tranh tài hạng 71 kg nam"),
            _slot("sentence", 4, [_url(TN_WEIGHT_1), _url(TN_WEIGHT_2)], "Thanh Niên", "Lực sĩ An Giang giành cú đúp HCV và phá kỷ lục cử đẩy 176 kg"),
        ],
    },
    {
        "id": 20,
        "group": "ĐẠI HỘI THỂ THAO 2026",
        "title": "Thanh Thúy đưa bóng chuyền nữ Tây Ninh vào bán kết gặp Hà Nội",
        "summary": (
            "Tại nhà thi đấu Rạch Miễu tối 7 tháng 12, đội bóng chuyền nữ Tây Ninh đánh bại Ninh Bình 3-0 với tỷ số các ván 25-12, 25-23 và 25-18 để giành vé vào bán kết Đại hội. "
            "Chủ công Trần Thị Thanh Thúy tiếp tục sắm vai đầu tàu giúp đội nhà ngược dòng ở ván hai sau khi bị dẫn 17-21, trong ngày chuyền hai Kim Thoa tái xuất ấn tượng sau chấn thương. "
            "Ở trận bán kết vào ngày 10 tháng 12, Tây Ninh sẽ tái ngộ đội bóng chuyền nữ Hà Nội, tập thể vừa thắng dễ Hưng Yên 3-0 ở trận tứ kết còn lại. "
            "Trong khi đó ở nội dung bóng chuyền nam, đội Ninh Bình thể hiện bản lĩnh vượt qua Đà Nẵng với tỷ số 3-1 để góp mặt ở bán kết."
        ),
        "source": "Thanh Niên / Tuổi Trẻ / Dân Trí",
        "news_source": "THANH NIÊN / TUỔI TRẺ",
        "credit": "Thanh Niên / Tuổi Trẻ",
        "voice_preset": "secondary",
        "sentence_charts": {
            "1": {
                "kind": "match_scoreboard",
                "league": "TỨ KẾT BÓNG CHUYỀN NỮ • ĐẠI HỘI 2026",
                "title": "Tây Ninh thắng trắng Ninh Bình tại nhà thi đấu Rạch Miễu",
                "venue": "TP. HỒ CHÍ MINH",
                "status": "KẾT THÚC",
                "home": {"name": "Nữ Tây Ninh", "score": 3, "color": "#06B6D4", "note": "25-12 • 25-23 • 25-18"},
                "away": {"name": "Nữ Ninh Bình", "score": 0, "color": "#64748B", "note": "Dẫn 21-17 ở set 2 nhưng hụt hơi"},
                "events": [
                    {"minute": "Set 1", "player": "Tây Ninh thắng cách biệt 25-12", "team": "Nữ Tây Ninh"},
                    {"minute": "Set 2", "player": "Kim Thoa vào sân, Thanh Thúy gỡ ngược 25-23", "team": "Nữ Tây Ninh"},
                    {"minute": "Set 3", "player": "Tây Ninh ấn định tỷ số 25-18, gặp Hà Nội ở bán kết", "team": "Nữ Tây Ninh"},
                ],
                "exit_fx": "fold_vertical",
            },
        },
        "slots": [
            _slot("title", 0, [_url(TN_VB_TT_1), _url(TT_VB_TN_1)], "Thanh Niên / Tuổi Trẻ", "Thanh Thúy đưa bóng chuyền nữ Tây Ninh vào bán kết Đại hội"),
            _slot("sentence", 1, [_url(TT_VB_TN_1), _url(TN_VB_TT_1)], "Tuổi Trẻ / Thanh Niên", "Tây Ninh đánh bại Ninh Bình 3-0 tối 7 tháng 12 tại Rạch Miễu"),
            _slot("sentence", 2, [_url(TN_VB_TT_2), _url(TT_VB_TN_2)], "Thanh Niên / Tuổi Trẻ", "Thanh Thúy và chuyền hai Kim Thoa giúp Tây Ninh lội ngược dòng set 2"),
            _slot("sentence", 3, [_url(TT_VB_TN_2), _url(TN_VB_TT_2)], "Tuổi Trẻ / Thanh Niên", "Tây Ninh tái đấu bóng chuyền nữ Hà Nội ở bán kết ngày 10 tháng 12"),
            _slot("sentence", 4, [_url(TN_VB_TT_1), _ddgs("bóng chuyền nam Ninh Bình Đại hội thể thao")], "Thanh Niên", "Ở nội dung nam, Ninh Bình vượt qua Đà Nẵng 3-1 vào bán kết"),
        ],
    },
    {
        "id": 21,
        "group": "ĐẠI HỘI THỂ THAO 2026",
        "title": "Trương Vinh Hiển và Ngọc Nhi ngược dòng giành huy chương vàng Pickleball",
        "summary": (
            "Sân trung tâm môn pickleball tại TP.HCM ngày 7 tháng 12 chứng kiến màn so tài đỉnh cao, "
            "ở trận chung kết nội dung đôi nam nữ Đại hội Thể thao toàn quốc 2026. "
            "Cặp đôi Trương Vinh Hiển và Sophia Huỳnh Trần Ngọc Nhi có màn lội ngược dòng đầy bản lĩnh, "
            "để vượt qua cặp Lý Hoàng Nam và Sophia Phương Anh. "
            "Chiến thắng trong cuộc nội chiến của đoàn Công an Nhân dân giúp cặp đôi vàng khẳng định phong độ ổn định, "
            "sau khi từng thắng 2-0 tại vòng bảng. "
            "Trước đó ở các nội dung đánh đơn, Huỳnh Thiên Phúc giành huy chương vàng đơn nam còn Huỳnh Phương Đài Trang đăng quang ở nội dung đơn nữ."
        ),
        "source": "Thanh Niên / VOH",
        "news_source": "THANH NIÊN / VOH",
        "credit": "Thanh Niên / Khả Hòa",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(TN_PICK_1), _url(TN_PICK_2)], "Thanh Niên", "Trương Vinh Hiển và Ngọc Nhi giành HCV đôi nam nữ Pickleball"),
            _slot("sentence", 1, [_url(TN_PICK_2), _url(TN_PICK_1)], "Thanh Niên", "Chung kết đôi nam nữ Pickleball Đại hội 2026 tại TP.HCM"),
            _slot("sentence", 2, [_url(TN_PICK_3), _url(TN_PICK_2)], "Thanh Niên", "Trương Vinh Hiển và Ngọc Nhi ngược dòng thắng Lý Hoàng Nam và Phương Anh"),
            _slot("sentence", 3, [_url(TN_PICK_1), _url(TN_PICK_3)], "Thanh Niên", "Hai cặp đôi của đoàn Công an Nhân dân cống hiến màn rượt đuổi kịch tính"),
            _slot("sentence", 4, [_ddgs("pickleball tournament Vietnam championship"), _url(TN_PICK_2)], "Thanh Niên", "Ở các nội dung đơn, Huỳnh Thiên Phúc và Huỳnh Phương Đài Trang đăng quang"),
        ],
    },
    {
        "id": 22,
        "group": "BILLIARDS QUỐC TẾ",
        "title": "Cơ thủ Nguyễn Đình Quốc tung sê-ri 17 điểm tại World Cup Ai Cập",
        "summary": (
            "Tại chặng World Cup billiards carom 3 băng Hurghada 2026 ở Ai Cập tối 7 tháng 12, cơ thủ Nguyễn Đình Quốc xuất sắc vượt qua vòng loại thứ hai. "
            "Sau chiến thắng 30-26 trước Fedri Tezcan, đại diện Việt Nam gặp nhiều bế tắc khi chỉ ghi được 3 điểm sau 16 lượt cơ ở trận quyết định gặp Uludaglilar. "
            "Bước ngoặt bùng nổ đến ở lượt cơ thứ 17, khi Nguyễn Đình Quốc tung ra một sê-ri 17 điểm đẹp mắt để lật ngược thế cờ, ấn định thành tích toàn thắng bảng J. "
            "Đây là sê-ri cao nhất giải tính đến lúc này, tạo đà tâm lý cho đội tuyển Việt Nam trước khi Trần Quyết Chiến bước vào thi đấu từ vòng loại thứ tư ngày 9 tháng 12."
        ),
        "source": "Thanh Niên",
        "news_source": "THANH NIÊN",
        "credit": "Thanh Niên / UMB",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(TN_BIL_NDQ), _url(TN_BIL_TQC)], "Thanh Niên / UMB", "Nguyễn Đình Quốc tung sê-ri 17 điểm tại World Cup billiards Ai Cập"),
            _slot("sentence", 1, [_url(TN_BIL_NCL), _url(TN_BIL_NDQ)], "Thanh Niên", "Nguyễn Đình Quốc toàn thắng vòng loại thứ hai bảng J tối 7 tháng 12"),
            _slot("sentence", 2, [_url(TN_BIL_NDQ), _url(TN_BIL_NCL)], "Thanh Niên", "Cơ thủ Việt Nam vượt qua khó khăn sau 16 lượt cơ đầu bế tắc"),
            _slot("sentence", 3, [_ddgs("carom 3 cushion billiards tournament"), _url(TN_BIL_NDQ)], "Thanh Niên", "Sê-ri 17 điểm ở lượt cơ thứ 17 giúp Đình Quốc thắng thuyết phục"),
            _slot("sentence", 4, [_url(TN_BIL_TQC), _url(TN_BIL_NCL)], "Thanh Niên", "Trần Quyết Chiến sẽ ra quân từ vòng loại thứ tư ngày 9 tháng 12"),
        ],
    },
    {
        "id": 23,
        "group": "BẮN SÚNG THẾ GIỚI",
        "title": "Xạ thủ Trịnh Thu Vinh xếp hạng 7 chung kết ISSF World Cup Final 2026",
        "summary": (
            "Tối 7 tháng 12 tại Italy, xạ thủ Trịnh Thu Vinh hoàn tất kỳ giải ISSF World Cup Final đầu tiên trong sự nghiệp ở vị trí thứ 7 chung cuộc. "
            "Cô là vận động viên Việt Nam duy nhất đủ điều kiện góp mặt tại giải đấu tinh hoa cuối năm của Liên đoàn Bắn súng Thế giới. "
            "Trịnh Thu Vinh giành vé dự giải nhờ tấm huy chương bạc nội dung 25 mét súng ngắn thể thao nữ, tại giải vô địch thế giới ở Qatar hồi tháng 11. "
            "Đối đầu trực tiếp với những nhà vô địch thế giới và các tay súng hàng đầu châu Á, vị trí trong nhóm 7 xạ thủ xuất sắc nhất là bước đệm quan trọng cho cô."
        ),
        "source": "VnExpress / ISSF",
        "news_source": "VNEXPRESS / ISSF",
        "credit": "ISSF / VnExpress",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(VNE_TTV_1), _url(VNE_TTV_2)], "ISSF / VnExpress", "Trịnh Thu Vinh dự chung kết ISSF World Cup Final 2026 tại Italy"),
            _slot("sentence", 1, [_url(VNE_TTV_2), _url(VNE_TTV_1)], "ISSF", "Trịnh Thu Vinh xếp hạng 7 chung kết 25m súng ngắn thể thao nữ"),
            _slot("sentence", 2, [_url(VNE_TTV_1), _ddgs("ISSF World Cup shooting air pistol final")], "ISSF", "Xạ thủ Việt Nam duy nhất góp mặt ở sân chơi tinh hoa cuối năm"),
            _slot("sentence", 3, [_ddgs("Trịnh Thu Vinh bắn súng Việt Nam"), _url(VNE_TTV_2)], "VnExpress / ISSF", "Vé tham dự đến từ tấm HCB giải vô địch thế giới 2026 tại Qatar"),
            _slot("sentence", 4, [_url(VNE_TTV_2), _url(VNE_TTV_1)], "ISSF", "Màn cọ xát giá trị với nhóm xạ thủ hàng đầu thế giới"),
        ],
    },

    # ═══════════════ MỤC 24: CÁC TIN THỂ THAO KHÁC (CÂU LIÊN KẾT GIỌNG NAM -> GIỌNG NỮ ĐỌC TIN) ═══════════════
    {
        "id": 24,
        "group": "CÁC TIN THỂ THAO KHÁC",
        "title": "Điểm nhanh các tin thể thao đáng chú ý khác",
        "title_voice_preset": "primary",
        "spoken_title": "Đó là 23 tin thể thao nổi bật nhất hôm nay. Tiếp theo đây, mời quý vị cùng điểm nhanh các tin thể thao bên lề đáng chú ý khác.",
        "summary": (
            "Tại đấu trường Đông Nam Á, dư luận khu vực bức xúc khi Hội đồng Olympic Malaysia giữ nguyên 43 môn tại SEA Games 2027, loại bỏ môn đua thuyền thế mạnh của Việt Nam. "
            "Cũng tại Malaysia, câu lạc bộ Johor Darul Ta'zim lập kỷ lục thế giới với chuỗi 115 trận bất bại liên tiếp, ở giải vô địch quốc nội từ tháng 4 năm 2021. "
            "Trong khi đó, cựu Tổng giám đốc Liên đoàn Bóng đá Australia tiết lộ kế hoạch liên minh 6 nước đồng đăng cai World Cup, gồm Việt Nam nhưng vắng mặt Thái Lan. "
            "Ở giải vô địch Indonesia, báo chí Hà Lan đặc biệt chú ý vụ tuyển thủ Thom Haye bị ngoại binh đối phương hành hung trong đường hầm sau trận đấu. "
            "Quay về V-League, hậu vệ Việt kiều 22 tuổi Tyler James Thai Crawford vừa ghi bàn thắng đầu tiên cho Thép Xanh Nam Định, mở thêm phương án cho đội tuyển Việt Nam. "
            "Về chính sách thể thao, Bộ Tài chính đề xuất nâng hạn mức đặt cược bóng đá quốc tế hợp pháp lên 10 triệu đồng một người mỗi ngày, trong dự thảo nghị định mới. "
            "Trên bàn cờ châu Á và thế giới, kỳ thủ 21 tuổi Tưởng Minh Thành thắng nhà vô địch thế giới Mạnh Thần ở giải Vị Nam, còn cậu bé 12 tuổi hai lần chào Namaste thay vì bắt tay Magnus Carlsen. "
            "Tại Anh quốc, Harry Kane dẫn đầu danh sách 6 ứng viên giải Nhân vật Thể thao của Năm của đài BBC, còn cựu đội trưởng cricket nữ Heather Knight giải nghệ ở tuổi 35. "
            "Ở Mỹ, đội vô địch NBA New York Knicks vừa tặng Tổng thống Donald Trump nhẫn vô địch tại Nhà Trắng, trong khi Jalen Hurts tiến triển tích cực trong điều trị cục máu đông. "
            "Cũng tại giải bóng bầu dục NFL, Los Angeles Chargers quyết định sa thải điều phối viên tấn công Mike McDaniel sau khởi đầu 1 thắng 11 thua. "
            "Khép lại bản tin, xạ thủ vô địch ASIAD Phạm Quang Huy chuẩn bị tổ chức đám cưới trong tháng 12, còn huấn luyện viên Harry Kewell gây thích thú khi tự lái xe máy tại Hà Nội."
        ),
        "source": "Thanh Niên / Tuổi Trẻ / VnExpress / BBC Sport / The Guardian / Sky Sports",
        "news_source": "TỔNG HỢP QUỐC TẾ & VIỆT NAM",
        "credit": "Tuổi Trẻ / Thanh Niên / BBC Sport / The Guardian",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(BBC_SPOTY_KANE), _url(TT_ROWING)], "BBC Sport / Tuổi Trẻ", "Tổng hợp các tin thể thao bên lề đáng chú ý khác"),
            _slot("sentence", 1, [_url(TT_ROWING), _ddgs("SEA Games rowing Vietnam athletes")], "Tuổi Trẻ", "Malaysia loại môn đua thuyền khỏi chương trình SEA Games 2027"),
            _slot("sentence", 2, [_ddgs("Johor Darul Tazim Sultan Ibrahim Stadium Malaysia"), _url(TT_THOM_HAYE)], "Dân Trí / JDT", "Johor Darul Ta'zim lập kỷ lục 115 trận bất bại tại Malaysia"),
            _slot("sentence", 3, [_url(TT_WC_ALLIANCE), _ddgs("ASEAN Australia World Cup football stadium")], "Tuổi Trẻ", "Liên minh 6 nước đồng đăng cai World Cup có Việt Nam nhưng vắng Thái Lan"),
            _slot("sentence", 4, [_url(TT_THOM_HAYE), _ddgs("Persib Bandung football match Indonesia")], "Tuổi Trẻ", "Tuyển thủ Indonesia Thom Haye bị tấn công trong đường hầm"),
            _slot("sentence", 5, [_url(TN_VIETKIEU), _ddgs("Thép Xanh Nam Định V-League football")], "Thanh Niên", "Hậu vệ Việt kiều Tyler James Thai Crawford ghi bàn đầu tiên tại V-League"),
            _slot("sentence", 6, [_url(TN_BETTING), _ddgs("Premier League football stadium night")], "Thanh Niên", "Đề xuất nâng hạn mức đặt cược bóng đá quốc tế hợp pháp lên 10 triệu đồng"),
            _slot("sentence", 7, [_url(TT_XIANGQI), _url(VNE_CARLSEN)], "Tuổi Trẻ / VnExpress", "Tưởng Minh Thành thắng Mạnh Thần và kỳ thủ 12 tuổi chào Namaste với Carlsen"),
            _slot("sentence", 8, [_url(BBC_SPOTY_KANE), _url(SKY_KNIGHT)], "BBC Sport / Sky Sports", "Harry Kane vào đề cử BBC Sports Personality và Heather Knight giải nghệ"),
            _slot("sentence", 9, [_url(GUA_KNICKS_TRUMP), _url(SKY_JALEN_HURTS)], "The Guardian / Sky Sports", "Knicks tặng nhẫn cho Donald Trump và Jalen Hurts hồi phục tích cực"),
            _slot("sentence", 10, [_url(SKY_MCDANIEL), _ddgs("Los Angeles Chargers NFL football")], "Sky Sports", "Los Angeles Chargers sa thải điều phối viên tấn công Mike McDaniel"),
            _slot("sentence", 11, [_url(VNE_QUANG_HUY), _url(TN_KEWELL_MOTO)], "VnExpress / Thanh Niên", "Xạ thủ Phạm Quang Huy sắp kết hôn và Harry Kewell đi xe máy ở Hà Nội"),
        ],
    },
]
