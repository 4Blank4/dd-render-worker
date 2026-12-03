# -*- coding: utf-8 -*-
"""
daily_03_12_data.py — Dữ liệu kịch bản & kế hoạch hình ảnh bản tin 16:9 ngày 03.12.2026
Tuân thủ quy chuẩn:
  - Mở đầu (00): Hiển thị Đường Hầm Thẻ 3D Coverflow (intro_mode='coverflow_3d', ngày lẻ)
    & Thoại Open-Loop Hook (22–28s, Zero-Spoiler)
  - 25 bản tin chính độc lập (01–25): 1 sự kiện / 1 vấn đề = 1 tin (Anti-Bundling), luân phiên Nam/Nữ
  - Mục 26 (CÁC TIN THỂ THAO KHÁC): 100% Giọng Nữ điểm nhanh các tin bên lề đáng chú ý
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


# ── URL ảnh báo chí sạch gốc 02.12 – 03.12.2026 (Việt Nam & Thế giới) ──

# 1. Thể Công - Viettel thua Persib Bandung 0-1 tại Cúp C2 châu Á
VNE_TCV_1 = "https://i1-thethao.vnecdn.net/2026/12/02/1796211683801e5cd23c60c470e69e-5378-9442-1796214067.jpg?w=1200&h=675&q=100&dpr=1&fit=crop&s=bqFWPJiAGA5H-cAJIFocew"
TT_TCV_1 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/2/minh-khang-1796214703914651630121-0-0-963-1840-crop-17962533022812044754063.jpeg"
TT_TCV_2 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/2/base64-17962145842751446960700.jpeg"
TT_TCV_3 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/2/base64-17962145842981208914776.jpeg"
TT_TCV_4 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/2/persib-1-17962150972401454088293.jpeg"

# 2. CLB Công an Hà Nội trước 2 lượt cuối bản lề Cúp C1 châu Á
TN_CAHN_KEY_1 = "https://images2.thanhnien.vn/528068263637045248/2026/12/2/92612354216822662702662733620037147464132530n-17962094022681536647982.jpeg"
TN_CAHN_HOPE_2 = "https://images2.thanhnien.vn/528068263637045248/2026/12/1/clb-cahn-1796125310575646326754.jpeg"
TN_CAHN_HOPE_3 = "https://images2.thanhnien.vn/528068263637045248/2026/12/1/clb-cahn-1-17961253105291147328475.jpeg"
TT_POLKING = "https://cdn2.tuoitre.vn/471584752817336320/2026/11/24/polking-17955325937271066401121-180-485-1219-2147-crop-17955328104571669048428.jpg"

# 3. Chủ tịch FIFA Infantino tiếp Chủ tịch VFF Trần Quốc Tuấn, khen Sỹ Bách & đề xuất học viện trẻ phía Nam
TN_FIFA_1 = "https://images2.thanhnien.vn/528068263637045248/2026/12/1/img9032-17961472092231971461911.jpeg"
DT_FIFA_2 = "https://cdnphoto.dantri.com.vn/X9NjteatTeCvt6nDDDBC7IV_eVM=/thumb_w/1020/2026/12/02/fifa1-1796213395935.jpg"
TN_FIFA_3 = "https://images2.thanhnien.vn/528068263637045248/2026/12/1/img9031-17961472833761809842512.jpeg"
DT_SYBACH = "https://cdnphoto.dantri.com.vn/EWzJGBTGh5CWOhN5z5hTY0ovn8w=/thumb_w/1020/2026/12/02/le-sy-bach-u17-viet-nam-0728-1-edited-1796213351143.jpg"
TT_PVF = "https://cdn2.tuoitre.vn/471584752817336320/2026/10/12/chu-tich-fifa-di-xem-san-pvf-1791780467430872249625.jpg"

# 4. FIFA & AFC đề xuất dời Asian Cup 2027 sang cuối năm, công bố lộ trình World Cup 2030
TN_ASIAN_1 = "https://images2.thanhnien.vn/528068263637045248/2026/12/2/vff-fifa-1-1796182943180958040231.jpeg"
TN_ASIAN_2 = "https://images2.thanhnien.vn/528068263637045248/2026/12/2/vff-fifa-3-1796182943191657997707.jpeg"
TN_ASIAN_3 = "https://images2.thanhnien.vn/528068263637045248/2026/12/2/vff-fifa-2-17961829431852116782873.png"

# 5. Đại hội Thể thao toàn quốc 2026: TP.HCM chạm mốc 150 HCV
TT_DH_1 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/2/le-tu-chinh-dien-kinh-dai-hoi-the-thao-toan-quoc-1-17961076838671758996413-103-0-1443-2560-crop-17962257642871582410881.jpg"
TT_DH_2 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/1/dien-kinh-dai-hoi-the-thao-toan-quoc-2026-1796136635606144576972.jpeg"
TN_DH_3 = "https://images2.thanhnien.vn/528068263637045248/2026/12/1/20a-online-1796139487953690293955.jpg"

# 6. Thủ môn U23 Việt Nam Hoa Xuân Tín đá tiền đạo ghi bàn đưa CAND vào bán kết Đại hội
TN_HXT_1 = "https://images2.thanhnien.vn/528068263637045248/2026/9/17/tnw-cao-van-binh-hoa-xuan-tin-u23-vn-tap-1709-dl2-1789650885393921993925.jpg"
TN_HXT_2 = "https://images2.thanhnien.vn/528068263637045248/2026/12/2/cand--17961918927991912538293.jpg"
TN_HXT_3 = "https://images2.thanhnien.vn/528068263637045248/2026/12/2/17961905482685124477814293182828512447781429318282814124269dcb06b742438a087d9a0b44f-17961918987231169548445.jpg"

# 7. Lý Hoàng Nam & Trịnh Linh Giang tái hợp đội Pickleball CAND
TT_LHN_TLG_1 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/2/linh-giang-17842642678831990342759-32-0-1079-2000-crop-17962030438961001882846.jpeg"
TT_LHN_TLG_2 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/2/base64-1796202999037236565375.jpeg"
DT_LHN_PICKLE = "https://cdnphoto.dantri.com.vn/jc-b7cOOVSg1A68nkr54e7T5Ah8=/2026/12/01/93435555246311750737825643398476150996910592n-194743-1796004802947-17960048034632017721124-edited-1796100890873.jpg"

# 8. Tỷ phú Shopee Forrest Li chi 39 triệu USD giúp bóng đá Singapore
TT_SHOPEE_1 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/2/29534-17962536429831473608797.png"
TT_SHOPEE_2 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/2/29534-17962536429831473608797-145-414-1268-2560-crop-17962536784122113071525.png"

# 9. Caudron tái xuất World Cup billiards Hurghada, chờ đụng độ Trần Quyết Chiến
TN_CAUDRON_1 = "https://images2.thanhnien.vn/528068263637045248/2026/12/2/wccr3-57-17962261731501929454664.jpeg"
VNA_CAUDRON_2 = "https://imagevietnam.vnanet.vn/MediaUpload/Org/2026/05/24/vna-potal-chiem-hong-thai-gianh-ngoi-a-quan-giai-billiards-carom-3-bang-world-cup-2026-878184624-22-15-50.jpg"
TN_TQC = "https://images2.thanhnien.vn/528068263637045248/2026/12/1/a75q1134-17961371118772090126355.jpeg"

# 10. Lịch đấu vòng 1/8 U17 World Cup 2026: U17 Ý vs U17 Bỉ
TN_U17_BE_VN = "https://images2.thanhnien.vn/528068263637045248/2026/11/20/u17-vietnam-u17-bi-6-1795186706939320601046.jpg"
TT_U17_BE = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/2/u17-viet-nam-va-bi-17953656965871251257981-14-0-671-1254-crop-1796197088273501443480.jpg"
DT_U17_CHN = "https://cdnphoto.dantri.com.vn/rs6G8n9Oy-kJ8DDiyPqnsZOb0Vk=/thumb_w/1020/2026/12/02/trung21-1796170719047-1796170719379462664618-1796193482176.jpg"

# 11. Man Utd thua Newcastle 1-2, Pochettino lập kỷ lục tệ nhất 105 năm
VNE_MU_1 = "https://i1-thethao.vnecdn.net/2026/12/03/man-utd-1796248230-7279-1796248316.jpg?w=1200&h=675&q=100&dpr=1&fit=crop&s=G6mu-kZa4Fc7wrUTeG201Q"
VNE_MU_2 = "https://i1-thethao.vnecdn.net/2026/12/03/man-utd-1796248310-5546-1796248315.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=0gEP63ZHAb08UHG0le-tsw"
SKY_NEW_MU = "https://e0.365dm.com/26/12/1600x900/skysports-harvey-barnes-newcastle-united_7422715.jpg?20261202210711&outputformat=webp"
SKY_POCH_MU = "https://e0.365dm.com/26/12/1600x900/skysports-pochettino-manchester-united_7422990.jpg?20261202233252&outputformat=webp"
DT_MU_1 = "https://cdnphoto.dantri.com.vn/_DomTdsfzc8j4LeW3Qn5Mqn3EzI=/thumb_w/1020/2026/12/03/man-utd-2-1796253732466.jpg"
DT_MU_2 = "https://cdnphoto.dantri.com.vn/3pPZr03i6HmoN8WrkcVCQckXRyQ=/thumb_w/1020/2026/12/03/man-utd-1-1796253754541.jpg"

# 12. Chelsea thắng ngược Crystal Palace 2-1 phút bù giờ
SKY_CHE_1 = "https://e0.365dm.com/26/12/1600x900/skysports-chelsea-estevao_7422954.jpg?20261202225443&outputformat=webp"
VNE_CHE_1 = "https://i1-thethao.vnecdn.net/2026/12/03/chelseacelebrateestevaogoalvsc-8006-4293-1796249200.jpg?w=1200&h=675&q=100&dpr=1&fit=crop&s=8OQxXur4AWjXfldGVdDh3Q"
VNE_CHE_2 = "https://i1-thethao.vnecdn.net/2026/12/03/chelsea-celebrate-estevao-goal-2518-5203-1796249200.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=XgKHuHacY5o_udNRz-2uqA"
VNE_CHE_3 = "https://i1-thethao.vnecdn.net/2026/12/03/ap26336767974517-1796249641-60-7929-7300-1796257538.webp?w=1020&h=0&q=100&dpr=1&fit=crop&s=C5xMPtyieyXCtaEDVzPyTQ"
DT_CHE_1 = "https://cdnphoto.dantri.com.vn/MgiiI0MYLSq56WdK1NhAdM9WYf8=/thumb_w/1020/2026/12/03/chelsea-1796251429354.jpg"
DT_CHE_2 = "https://cdnphoto.dantri.com.vn/QNdUC9QlEtmtK5Jwq9T9QWKKKKg=/thumb_w/1020/2026/12/03/chelsea-2-1796251605294.jpg"

# 13. Liverpool 2-1 Sunderland (Barcola phút 90+5)
SKY_LIV_1 = "https://e0.365dm.com/26/12/1600x900/skysports-bradley-barcola-premier-league_7422760.jpg?20261202213211&outputformat=webp"
BBC_LIV_1 = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/29ac/live/4c6396e0-ee9c-11f1-84ef-d165e8353ef2.jpg"
VNE_LIV_1 = "https://i1-thethao.vnecdn.net/2026/12/03/ap26336775431106-1796250760-3121-1796250830.jpg?w=1200&h=675&q=100&dpr=1&fit=crop&s=-Jd1174FEpeuGUBAmFw7fg"
VNE_LIV_2 = "https://i1-thethao.vnecdn.net/2026/12/03/ap26336711062566-1796250960-3451-1796250964.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=STkDDXupZPKN9dbhlOSwPA"
DT_LIV_1 = "https://cdnphoto.dantri.com.vn/HbaUM2jEOI69TGLdMWLp-o8cq1s=/thumb_w/1020/2026/12/03/liverpool-1-1796250966353.jpg"
DT_LIV_2 = "https://cdnphoto.dantri.com.vn/XGQhnwtmJ0agW3JzVBERa8hPv3M=/thumb_w/1020/2026/12/03/liverpool-2-1796251303197.jpg"

# 14. Arsenal hòa Brentford 1-1 phút 88
BBC_ARS_1 = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/87c6/live/7d2ec2a0-eeaf-11f1-9f44-c7b69f08ca82.jpg"
VNE_ARS_1 = "https://i1-thethao.vnecdn.net/2026/12/03/eze-jpg-1796253772-7735-1796253775.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=j3sV8crEIMZDx61Hw51aIw"
VNE_ARS_2 = "https://i1-thethao.vnecdn.net/2026/12/03/saliba-7938-1796253775.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=XOtPvNBDM_yMDt7_-pDceA"
DT_ARS_1 = "https://cdnphoto.dantri.com.vn/ss6NmjrqbIt70w6t6mZiLF48_7k=/thumb_w/1020/2026/12/03/arsenal-1-1796252795167.jpg"

# 15. Man City thắng Leeds 2-0, Haaland 178 bàn
SKY_MC_1 = "https://e0.365dm.com/26/12/1600x900/skysports-erling-haaland-man-city_7422648.jpg?20261202202234&outputformat=webp"
BBC_MC_1 = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/0769/live/be861350-ee9d-11f1-84ef-d165e8353ef2.jpg"
VNE_MC_1 = "https://i1-thethao.vnecdn.net/2026/12/03/ap26336729157011-1796252171-7123-1796252182.jpg?w=1200&h=675&q=100&dpr=1&fit=crop&s=hPWVBafFtEDsZZqAwTLgTA"
VNE_MC_2 = "https://i1-thethao.vnecdn.net/2026/12/03/ap26336724513928-1796252177-5891-1796252182.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=F8RKrAu3zZQCFoN1lqMd2g"
DT_MC_1 = "https://cdnphoto.dantri.com.vn/DI-GlM1-v1nIyGsx4dm95g5AtUA=/thumb_w/1020/2026/12/03/man-city-1796252328706.jpg"

# 16. Aston Villa 2-1 Everton (Brian Madjo 54s)
SKY_VILLA_1 = "https://e0.365dm.com/26/12/1600x900/skysports-brian-madjo-aston-villa_7422854.jpg?20261202221315&outputformat=webp"
SKY_VILLA_2 = "https://e0.365dm.com/26/12/1600x900/skysports-joao-gomes-aston-villa_7422792.jpg?20261202214505"
SKY_VILLA_3 = "https://e0.365dm.com/26/12/1600x900/skysports-jake-o-brien-everton_7422661.jpg?20261202202902"

# 17. Barcelona 2-1 Atletico Madrid
DT_BARCA_1 = "https://cdnphoto.dantri.com.vn/kb0VNT61AlEVsW8_mAmhnx9CVoE=/thumb_w/1020/2026/12/03/barca-cropped-1796253051689.jpg"
UEFA_BARCA_2 = "https://editorial.uefa.com/resources/02a4-2063ce823c9e-aec0323e128e-1000/atletico_de_madrid_v_fc_barcelona_-_uefa_champions_league_2025_26_quarter-final_second_leg.jpeg"
BV_BARCA_3 = "https://media.bolavip.com/wp-content/uploads/sites/10/2026/12/02172807/Lamine-Yamal-celebrating-2-1200x740.webp"

# 18. Real Madrid 4-0 Real Sociedad & phát biểu Mourinho về Bellingham
VNE_REAL_1 = "https://i1-thethao.vnecdn.net/2026/12/03/guler-1796253046-6260-1796253487.jpg?w=1200&h=675&q=100&dpr=1&fit=crop&s=iqEW6hlYYgjqNHmQZ3K1IA"
VNE_REAL_2 = "https://i1-thethao.vnecdn.net/2026/12/03/Guler-2378-1796253487.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=devBEhhGX78WmK7Lsweq0w"
VNE_REAL_3 = "https://i1-thethao.vnecdn.net/2026/12/03/Vinicius-6441-1796253727.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=hQZ8X92TwT4U9FQTpW4LKA"
BBC_MOURINHO = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/4a2e/live/6ca5f120-ee68-11f1-96aa-933bdc599977.jpg"

# 19. Al Nassr đề nghị hợp đồng 3 năm với con trai Ronaldo
VNE_CR7JR_1 = "https://i1-thethao.vnecdn.net/2026/12/02/ronaldo-jpeg-1796194970-8321-1796195103.jpg?w=1200&h=675&q=100&dpr=1&fit=crop&s=JF918Re6-RL_PBXnIgiMaA"
DT_CR7JR_2 = "https://cdnphoto.dantri.com.vn/1Rk2Hps0c5puJeXZ6QsvMwZS2B4=/thumb_w/1020/2026/12/02/9274752711474338511568929496976655694913466n-1796174394342-1796174394925695672650-1796217695950.jpeg"
VNE_CR7JR_3 = "https://i1-thethao.vnecdn.net/2026/12/02/ronaldo-jpeg-1796195095-1758-1796195103.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=mPUwPsHZDnBbF5_332f4dQ"

# 20. BWF & làn sóng tẩy chay Thomas/Uber Cup 2028
TT_BWF_1 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/2/lee-chong-wei-1-1796214439398102006556.jpg"
TT_BWF_2 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/2/an-se-young-china-2-1780133431134922680924-10-0-523-980-crop-17962145078971002246756.jpg"
TT_BWF_3 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/2/wj2ub5t4fj3h9grx9ic-zkelfmnllz8s-cip0riilwextk4ltismpfz0s29cwnfvvue2uc8kyor8fofpigfqy1q-athf6fnv1sggi5j6e5j-p6rhk4u-zrjqejloxhdz6ysameihbxcfnv-17962147461811225443137.jpg"

# 21. Max Verstappen dự Daytona 24 Hours 2027
F1_MAX_1 = "https://cdn-1.motorsport.com/images/amp/6zoD4Pl0/s1000/max-verstappen-red-bull-racing.webp"
F1_MAX_2 = "https://media.formula1.com/image/upload/c_lfill,w_3392/q_auto/v1740000001/fom-website/2026/Miscellaneous/GettyImages-2275802061.webp"
F1_MAX_3 = "https://cdn-8.motorsport.com/images/amp/6D1AL3G0/s1000/max-verstappen-red-bull-racing.jpg"

# 22. Giải Bơi ngắn Thế giới Bắc Kinh phá 12 kỷ lục thế giới
SWIM_CURZAN = "https://swimswam.com/wp-content/uploads/2026/10/Claire-Curzan-By-Jack-Spitser-DSC00793-1-1536x1024.jpg"
FINA_BEIJING = "https://resources.fina.org/photo-resources/2026/12/02/37dadb7f-b000-4b06-b86b-f4397cb0ab4d/Women_s-100m-Backstroke-_-Finals-_-Day-2-_-World-Aquatics-Swimming-Championships-25m-2026-_-Beijing_Medium-Res-Image_m197271.jpg?width=830"
YIMG_PALLISTER = "https://s.yimg.com/lo/mysterio/api/26afec3dea2e4d2eaee8290837d8940c4e9ec272d64e481cbb72b0ce10cf66d0/lightyear_networkapi/resizefill_w1200;quality_80;format_webp/https://d29szjachogqwa.cloudfront.net/images/user-uploaded/lani-pallister-world-record_8450.jpg"

# 23. Giải Vô địch Cờ vua Thế giới 2026: Gukesh hòa Sindarov ván 7
CHESS_MSN = "https://img-s-msn-com.akamaized.net/tenant/amp/entityid/AA2ixVP6.img?w=4206&h=2804&m=4&q=80"
CHESS_GN = "https://media.assettype.com/gulfnews/2026-11-23/ma1ard9i/newsml_afp_com_20261122T145105Z_doc_d8ar9kh.jpeg?w=1200&ar=40:21&auto=format,compress&ogImage=true&mode=crop&enlarge=true&overlay=false&overlay_position=bottom&overlay_width=100"

# 24. Boxing: Ryan Garcia vs Teófimo López chốt lịch 6/2/2027
BOX_GARCIA_1 = "https://cdn-img.boxingnewsonline.net/uploads/content/1795631128301151587/Ryan-Garcia-and-Teofimo-Lopez.jpg"
BOX_GARCIA_2 = "https://cdn-img.secondsout.com/uploads/content/1794497060747370344/Teofimo-Lopez-and-Ryan-Garcia.jpg"

# 25. MMA: Mirko Cro Cop tái xuất tuổi 52 ở FNC 37
BBC_CROCOP_1 = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/5126/live/457a0ae0-ee4b-11f1-af40-b749afbbc855.jpg"
GMS_CROCOP_2 = "https://static0.givemesportimages.com/wordpress/wp-content/uploads/2022/07/Mirko-Cro-Cop-PRIDE-FC.jpg"
LKM_CROCOP_3 = "https://cdn.lowkickmma.com/2025/03/mirko-cro-cop-23.jpg"

# 26. Mục Tin Khác
TT_PUBG_STREAM = "https://cdn2.tuoitre.vn/471584752817336320/2026/10/31/news-pv120261030ae777460d9b8456cbd69c317ff228507p1-17934422684601302662738.png"
TN_DUATHLON = "https://images2.thanhnien.vn/528068263637045248/2026/12/2/edit-9381525781143457661626260566368320171706866n-1796184994430233536438.jpeg"
TN_DUATHLON_2 = "https://images2.thanhnien.vn/528068263637045248/2026/12/2/edit-93213488311434576916262571219376386154286555n-1796185068091336097734.jpeg"
TT_HANGNHAT_BEC = "https://cdn2.tuoitre.vn/471584752817336320/2026/10/18/17923271611274284159376153925538g4286850439376625323c602e37d9f05542b9ad57f5bcbf65570-1792335828643144873151.jpg"
TT_HANGNHAT_RED = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/2/binh-minh-sai-gon-ao-xanh-va-thep-can-tho-17962335141751208082470.jpg"
SKY_HULL_FOREST = "https://e0.365dm.com/26/12/1600x900/skysports-oli-mcburnie-hull-city_7422704.jpg?20261202205136&outputformat=webp"
TNT_OSULLIVAN = "https://imgresizer.tntsports.io/unsafe/2560x1440/filters:format(jpeg)/origin-imgresizer.tntsports.io/2026/12/02/image-024633f7-22ca-498a-803d-df496a4e8ad9-85-2560-1440.jpeg"
BBC_OSULLIVAN = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/762b/live/a3708910-eea2-11f1-99e5-ed5e82b27a6a.png"
NBA_RAJAKOVIC = "https://www.hiptoro.com/wp-content/uploads/2024/01/Raptors-Head-Coach-Darko-Rajakovic-Leading-a-New-Era-of-Rebuilding-and-Development-in-Toronto2.jpeg"
BOX_PARKER = "https://static.independent.co.uk/2025/11/14/10/01/SEI271831359.jpeg?width=1200&height=800&crop=1200:800"
TT_MALAY_ESPORT = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/2/zahid-game-1796194440078264816415.jpg"
BBC_CELTIC = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/2776/live/696b2e50-eeb1-11f1-b6db-b10e6944dbb6.jpg"
BBC_JACKMAN = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/02f7/live/747fb620-3fd7-11ef-a353-59fe49dd12b2.jpg"


# ── INTRO PHƯƠNG ÁN 3 (COVERFLOW 3D + OPEN-LOOP HOOK ZERO-SPOILER) ──
INTRO_DATA: Dict[str, Any] = {
    "id": 0,
    "art_id": "intro_00",
    "group": "TÂM ĐIỂM THỂ THAO 03.12.2026",
    "title": "",
    "hide_title": True,
    "intro_mode": "coverflow_3d",
    "open_loop": True,
    "summary": (
        "Bóng đá Anh và Tây Ban Nha vừa trải qua một đêm bùng nổ cảm xúc đến tận những giây bù giờ cuối cùng. "
        "Tại sân cỏ Ngoại hạng Anh, một ông lớn tiếp tục lún sâu vào vũng lầy khủng hoảng, trong khi hai kịch bản lội ngược dòng nghẹt thở làm đảo lộn cuộc đua đầu bảng lẫn nhóm cuối. "
        "Ở đấu trường châu Á, các đại diện Việt Nam nhận tin kém vui, còn làng cầu lông thế giới đối mặt nguy cơ tẩy chay giải đồng đội danh giá. "
        "Chuyện gì đã thực sự diễn ra, mời quý vị cùng đi ngay vào từng diễn biến chi tiết."
    ),
    "source": "Thanh Niên / VnExpress / Tuổi Trẻ / Dân Trí / BBC Sport / Sky Sports / The Guardian",
    "news_source": "VIỆT NAM & THẾ GIỚI",
    "credit": "ĐIỂM ĐỌC TỔNG HỢP",
    "hide_date_chip": False,
    "post_pause_sec": 0.75,
    "voice_preset": "mixed",
    "voice_segments": [
        {
            "voice_preset": "secondary",
            "text": "Bóng đá Anh và Tây Ban Nha vừa trải qua một đêm bùng nổ cảm xúc đến tận những giây bù giờ cuối cùng.",
        },
        {
            "voice_preset": "primary",
            "text": "Tại sân cỏ Ngoại hạng Anh, một ông lớn tiếp tục lún sâu vào vũng lầy khủng hoảng, trong khi hai kịch bản lội ngược dòng nghẹt thở làm đảo lộn cuộc đua đầu bảng lẫn nhóm cuối.",
        },
        {
            "voice_preset": "secondary",
            "text": "Ở đấu trường châu Á, các đại diện Việt Nam nhận tin kém vui, còn làng cầu lông thế giới đối mặt nguy cơ tẩy chay giải đồng đội danh giá.",
        },
        {
            "voice_preset": "primary",
            "text": "Chuyện gì đã thực sự diễn ra, mời quý vị cùng đi ngay vào từng diễn biến chi tiết.",
            "pre_pause_sec": 0.35,
            "is_bridge": True,
        },
    ],
    "stat_badges": {
        "1": {"label": "BẢN TIN NGÀY 03.12", "value": "ĐÊM ĐẠI CHIẾN BÙNG NỔ"},
        "2": {"label": "NGOẠI HẠNG ANH & LA LIGA", "value": "KHỦNG HOẢNG KÉO DÀI • NGƯỢC DÒNG PHÚT BÙ"},
        "3": {"label": "VIỆT NAM & ĐA MÔN", "value": "THỬ THÁCH CHÂU Á • DẬY SÓNG CẦU LÔNG"},
    },
    "slots": [
        _slot("sentence", 1, [_url(SKY_CHE_1)], "SKY SPORTS", "Đêm Ngoại hạng Anh rạng sáng 3 tháng 12 bùng nổ tới phút bù giờ"),
        _slot("sentence", 2, [_url(SKY_POCH_MU)], "SKY SPORTS", "Huấn luyện viên Mauricio Pochettino chịu áp lực nặng nề tại Manchester United"),
        _slot("sentence", 2, [_url(SKY_LIV_1)], "SKY SPORTS", "Kịch bản nghẹt thở phút bù giờ làm xoay chuyển cục diện bảng xếp hạng"),
        _slot("sentence", 3, [_url(VNE_TCV_1)], "VNEXPRESS", "Các đại diện Việt Nam đối mặt thử thách lớn tại đấu trường châu Á"),
        _slot("sentence", 3, [_url(TT_BWF_1)], "TUỔI TRẺ", "Làng cầu lông thế giới dậy sóng trước cải tổ mới của BWF"),
    ],
}


NEWS_SPECS: List[Dict[str, Any]] = [
    # 01 (Nam — THỂ CÔNG - VIETTEL THUA PERSIB BANDUNG 0-1, MẠCH 14 TRẬN TỆ NHẤT LỊCH SỬ)
    {
        "id": 1,
        "art_id": "art_01",
        "group": "AFC CHAMPIONS LEAGUE TWO",
        "title": "Thể Công - Viettel thua Persib Bandung 0-1, nối dài mạch 14 trận không thắng",
        "summary": (
            "Thể Công - Viettel khép lại chiến dịch vòng bảng AFC Champions League Two tối 2 tháng 12, bằng thất bại 0-1 trước Persib Bandung trên sân Hàng Đẫy. "
            "Dù đẩy cao đội hình và tung ra 20 cú dứt điểm với 9 lần trúng đích, đội bóng áo lính vẫn phung phí cơ hội và thủng lưới từ pha đánh đầu của Uilliam Barros ở phút 30. "
            "Nếu không có ít nhất ba pha cản phá xuất sắc của thủ môn Việt kiều Caruso Minh Khang, đại diện V-League đã phải nhận cách biệt đậm hơn. "
            "Trận thua khiến Thể Công - Viettel rời giải châu Á với chỉ 2 điểm sau 6 lượt trận, đồng thời nối dài chuỗi 14 trận không thắng tệ nhất lịch sử câu lạc bộ."
        ),
        "source": "VnExpress / Tuổi Trẻ / Dân Trí",
        "news_source": "VNEXPRESS / TUỔI TRẺ",
        "credit": "VNEXPRESS / TUỔI TRẺ",
        "stat_badges": {
            "1": {"label": "CÚP C2 CHÂU Á", "value": "THỂ CÔNG 0-1 PERSIB", "sub": "Uilliam Barros ghi bàn duy nhất ở phút 30"},
            "4": {"label": "CHUỖI KẾT QUẢ", "value": "14 TRẬN KHÔNG THẮNG", "sub": "Rời bảng E với 2 điểm, không thắng trận nào"},
        },
        "slots": [
            _slot("title", 0, [_url(VNE_TCV_1)], "VNEXPRESS", "Thể Công - Viettel nhận thất bại 0-1 trước Persib Bandung trên sân Hàng Đẫy"),
            _slot("title", 0, [_url(TT_TCV_1)], "TUỔI TRẺ", "Thủ môn Caruso Minh Khang thi đấu nỗ lực nhưng không thể cứu đội nhà"),
            _slot("sentence", 1, [_url(TT_TCV_2)], "TUỔI TRẺ", "Đội bóng áo lính khép lại vòng bảng Cúp C2 châu Á với trắng tay chiến thắng"),
            _slot("sentence", 2, [_url(TT_TCV_4)], "TUỔI TRẺ / PERSIB", "Tiền đạo Uilliam Barros đánh đầu ghi bàn mở tỷ số cho đội bóng Indonesia"),
            _slot("sentence", 3, [_url(TT_TCV_1)], "TUỔI TRẺ", "Thủ thành Caruso Minh Khang có nhiều pha cứu thua xuất sắc trong trận đấu"),
            _slot("sentence", 4, [_url(TT_TCV_3)], "TUỔI TRẺ", "Chuỗi 14 trận không thắng liên tiếp đặt Thể Công - Viettel vào áp lực lớn"),
        ],
    },

    # 02 (Nữ — CLB CÔNG AN HÀ NỘI VÀO THẾ BUỘC THẮNG 2 LƯỢT CUỐI CÚP C1 CHÂU Á)
    {
        "id": 2,
        "art_id": "art_02",
        "group": "AFC CHAMPIONS LEAGUE ELITE",
        "title": "CLB Công an Hà Nội vào thế buộc thắng hai trận cuối để dự vòng 1/8 châu Á",
        "summary": (
            "Cục diện bảng A khu vực Đông Á tại AFC Champions League Elite, vừa trở nên khắc nghiệt hơn với câu lạc bộ Công an Hà Nội sau lượt trận tối 2 tháng 12. "
            "Chiến thắng bất ngờ của Jeonbuk Hyundai Motors trước Gamba Osaka giúp đội bóng Hàn Quốc cán mốc 10 điểm, đẩy ngưỡng điểm an toàn vào Top 8 lên cao hơn dự tính. "
            "Đang xếp thứ 11 với 7 điểm và hiệu số âm 6, thầy trò huấn luyện viên Mano Polking buộc phải thắng cả Bắc Kinh Quốc An lẫn Johor Darul Ta'zim ở hai lượt cuối tháng 2 năm 2027. "
            "Nếu không thể lọt vào vòng 16 đội, bóng đá Việt Nam sẽ mất luôn suất dự vòng play-off giải đấu danh giá nhất châu lục mùa 2028-2029."
        ),
        "source": "Thanh Niên / Tuổi Trẻ",
        "news_source": "THANH NIÊN / TUỔI TRẺ",
        "credit": "THANH NIÊN / TUỔI TRẺ",
        "stat_badges": {
            "3": {"label": "MỤC TIÊU TỐI THƯỢNG", "value": "PHẢI THẮNG CẢ 2 TRẬN", "sub": "Gặp Bắc Kinh Quốc An (9/2) & JDT (16/2/2027)"},
        },
        "slots": [
            _slot("title", 0, [_url(TN_CAHN_KEY_1)], "THANH NIÊN", "Câu lạc bộ Công an Hà Nội đối diện thử thách sinh tử tại AFC Champions League Elite"),
            _slot("title", 0, [_url(TT_POLKING)], "TUỔI TRẺ", "Huấn luyện viên Mano Polking cần toàn thắng hai lượt cuối để nuôi hy vọng đi tiếp"),
            _slot("sentence", 1, [_url(TN_CAHN_HOPE_2)], "THANH NIÊN", "Cục diện nhóm cạnh tranh Top 8 khu vực Đông Á ngày càng gay cấn"),
            _slot("sentence", 2, [_url(TN_CAHN_HOPE_3)], "THANH NIÊN", "Jeonbuk Hyundai Motors vươn lên mốc 10 điểm khiến cửa đi tiếp thu hẹp"),
            _slot("sentence", 3, [_url(TT_POLKING)], "TUỔI TRẺ", "Công an Hà Nội cần 6 điểm tuyệt đối trước Bắc Kinh Quốc An và JDT"),
            _slot("sentence", 4, [_url(TN_CAHN_KEY_1)], "THANH NIÊN", "Thành tích của CAHN ảnh hưởng trực tiếp tới suất dự giải châu Á của Việt Nam"),
        ],
    },

    # 03 (Nam — CHỦ TỊCH FIFA INFANTINO KHEN SỸ BÁCH & HỖ TRỢ HỌC VIỆN TRẺ PHÍA NAM)
    {
        "id": 3,
        "art_id": "art_03",
        "group": "BÓNG ĐÁ VIỆT NAM",
        "title": "Chủ tịch FIFA khen siêu phẩm của Sỹ Bách và đồng ý nghiên cứu đầu tư học viện trẻ",
        "summary": (
            "Tại trụ sở FIFA ở Zurich, Thụy Sĩ, Chủ tịch Gianni Infantino vừa tiếp đón chính thức Chủ tịch VFF Trần Quốc Tuấn, bên lề cuộc họp Ủy ban Thi đấu FIFA. "
            "Người đứng đầu bóng đá thế giới bày tỏ ấn tượng mạnh với sự tiến bộ của các đội trẻ Việt Nam, đặc biệt khen ngợi siêu phẩm ghi bàn của tiền đạo trẻ Sỹ Bách vào lưới U17 Bỉ tại World Cup. "
            "Chủ tịch Infantino đồng thời đánh giá cao cơ sở vật chất của trung tâm đào tạo PVF sau chuyến thăm Hà Nội, tin tưởng bóng đá Việt Nam đủ tiềm năng đăng cai các giải quốc tế lớn. "
            "Đáng chú ý, FIFA đã đồng ý nghiên cứu đề xuất hỗ trợ đầu tư cho Việt Nam một học viện bóng đá trẻ hiện đại tại khu vực phía Nam."
        ),
        "source": "Thanh Niên / Tuổi Trẻ / Dân Trí",
        "news_source": "THANH NIÊN / TUỔI TRẺ",
        "credit": "THANH NIÊN / VFF",
        "stat_badges": {
            "2": {"label": "DẤU ẤN U17 WORLD CUP", "value": "KHEN NGỢI LÊ SỸ BÁCH", "sub": "Siêu phẩm ấn tượng vào lưới á quân châu Âu U17 Bỉ"},
            "4": {"label": "TIN VUI HẠ TẦNG", "value": "HỌC VIỆN TRẺ PHÍA NAM", "sub": "FIFA đồng ý nghiên cứu hỗ trợ đầu tư mới"},
        },
        "slots": [
            _slot("title", 0, [_url(TN_FIFA_1)], "THANH NIÊN / VFF", "Chủ tịch FIFA Gianni Infantino tiếp đón Chủ tịch VFF Trần Quốc Tuấn tại Thụy Sĩ"),
            _slot("title", 0, [_url(DT_SYBACH)], "DÂN TRÍ", "Chủ tịch FIFA đánh giá rất cao siêu phẩm của Lê Sỹ Bách tại U17 World Cup"),
            _slot("sentence", 1, [_url(DT_FIFA_2)], "DÂN TRÍ / VFF", "Cuộc gặp gỡ song phương tăng cường hợp tác chiến lược giữa FIFA và VFF"),
            _slot("sentence", 2, [_url(DT_SYBACH)], "DÂN TRÍ", "Bàn thắng vào lưới U17 Bỉ của Sỹ Bách để lại ấn tượng mạnh với lãnh đạo FIFA"),
            _slot("sentence", 3, [_url(TT_PVF)], "TUỔI TRẺ", "Ông Infantino ghi nhận chất lượng sân vận động và trung tâm đào tạo trẻ PVF"),
            _slot("sentence", 4, [_url(TN_FIFA_3)], "THANH NIÊN / VFF", "FIFA đồng ý nghiên cứu đầu tư học viện bóng đá trẻ ở phía Nam Việt Nam"),
        ],
    },

    # 04 (Nữ — FIFA VÀ AFC ĐỀ XUẤT DỜI ASIAN CUP 2027 SANG CUỐI NĂM)
    {
        "id": 4,
        "art_id": "art_04",
        "group": "BÓNG ĐÁ CHÂU Á & THẾ GIỚI",
        "title": "FIFA và AFC đề xuất dời Asian Cup 2027 sang cuối năm, tác động tới tuyển Việt Nam",
        "summary": (
            "Trong cuộc họp Ủy ban Thi đấu cấp đội tuyển quốc gia của FIFA ngày 1 tháng 12, phương án điều chỉnh lịch tổ chức Asian Cup 2027 tại Ả Rập Xê Út đã chính thức được đưa ra bàn thảo. "
            "Theo đề xuất từ Liên đoàn Bóng đá châu Á, giải đấu lớn nhất châu lục dự kiến lùi sang giai đoạn từ ngày 23 tháng 12 năm 2027 đến 21 tháng 1 năm 2028. "
            "Nếu được Hội đồng FIFA thông qua trong tháng 12 năm nay, lịch trình mới sẽ chồng chéo trực tiếp với vòng chung kết U23 châu Á 2028, buộc tuyển Việt Nam và V-League phải tính lại toàn bộ kế hoạch chuẩn bị. "
            "Cùng ngày, FIFA cũng chốt lộ trình World Cup 2030 kỷ niệm 100 năm tại sáu quốc gia trên hai châu lục, với trận chung kết dự kiến diễn ra ngày 21 tháng 7 năm 2030."
        ),
        "source": "Thanh Niên / Báo Tin Tức",
        "news_source": "THANH NIÊN",
        "credit": "THANH NIÊN / FIFA",
        "stat_badges": {
            "2": {"label": "LỊCH DỰ KIẾN MỚI", "value": "23/12/2027 – 21/01/2028", "sub": "Chờ Hội đồng FIFA phê duyệt trong tháng 12/2026"},
            "4": {"label": "WORLD CUP 2030", "value": "6 QUỐC GIA • 2 CHÂU LỤC", "sub": "Chung kết ấn định ngày 21/07/2030"},
        },
        "slots": [
            _slot("title", 0, [_url(TN_ASIAN_1)], "THANH NIÊN / FIFA", "Cuộc họp Ủy ban Thi đấu FIFA xem xét điều chỉnh lịch thi đấu Asian Cup 2027"),
            _slot("title", 0, [_url(TN_ASIAN_2)], "THANH NIÊN / FIFA", "Chủ tịch VFF Trần Quốc Tuấn tham dự phiên họp quan trọng tại trụ sở FIFA"),
            _slot("sentence", 1, [_url(TN_ASIAN_3)], "THANH NIÊN / FIFA", "Phương án dời lịch Asian Cup 2027 tác động lớn tới chu kỳ đội tuyển quốc gia"),
            _slot("sentence", 2, [_url(TN_ASIAN_1)], "THANH NIÊN / FIFA", "Giải đấu dự kiến kéo dài từ cuối tháng 12 năm 2027 sang tháng 1 năm 2028"),
            _slot("sentence", 3, [_url(TN_ASIAN_2)], "THANH NIÊN / FIFA", "Đội tuyển Việt Nam cần điều chỉnh kế hoạch nhân sự do trùng lịch U23 châu Á"),
            _slot("sentence", 4, [_url(TN_ASIAN_3)], "THANH NIÊN / FIFA", "FIFA đồng thời hoàn thiện thể thức và lịch trình cho kỳ World Cup 2030"),
        ],
    },

    # 05 (Nam — ĐẠI HỘI TDTT TOÀN QUỐC 2026: ĐOÀN TP.HCM CHẠM MỐC 150 HCV)
    {
        "id": 5,
        "art_id": "art_05",
        "group": "ĐẠI HỘI THỂ THAO TOÀN QUỐC 2026",
        "title": "Đoàn TP.HCM chạm mốc 150 huy chương vàng, xây chắc ngôi đầu Đại hội",
        "summary": (
            "Bảng tổng sắp huy chương Đại hội Thể thao toàn quốc lần thứ 10, tính đến tối 2 tháng 12 tiếp tục chứng kiến ưu thế áp đảo của đoàn chủ nhà TP.HCM. "
            "Với tổng cộng 418 huy chương các loại, bao gồm 150 huy chương vàng, 112 huy chương bạc và 156 huy chương đồng, TP.HCM đã nới rộng cách biệt lên thành 30 huy chương vàng so với đội nhì bảng Hà Nội. "
            "Đoàn Quân Đội xếp thứ ba với 62 huy chương vàng, trong khi cuộc cạnh tranh vị trí thứ tư diễn ra cực kỳ sát sao, giữa Công an Nhân dân với 44 vàng và Hải Phòng với 43 vàng. "
            "Đại hội năm nay quy tụ 36 đoàn tranh tài ở 48 môn thể thao với khoảng 16000 cán bộ, huấn luyện viên và vận động viên trước khi khép lại vào ngày 12 tháng 12."
        ),
        "source": "Tuổi Trẻ",
        "news_source": "TUỔI TRẺ",
        "credit": "TUỔI TRẺ",
        "stat_badges": {
            "2": {"label": "DẪN ĐẦU TOÀN ĐOÀN", "value": "TP.HCM: 150 HCV", "sub": "Tổng 418 huy chương • Hà Nội thứ 2 (120 HCV)"},
            "3": {"label": "BÁM ĐUỔI TOP 5", "value": "CAND 44 HCV • HẢI PHÒNG 43", "sub": "Quân Đội đứng thứ 3 với 62 HCV"},
        },
        "slots": [
            _slot("title", 0, [_url(TT_DH_1)], "TUỔI TRẺ", "Đoàn thể thao TP.HCM vượt mốc 150 huy chương vàng tại Đại hội 2026"),
            _slot("title", 0, [_url(TT_DH_2)], "TUỔI TRẺ", "Các vận động viên thi đấu bùng nổ trên nhiều đấu trường tại TP.HCM"),
            _slot("sentence", 1, [_url(TN_DH_3)], "THANH NIÊN", "Đoàn chủ nhà khẳng định sức mạnh đồng đều ở các môn trọng điểm"),
            _slot("sentence", 2, [_url(TT_DH_1)], "TUỔI TRẺ", "TP.HCM tạo khoảng cách an toàn 30 huy chương vàng trước Hà Nội"),
            _slot("sentence", 3, [_url(TT_DH_2)], "TUỔI TRẺ", "Cuộc đua giữa đoàn Công an Nhân dân và Hải Phòng diễn ra quyết liệt"),
            _slot("sentence", 4, [_url(TN_DH_3)], "THANH NIÊN", "Đại hội lần thứ 10 là kỳ tranh tài lớn nhất bốn năm một lần của thể thao Việt Nam"),
        ],
    },

    # 06 (Nữ — THỦ MÔN U23 HOA XUÂN TÍN ĐÁ TIỀN ĐẠO GHI BÀN ĐƯA CAND VÀO BÁN KẾT)
    {
        "id": 6,
        "art_id": "art_06",
        "group": "ĐẠI HỘI THỂ THAO TOÀN QUỐC 2026",
        "title": "Thủ môn U23 Việt Nam Hoa Xuân Tín vào sân đá tiền đạo, ghi bàn đưa CAND vào bán kết",
        "summary": (
            "Một câu chuyện đặc biệt vừa diễn ra ở môn bóng đá nam Đại hội Thể thao toàn quốc 2026, khi thủ môn U23 Việt Nam Hoa Xuân Tín ghi bàn ấn định chiến thắng 2-0 cho Công an Nhân dân trước An Giang. "
            "Do đội nhà thiếu hụt nhân sự trên hàng công, thủ thành 18 tuổi sở hữu chiều cao 1 mét 87 được tung vào đá tiền đạo, rồi tỏa sáng bằng cú sút chìm hiểm hóc. "
            "Chàng trai sinh năm 2008 chia sẻ anh vui đến mức mất ngủ, vì lần đầu tiên trong đời biết cảm giác ghi bàn sau bảy năm chỉ quen cản phá kể từ năm 11 tuổi. "
            "Thắng lợi quý giá đưa Công an Nhân dân vào trận bán kết chạm trán đội Hà Nội lúc 17 giờ 45 ngày 4 tháng 12."
        ),
        "source": "Thanh Niên",
        "news_source": "THANH NIÊN",
        "credit": "THANH NIÊN",
        "stat_badges": {
            "2": {"label": "KHOẢNH KHẮC ĐỘC LẠ", "value": "THỦ MÔN GHI BÀN", "sub": "Hoa Xuân Tín (1m87) vào đá tiền đạo ấn định 2-0"},
        },
        "slots": [
            _slot("title", 0, [_url(TN_HXT_1)], "THANH NIÊN", "Thủ môn U23 Việt Nam Hoa Xuân Tín tỏa sáng ở vai trò tiền đạo bất đắc dĩ"),
            _slot("title", 0, [_url(TN_HXT_2)], "THANH NIÊN", "Đội bóng đá nam Công an Nhân dân giành vé vào bán kết Đại hội 2026"),
            _slot("sentence", 1, [_url(TN_HXT_3)], "THANH NIÊN", "Hoa Xuân Tín ăn mừng bàn thắng đáng nhớ trong màu áo Công an Nhân dân"),
            _slot("sentence", 2, [_url(TN_HXT_1)], "THANH NIÊN", "Sở hữu kỹ năng chơi chân tốt, thủ thành 18 tuổi dứt điểm gọn gàng ấn định tỷ số"),
            _slot("sentence", 3, [_url(TN_HXT_3)], "THANH NIÊN", "Anh xúc động chia sẻ đã mất ngủ vì niềm vui ghi bàn lần đầu tiên"),
            _slot("sentence", 4, [_url(TN_HXT_2)], "THANH NIÊN", "Công an Nhân dân sẽ đối đầu Hà Nội tại bán kết chiều 4 tháng 12"),
        ],
    },

    # 07 (Nam — LÝ HOÀNG NAM VÀ TRỊNH LINH GIANG TÁI HỢP ĐỘI PICKLEBALL CAND)
    {
        "id": 7,
        "art_id": "art_07",
        "group": "PICKLEBALL VIỆT NAM",
        "title": "Lý Hoàng Nam và Trịnh Linh Giang bất ngờ tái hợp trong màu áo Pickleball CAND",
        "summary": (
            "Làng pickleball Việt Nam vừa đón nhận bất ngờ lớn ngày 2 tháng 12, khi câu lạc bộ Công an Nhân dân công bố danh sách 9 tay vợt tham dự Đại hội Thể thao toàn quốc 2026. "
            "Tâm điểm đổ dồn vào sự góp mặt chung một đội hình của Lý Hoàng Nam và Trịnh Linh Giang, bộ đôi từng rất ăn ý trước khi rạn nứt quan điểm và tách đôi từ cuối năm ngoái. "
            "Chỉ ít ngày sau khi chạm trán nảy lửa ở bán kết giải VTV9 Open, cả hai quyết định gác lại chuyện riêng để hướng tới mục tiêu săn huy chương vàng cho đoàn Công an Nhân dân. "
            "Đội hình này còn quy tụ hàng loạt ngôi sao hàng đầu như Trương Vinh Hiển, Đỗ Minh Quân và Sophia Phương Anh trước ngày khởi tranh mùng 5 tháng 12."
        ),
        "source": "Tuổi Trẻ",
        "news_source": "TUỔI TRẺ",
        "credit": "TUỔI TRẺ / DÂN TRÍ",
        "stat_badges": {
            "2": {"label": "MÀN TÁI HỢP ĐÁNG CHỜ", "value": "HOÀNG NAM & LINH GIANG", "sub": "Cùng khoác áo đội Pickleball CAND tại Đại hội 2026"},
        },
        "slots": [
            _slot("title", 0, [_url(DT_LHN_PICKLE)], "DÂN TRÍ", "Lý Hoàng Nam gia nhập đội hình ngôi sao pickleball Công an Nhân dân"),
            _slot("title", 0, [_url(TT_LHN_TLG_1)], "TUỔI TRẺ", "Trịnh Linh Giang sát cánh cùng người đồng đội cũ tại Đại hội Thể thao toàn quốc"),
            _slot("sentence", 1, [_url(TT_LHN_TLG_2)], "TUỔI TRẺ", "Đoàn Công an Nhân dân công bố danh sách 9 tay vợt mạnh nhất dự Đại hội"),
            _slot("sentence", 2, [_url(TT_LHN_TLG_1)], "TUỔI TRẺ", "Trịnh Linh Giang và Lý Hoàng Nam từng trải qua thời gian tách đôi đầy tiếc nuối"),
            _slot("sentence", 3, [_url(DT_LHN_PICKLE)], "DÂN TRÍ", "Cả hai đặt mục tiêu cao nhất trong lần đầu pickleball được tính huy chương Đại hội"),
            _slot("sentence", 4, [_url(TT_LHN_TLG_2)], "TUỔI TRẺ", "Giải đấu quy tụ dàn vận động viên pickleball hàng đầu Việt Nam tại TP.HCM"),
        ],
    },

    # 08 (Nữ — TỶ PHÚ SHOPEE CHI 39 TRIỆU USD GIÚP BÓNG ĐÁ SINGAPORE ĐUỔI KỊP VIỆT NAM)
    {
        "id": 8,
        "art_id": "art_08",
        "group": "BÓNG ĐÁ ĐÔNG NAM Á",
        "title": "Tỷ phú Shopee chi gần 39 triệu USD giúp bóng đá Singapore lấy Việt Nam làm thước đo",
        "summary": (
            "Truyền thông Singapore vừa gây chú ý khi phân tích gói tài trợ kỷ lục 50 triệu đô la Singapore, tương đương khoảng 38,7 triệu USD, mà tỷ phú Forrest Li cam kết rót cho Liên đoàn Bóng đá nước này. "
            "Chủ tịch Tập đoàn Sea, công ty mẹ của Shopee và Garena, kỳ vọng khoản đầu tư lịch sử sẽ giúp bóng đá Singapore tìm lại vị thế cạnh tranh hàng đầu khu vực Đông Nam Á. "
            "Đáng chú ý, tờ The Straits Times thẳng thắn lấy thành công của bóng đá Việt Nam làm hình mẫu so sánh, khi Liên đoàn Bóng đá Việt Nam chỉ vận hành ngân sách 270 tỷ đồng. "
            "Dù nguồn lực tài chính khiêm tốn hơn, cả đội tuyển nam lẫn đội tuyển nữ Việt Nam hạng 37 thế giới đều gặt hái thành tích vượt xa Singapore đang đứng quanh nhóm hạng 150."
        ),
        "source": "Tuổi Trẻ / The Straits Times",
        "news_source": "TUỔI TRẺ / CNA",
        "credit": "TUỔI TRẺ",
        "stat_badges": {
            "1": {"label": "TÀI TRỢ KỶ LỤC", "value": "38,7 TRIỆU USD CHO FAS", "sub": "Tỷ phú Forrest Li (Sea/Shopee) cam kết 50 triệu SGD"},
            "4": {"label": "SO SÁNH KHU VỰC", "value": "LẤY VIỆT NAM LÀM MẪU", "sub": "Tuyển nữ VN hạng 37 vs Singapore quanh top 150"},
        },
        "slots": [
            _slot("title", 0, [_url(TT_SHOPEE_1)], "TUỔI TRẺ", "Tỷ phú Forrest Li cam kết gói tài trợ gần 39 triệu USD cho bóng đá Singapore"),
            _slot("title", 0, [_url(TT_SHOPEE_2)], "TUỔI TRẺ", "Truyền thông Singapore lấy bóng đá Việt Nam làm thước đo cho kế hoạch phục hưng"),
            _slot("sentence", 1, [_url(TT_SHOPEE_1)], "TUỔI TRẺ", "Khoản tiền từ nhà sáng lập Shopee là hợp đồng tài trợ lớn nhất lịch sử bóng đá đảo quốc"),
            _slot("sentence", 2, [_url(TT_SHOPEE_2)], "TUỔI TRẺ", "Ông Forrest Li muốn cải tổ từ hệ thống đào tạo trẻ đến các giải quốc nội"),
            _slot("sentence", 3, [_url(TT_SHOPEE_1)], "TUỔI TRẺ", "Tờ The Straits Times chỉ ra hiệu quả vượt trội từ ngân sách 270 tỷ đồng của VFF"),
            _slot("sentence", 4, [_url(TT_SHOPEE_2)], "TUỔI TRẺ", "Thành công của cả tuyển nam và tuyển nữ Việt Nam trở thành đích nhắm của Singapore"),
        ],
    },

    # 09 (Nam — CAUDRON TÁI XUẤT WORLD CUP BILLIARDS HURGHADA, CHỜ ĐỤNG TRẦN QUYẾT CHIẾN)
    {
        "id": 9,
        "art_id": "art_09",
        "group": "BILLIARDS CAROM 3 BĂNG",
        "title": "Thiên tài Frederic Caudron tái xuất World Cup Hurghada, chờ chạm trán Trần Quyết Chiến",
        "summary": (
            "Chặng World Cup billiards carom 3 băng cuối cùng trong năm 2026 diễn ra tại thành phố biển Hurghada, Ai Cập, chứng kiến sự trở lại được mong chờ của thiên tài người Bỉ Frederic Caudron. "
            "Sau khi rút khỏi chặng Hàn Quốc vì lý do gia đình, tay cơ hạng 8 thế giới giữ vị trí hạt giống số 1 và được đặc cách vào thẳng vòng đấu chính 32 cơ thủ. "
            "Trong khi Việt Nam có ba gương mặt vào thẳng vòng chính gồm Bao Phương Vinh, Chiêm Hồng Thái và Trần Thanh Lực, cơ thủ số 1 Trần Quyết Chiến phải thi đấu từ vòng loại cuối cùng. "
            "Theo sơ đồ phân nhánh, kịch bản Trần Quyết Chiến rơi vào cùng bảng đấu với Caudron hoàn toàn có thể xảy ra, gợi lại hai chiến thắng chung kết của tay cơ Việt Nam trước đối thủ này."
        ),
        "source": "Thanh Niên",
        "news_source": "THANH NIÊN",
        "credit": "THANH NIÊN / VNA",
        "stat_badges": {
            "2": {"label": "WORLD CUP HURGHADA", "value": "CAUDRON HẠT GIỐNG SỐ 1", "sub": "Việt Nam có 3 cơ thủ vào thẳng vòng 32"},
            "4": {"label": "DUYÊN NỢ ĐỐI ĐẦU", "value": "CHỜ QUYẾT CHIẾN – CAUDRON", "sub": "Quyết Chiến từng thắng 2 trận chung kết gần nhất"},
        },
        "slots": [
            _slot("title", 0, [_url(TN_CAUDRON_1)], "THANH NIÊN", "Lão tướng Frederic Caudron tái xuất ở chặng World Cup hạ màn năm 2026 tại Ai Cập"),
            _slot("title", 0, [_url(TN_TQC)], "THANH NIÊN", "Trần Quyết Chiến sẵn sàng bứt phá từ vòng loại thứ tư để tái đấu Caudron"),
            _slot("sentence", 1, [_url(VNA_CAUDRON_2)], "TTXVN / VNA", "World Cup billiards Hurghada 2026 quy tụ đầy đủ các cơ thủ hàng đầu thế giới"),
            _slot("sentence", 2, [_url(TN_CAUDRON_1)], "THANH NIÊN", "Cơ thủ sinh năm 1968 nằm trong nhóm hạt giống số 1 sau khi lên ngôi tại TP.HCM"),
            _slot("sentence", 3, [_url(VNA_CAUDRON_2)], "TTXVN / VNA", "Bao Phương Vinh, Chiêm Hồng Thái và Trần Thanh Lực có suất đặc cách vòng chính"),
            _slot("sentence", 4, [_url(TN_TQC)], "THANH NIÊN", "Người hâm mộ kỳ vọng màn tái ngộ nảy lửa giữa Trần Quyết Chiến và Caudron"),
        ],
    },

    # 10 (Nữ — TÂM ĐIỂM VÒNG 1/8 U17 WORLD CUP 2026: U17 BỈ GẶP U17 Ý)
    {
        "id": 10,
        "art_id": "art_10",
        "group": "U17 WORLD CUP 2026",
        "title": "Tâm điểm vòng 1/8 U17 World Cup tối nay: Đối thủ cũ của Việt Nam đại chiến U17 Ý",
        "summary": (
            "Loạt trận vòng 16 đội U17 World Cup 2026 tại Qatar chính thức khởi tranh tối nay 3 tháng 12, với tâm điểm mở màn là cuộc thư hùng giữa U17 Ý và U17 Bỉ lúc 20 giờ. "
            "Đây là màn tái hiện trận chung kết U17 châu Âu hồi giữa năm, nơi đội bóng áo thiên thanh từng vượt qua đối thủ trên chấm luân lưu để bước lên ngôi vô địch. "
            "U17 Ý đang thể hiện sức mạnh hủy diệt với chuỗi trận toàn thắng ấn tượng, trong khi U17 Bỉ từng có khởi đầu chật vật khi chỉ thắng U17 Việt Nam 3-2 ở ngày ra quân. "
            "Bên cạnh cặp đấu này, bóng đá châu Á đang dồn mọi hy vọng vào đại diện cuối cùng là U17 Nhật Bản, sau khi U17 Trung Quốc bật khóc rời giải vì trận thua Serbia 2-4."
        ),
        "source": "Thanh Niên / Dân Trí",
        "news_source": "THANH NIÊN / DÂN TRÍ",
        "credit": "THANH NIÊN / DÂN TRÍ",
        "stat_badges": {
            "1": {"label": "VÒNG 1/8 • 20H NGÀY 03/12", "value": "U17 Ý vs U17 BỈ", "sub": "Tái hiện trận chung kết U17 châu Âu 2026"},
        },
        "slots": [
            _slot("title", 0, [_url(TN_U17_BE_VN)], "THANH NIÊN", "U17 Bỉ từng thắng chật vật U17 Việt Nam trước khi tiến vào vòng 16 đội gặp Ý"),
            _slot("title", 0, [_url(TT_U17_BE)], "TUỔI TRẺ", "Trận mở màn vòng 1/8 U17 World Cup 2026 hứa hẹn kịch tính tối 3 tháng 12"),
            _slot("sentence", 1, [_url(TN_U17_BE_VN)], "THANH NIÊN", "U17 Ý và U17 Bỉ chạm trán nhau ngay ở cặp đấu đầu tiên vòng 16 đội"),
            _slot("sentence", 2, [_url(TT_U17_BE)], "TUỔI TRẺ", "Đội trẻ Bỉ quyết tâm đòi nợ trận thua luân lưu ở chung kết châu Âu"),
            _slot("sentence", 3, [_url(TN_U17_BE_VN)], "THANH NIÊN", "U17 Bỉ từng vấp phải sự kháng cự kiên cường từ thầy trò U17 Việt Nam"),
            _slot("sentence", 4, [_url(DT_U17_CHN)], "DÂN TRÍ / FIFA", "U17 Trung Quốc rơi nước mắt chia tay giải sau thất bại 2-4 trước Serbia"),
        ],
    },

    # 11 (Nam — MAN UTD THUA NEWCASTLE 1-2, POCHETTINO LẬP KỶ LỤC TỆ NHẤT 105 NĂM)
    {
        "id": 11,
        "art_id": "art_11",
        "group": "NGOẠI HẠNG ANH",
        "title": "Man Utd thua Newcastle 1-2, Pochettino lập kỷ lục khởi đầu tệ nhất 105 năm",
        "summary": (
            "Manchester United tiếp tục chìm sâu vào khủng hoảng khi để thua chủ nhà Newcastle United 1-2 ở vòng 13 Ngoại hạng Anh rạng sáng 3 tháng 12. "
            "Cú đúp của Harvey Barnes ở phút 30 và 85 khiến bàn rút ngắn muộn màng của Luke Shaw trở nên vô nghĩa, đẩy Quỷ đỏ nối dài chuỗi 11 trận liên tiếp không thắng. "
            "Thất bại này khiến Mauricio Pochettino trở thành huấn luyện viên khởi đầu tệ nhất lịch sử Man Utd trong 105 năm qua với ba trận toàn thua, thủng lưới 10 bàn và chỉ ghi một bàn. "
            "Giậm chân ở hạng 19 với vỏn vẹn 8 điểm, cựu danh thủ Jamie Carragher cảnh báo nếu giữ phong độ hiện tại, đội chủ sân Old Trafford hoàn toàn có nguy cơ xuống hạng."
        ),
        "source": "BBC Sport / Sky Sports / The Guardian / VnExpress",
        "news_source": "BBC SPORT / SKY SPORTS",
        "credit": "SKY SPORTS / VNEXPRESS",
        "stat_badges": {
            "1": {"label": "VÒNG 13 NGOẠI HẠNG ANH", "value": "NEWCASTLE 2-1 MAN UTD", "sub": "Harvey Barnes lập cú đúp nhấn chìm Quỷ đỏ"},
            "3": {"label": "KỶ LỤC BUỒN 105 NĂM", "value": "POCHETTINO 0 ĐIỂM / 3 TRẬN", "sub": "Man Utd đứng thứ 19 với vỏn vẹn 8 điểm"},
        },
        "slots": [
            _slot("title", 0, [_url(SKY_POCH_MU)], "SKY SPORTS", "Mauricio Pochettino đối mặt khủng hoảng nghiêm trọng tại Manchester United"),
            _slot("title", 0, [_url(SKY_NEW_MU)], "SKY SPORTS", "Harvey Barnes lập cú đúp giúp Newcastle đánh bại Man Utd 2-1"),
            _slot("sentence", 1, [_url(VNE_MU_1)], "VNEXPRESS", "Hàng thủ lỏng lẻo tiếp tục khiến Manchester United trả giá tại St James' Park"),
            _slot("sentence", 2, [_url(SKY_NEW_MU)], "SKY SPORTS", "Harvey Barnes hai lần trừng phạt sai lầm phòng ngự của đội khách"),
            _slot("sentence", 3, [_url(VNE_MU_2)], "VNEXPRESS", "Pochettino toàn thua cả ba trận đầu nắm quyền tại Ngoại hạng Anh"),
            _slot("sentence", 4, [_url(DT_MU_1), _url(DT_MU_2)], "DÂN TRÍ", "Bóng ma xuống hạng ngày càng hiện hữu khi Man Utd chôn chân ở vị trí thứ 19"),
        ],
    },

    # 12 (Nữ — CHELSEA NGƯỢC DÒNG PHÚT BÙ HẠ CRYSTAL PALACE 2-1, GIẢI CỨU ALONSO)
    {
        "id": 12,
        "art_id": "art_12",
        "group": "NGOẠI HẠNG ANH",
        "title": "Chelsea ghi hai bàn phút bù hạ Crystal Palace 2-1, giải cứu ghế cho Xabi Alonso",
        "summary": (
            "Sân Stamford Bridge vừa chứng kiến màn thoát hiểm ngoạn mục nhất vòng 13, khi Chelsea ghi liên tiếp hai bàn trong phút bù giờ để thắng ngược Crystal Palace 2-1. "
            "Bị đội khách dẫn trước từ bàn mở tỷ số của Jean-Philippe Mateta ở phút 49, đoàn quân của Xabi Alonso tưởng chừng nhận trận thua thứ tư liên tiếp sau hơn 90 phút bế tắc trước Dean Henderson. "
            "Tuy nhiên, Levi Colwill kịp chớp thời cơ gỡ hòa ở phút bù thứ tư, trước khi tài năng 19 tuổi Estêvão dứt điểm góc hẹp phút 90 cộng 6 mang về chiến thắng vỡ òa. "
            "Ba điểm quý giá đưa Chelsea lên vị trí thứ 8 với 19 điểm, giải tỏa áp lực cho huấn luyện viên Alonso và gián tiếp giúp Manchester United thoát khỏi vị trí chót bảng."
        ),
        "source": "Sky Sports / The Guardian / VnExpress",
        "news_source": "SKY SPORTS / VNEXPRESS",
        "credit": "SKY SPORTS / VNEXPRESS",
        "stat_badges": {
            "3": {"label": "NGƯỢC DÒNG ĐIÊN RỒ", "value": "COLWILL 90+4 • ESTÊVÃO 90+6", "sub": "Chelsea 2-1 Crystal Palace tại Stamford Bridge"},
            "4": {"label": "CỤC DIỆN SAU VÒNG 13", "value": "CHELSEA HẠNG 8 (19 ĐIỂM)", "sub": "Gián tiếp cứu Man Utd khỏi vị trí đáy bảng"},
        },
        "slots": [
            _slot("title", 0, [_url(SKY_CHE_1)], "SKY SPORTS", "Estêvão trở thành người hùng phút 90+6 giúp Chelsea thắng ngược Crystal Palace"),
            _slot("title", 0, [_url(VNE_CHE_1)], "VNEXPRESS", "Các cầu thủ Chelsea vỡ òa cảm xúc sau bàn thắng ấn định tỷ số 2-1"),
            _slot("sentence", 1, [_url(DT_CHE_1)], "DÂN TRÍ", "Stamford Bridge bùng nổ với màn lội ngược dòng chỉ trong hai phút bù giờ"),
            _slot("sentence", 2, [_url(VNE_CHE_3)], "VNEXPRESS / AP", "Xabi Alonso đứng bên đường biên đầy căng thẳng khi đội nhà bế tắc trước hàng thủ Palace"),
            _slot("sentence", 3, [_url(VNE_CHE_2)], "VNEXPRESS", "Levi Colwill và Estêvão liên tiếp lập công ở những giây sinh tử"),
            _slot("sentence", 4, [_url(DT_CHE_2)], "DÂN TRÍ", "Chiến thắng giải tỏa áp lực nặng nề và giúp Chelsea vươn lên hạng 8"),
        ],
    },

    # 13 (Nam — BARCOLA GHI BÀN PHÚT 90+5 GIÚP LIVERPOOL HẠ SUNDERLAND 2-1)
    {
        "id": 13,
        "art_id": "art_13",
        "group": "NGOẠI HẠNG ANH",
        "title": "Tân binh 123 triệu bảng Barcola ghi bàn phút 95 giúp Liverpool thắng Sunderland 2-1",
        "summary": (
            "Bản hợp đồng đắt giá Bradley Barcola vừa giải tỏa cơn khát bàn thắng tại Ngoại hạng Anh, khi lập công ở phút 90 cộng 5 giúp Liverpool thắng Sunderland 2-1. "
            "Trong trận đấu mà Florian Wirtz mở tỷ số sớm ở phút thứ 9 nhưng thủ môn Alisson mắc sai sót để Wilson Isidor gỡ hòa, đội chủ sân Anfield gặp vô vàn khó khăn trước lối chơi lỳ lợm của đội khách. "
            "Từ cú sút bật ra của Alexis Mac Allister ở những giây bù giờ cuối cùng, tiền đạo người Pháp xử lý gọn gàng ghi bàn thắng đầu tiên sau 11 trận đấu tại giải quốc nội. "
            "Thắng lợi nhọc nhằn đưa Liverpool vươn lên thứ ba với 25 điểm, chỉ còn kém ngôi đầu của Arsenal năm điểm dù phía Sunderland bức xúc cho rằng bóng đã đi hết biên trước bàn mở tỷ số."
        ),
        "source": "BBC Sport / Sky Sports / VnExpress",
        "news_source": "BBC SPORT / SKY SPORTS",
        "credit": "SKY SPORTS / BBC SPORT",
        "stat_badges": {
            "1": {"label": "ANFIELD BÙNG NỔ", "value": "LIVERPOOL 2-1 SUNDERLAND", "sub": "Bradley Barcola ấn định chiến thắng phút 90+5"},
            "4": {"label": "TOP 3 NGOẠI HẠNG ANH", "value": "LIVERPOOL 25 ĐIỂM", "sub": "Thu hẹp cách biệt với Arsenal xuống còn 5 điểm"},
        },
        "slots": [
            _slot("title", 0, [_url(SKY_LIV_1)], "SKY SPORTS", "Bradley Barcola ăn mừng bàn thắng đầu tiên tại Ngoại hạng Anh cho Liverpool"),
            _slot("title", 0, [_url(BBC_LIV_1)], "BBC SPORT", "Khoảnh khắc tiền đạo người Pháp định đoạt trận đấu ở phút bù thứ năm"),
            _slot("sentence", 1, [_url(VNE_LIV_1)], "VNEXPRESS / AP", "Liverpool giành trọn ba điểm nghẹt thở trước Sunderland trên sân Anfield"),
            _slot("sentence", 2, [_url(DT_LIV_1)], "DÂN TRÍ", "Florian Wirtz mở tỷ số sớm nhưng sai lầm hàng thủ khiến The Reds bị gỡ hòa"),
            _slot("sentence", 3, [_url(VNE_LIV_2)], "VNEXPRESS / AP", "Tân binh đắt giá Bradley Barcola lên tiếng đúng lúc giải cứu Liverpool"),
            _slot("sentence", 4, [_url(DT_LIV_2)], "DÂN TRÍ", "Đội chủ sân Anfield giữ vững vị trí thứ ba trong cuộc đua vô địch"),
        ],
    },

    # 14 (Nữ — ARSENAL RƠI CHIẾN THẮNG PHÚT 88 TRƯỚC BRENTFORD, ARTETA BỨC XÚC)
    {
        "id": 14,
        "art_id": "art_14",
        "group": "NGOẠI HẠNG ANH",
        "title": "Arsenal mất thắng phút 88 trước Brentford, nối dài mạch 4 trận hòa liên tiếp",
        "summary": (
            "Đội đầu bảng Arsenal vừa tự làm khó mình trong cuộc đua vô địch, khi đánh rơi chiến thắng ở phút 88 và hòa 1-1 trên sân của Brentford. "
            "Dù kiểm soát hoàn toàn thế trận, tạo chỉ số bàn thắng kỳ vọng lên tới 3,18 và dẫn trước nhờ pha dứt điểm của Eberechi Eze ở phút 29, Pháo thủ lại phung phí hàng loạt cơ hội ngon ăn. "
            "Chứng kiến từ khán đài do án cấm chỉ đạo, huấn luyện viên Mikel Arteta nổi giận khi sai sót ném biên cuối trận tạo điều kiện cho Dango Ouattara sút chéo góc gỡ hòa. "
            "Đây đã là trận hòa thứ tư liên tiếp của Arsenal trên mọi đấu trường, khiến khoảng cách giữa họ với nhóm bám đuổi bị thu hẹp xuống chỉ còn bốn điểm."
        ),
        "source": "The Guardian / BBC Sport / VnExpress",
        "news_source": "THE GUARDIAN / VNEXPRESS",
        "credit": "BBC SPORT / VNEXPRESS",
        "stat_badges": {
            "1": {"label": "VÒNG 13 NGOẠI HẠNG ANH", "value": "BRENTFORD 1-1 ARSENAL", "sub": "Dango Ouattara gỡ hòa phút 88"},
            "4": {"label": "CUỘC ĐUA VÔ ĐỊCH", "value": "CHỈ CÒN HƠN MAN CITY 4 ĐIỂM", "sub": "Arsenal hòa trận thứ 4 liên tiếp mọi đấu trường"},
        },
        "slots": [
            _slot("title", 0, [_url(BBC_ARS_1)], "BBC SPORT", "Arsenal đánh rơi hai điểm đầy đáng tiếc trên sân Gtech của Brentford"),
            _slot("title", 0, [_url(VNE_ARS_1)], "VNEXPRESS", "Eberechi Eze mở tỷ số ở phút 29 nhưng không đủ mang về chiến thắng"),
            _slot("sentence", 1, [_url(DT_ARS_1)], "DÂN TRÍ", "Bàn gỡ phút 88 khiến Arsenal hụt hơi trong giai đoạn căng thẳng"),
            _slot("sentence", 2, [_url(VNE_ARS_1)], "VNEXPRESS", "Các chân sút Pháo thủ bỏ lỡ nhiều cơ hội kết liễu trận đấu từ sớm"),
            _slot("sentence", 3, [_url(VNE_ARS_2)], "VNEXPRESS", "Hàng thủ Arsenal mất tập trung ở thời điểm quyết định trước sức ép của Brentford"),
            _slot("sentence", 4, [_url(BBC_ARS_1)], "BBC SPORT", "Chuỗi 4 trận hòa liên tiếp khiến ngôi đầu của thầy trò Arteta bị đe dọa"),
        ],
    },

    # 15 (Nam — MAN CITY THẮNG LEEDS 2-0 NGẮT MẠCH 5 TRẬN, HAALAND ĐẠT 178 BÀN)
    {
        "id": 15,
        "art_id": "art_15",
        "group": "NGOẠI HẠNG ANH",
        "title": "Haaland lập cột mốc 178 bàn giúp Man City thắng Leeds 2-0, ngắt chuỗi khủng hoảng",
        "summary": (
            "Manchester City chính thức chấm dứt chuỗi năm trận không thắng tại Ngoại hạng Anh bằng thắng lợi thuyết phục 2-0 trước Leeds United trên sân Etihad. "
            "Trong ngày Rayan Cherki ngồi ngoài, Enzo Fernández mở tỷ số phút 28 từ đường kiến tạo của Jeremy Doku trước khi Erling Haaland nhân đôi cách biệt ở phút 40. "
            "Pha lập công này đánh dấu bàn thắng thứ 100 của chân sút người Na Uy tại sân Etihad và tổng cộng 178 bàn cho Man City, giúp anh vượt qua huyền thoại Eric Brook lên thứ hai lịch sử câu lạc bộ. "
            "Chiến thắng đưa thầy trò huấn luyện viên Enzo Maresca lên 26 điểm, nhưng niềm vui chưa trọn vẹn khi tiền vệ Elliot Anderson phải rời sân vì chấn thương."
        ),
        "source": "Sky Sports / BBC Sport / VnExpress",
        "news_source": "SKY SPORTS / VNEXPRESS",
        "credit": "SKY SPORTS / BBC SPORT",
        "stat_badges": {
            "3": {"label": "KỶ LỤC ERLING HAALAND", "value": "178 BÀN CHO MAN CITY", "sub": "Vượt Eric Brook, chỉ sau Sergio Agüero (260 bàn)"},
            "4": {"label": "VỊ TRÍ TRÊN BXH", "value": "HẠNG 2 • 26 ĐIỂM", "sub": "Kém đội đầu bảng Arsenal 4 điểm"},
        },
        "slots": [
            _slot("title", 0, [_url(SKY_MC_1)], "SKY SPORTS", "Erling Haaland ghi bàn thắng thứ 178 cho Manchester City trong trận thắng Leeds 2-0"),
            _slot("title", 0, [_url(BBC_MC_1)], "BBC SPORT", "Enzo Fernández mở tỷ số mở ra chiến thắng giải tỏa áp lực cho Man City"),
            _slot("sentence", 1, [_url(VNE_MC_1)], "VNEXPRESS / AP", "Man City tìm lại niềm vui chiến thắng sau chuỗi năm vòng đấu bết bát"),
            _slot("sentence", 2, [_url(BBC_MC_1)], "BBC SPORT", "Jeremy Doku và Enzo Fernández phối hợp nhịp nhàng mở khóa hàng thủ Leeds"),
            _slot("sentence", 3, [_url(VNE_MC_2)], "VNEXPRESS / AP", "Haaland chạm mốc 100 bàn tại sân Etihad và áp sát kỷ lục của Agüero"),
            _slot("sentence", 4, [_url(DT_MC_1)], "DÂN TRÍ", "Thầy trò Enzo Maresca trở lại đường đua vô địch với khoảng cách bốn điểm"),
        ],
    },

    # 16 (Nữ — THẦN ĐỒNG 17 TUỔI BRIAN MADJO GHI BÀN SAU 54 GIÂY GIÚP ASTON VILLA THẮNG EVERTON)
    {
        "id": 16,
        "art_id": "art_16",
        "group": "NGOẠI HẠNG ANH",
        "title": "Thần đồng 17 tuổi Brian Madjo ghi bàn sau 54 giây giúp Aston Villa hạ Everton",
        "summary": (
            "Aston Villa cuối cùng cũng cắt đứt chuỗi bảy trận không thắng tại Ngoại hạng Anh nhờ chiến thắng ngược dòng 2-1 trước Everton tại sân Villa Park. "
            "Sau khi Jake O'Brien mở tỷ số cho đội khách và João Gomes đưa trận đấu về vạch xuất phát, huấn luyện viên Unai Emery đã tung quân bài chiến lược 17 tuổi Brian Madjo vào sân. "
            "Chỉ mất đúng 54 giây chạm bóng đầu tiên, tiền đạo trẻ thực hiện pha đánh gót điệu nghệ kiểu Cruyff vượt qua thủ thành Jordan Pickford để ấn định thắng lợi. "
            "Bàn thắng để đời này giúp Madjo xô đổ kỷ lục của Gareth Barry, qua đó trở thành cầu thủ trẻ nhất lịch sử ghi bàn cho Aston Villa tại giải đấu cao nhất nước Anh."
        ),
        "source": "Sky Sports / The Guardian",
        "news_source": "SKY SPORTS / THE GUARDIAN",
        "credit": "SKY SPORTS",
        "stat_badges": {
            "3": {"label": "KỶ LỤC LỊCH SỬ VILLA", "value": "BRIAN MADJO (17 TUỔI)", "sub": "Ghi bàn sau 54 giây vào sân, phá kỷ lục Gareth Barry"},
        },
        "slots": [
            _slot("title", 0, [_url(SKY_VILLA_1)], "SKY SPORTS", "Tài năng 17 tuổi Brian Madjo bùng nổ với bàn thắng quyết định cho Aston Villa"),
            _slot("title", 0, [_url(SKY_VILLA_2)], "SKY SPORTS", "Aston Villa ngược dòng đánh bại Everton 2-1 để giải cơn khát chiến thắng"),
            _slot("sentence", 1, [_url(SKY_VILLA_3)], "SKY SPORTS", "Jake O'Brien đưa Everton vượt lên nhưng đội chủ nhà vẫn đứng vững"),
            _slot("sentence", 2, [_url(SKY_VILLA_2)], "SKY SPORTS", "João Gomes ghi bàn gỡ hòa trước khi Unai Emery tung con át chủ bài"),
            _slot("sentence", 3, [_url(SKY_VILLA_1)], "SKY SPORTS", "Madjo chỉ cần 54 giây để hạ gục Jordan Pickford bằng pha xử lý tinh tế"),
            _slot("sentence", 4, [_url(SKY_VILLA_2)], "SKY SPORTS", "Ba điểm giúp Aston Villa giải tỏa áp lực sau chuỗi bảy trận hòa và thua"),
        ],
    },

    # 17 (Nam — BARCELONA HẠ ATLÉTICO MADRID 2-1 TẠI CAMP NOU)
    {
        "id": 17,
        "art_id": "art_17",
        "group": "LA LIGA",
        "title": "Lamine Yamal tỏa sáng giúp Barcelona đánh bại Atlético Madrid 2-1",
        "summary": (
            "Ở trận đấu sớm vòng 23 La Liga rạng sáng 3 tháng 12 trên sân Camp Nou, Barcelona khẳng định bản lĩnh ứng viên vô địch khi vượt qua kình địch Atlético Madrid với tỷ số 2-1. "
            "Đội bóng xứ Catalonia mở điểm ở phút 27 nhờ quả phạt đền thành công của Raphinha, sau tình huống Koke phạm lỗi với Lamine Yamal trong vòng cấm. "
            "Bước sang hiệp hai mới được năm phút, đích thân Yamal xử lý kỹ thuật rồi sút chéo góc hiểm hóc đánh bại thủ môn Jan Oblak để nhân đôi cách biệt. "
            "Dù Jonathan David ghi bàn rút ngắn tỷ số phút 88, Barcelona vẫn bảo toàn thắng lợi để giữ vững ngôi đầu với sáu điểm nhiều hơn Real Madrid."
        ),
        "source": "BBC Football / Dân Trí",
        "news_source": "BBC FOOTBALL / DÂN TRÍ",
        "credit": "DÂN TRÍ / UEFA / BOLAVIP",
        "stat_badges": {
            "1": {"label": "TRẬN CẦU TÂM ĐIỂM", "value": "BARCELONA 2-1 ATLÉTICO", "sub": "Raphinha (27' pen) và Lamine Yamal (50') lập công"},
            "4": {"label": "NGÔI ĐẦU LA LIGA", "value": "HƠN REAL MADRID 6 ĐIỂM", "sub": "Nới rộng cách biệt với Atlético lên 8 điểm"},
        },
        "slots": [
            _slot("title", 0, [_url(DT_BARCA_1)], "DÂN TRÍ", "Barcelona giành trọn ba điểm quan trọng ở trận đấu sớm vòng 23 La Liga"),
            _slot("title", 0, [_url(BV_BARCA_3)], "BOLAVIP", "Lamine Yamal và Raphinha ăn mừng thắng lợi trước Atlético Madrid"),
            _slot("sentence", 1, [_url(UEFA_BARCA_2)], "UEFA", "Cuộc đối đầu nảy lửa giữa Barcelona và Atlético Madrid tại Camp Nou"),
            _slot("sentence", 2, [_url(DT_BARCA_1)], "DÂN TRÍ", "Raphinha thực hiện thành công quả phạt đền do Yamal mang về trong hiệp một"),
            _slot("sentence", 3, [_url(BV_BARCA_3)], "BOLAVIP", "Ngôi sao trẻ Lamine Yamal nhân đôi cách biệt ngay đầu hiệp hai"),
            _slot("sentence", 4, [_url(UEFA_BARCA_2)], "UEFA", "Barcelona vững vàng trên đỉnh bảng với cách biệt sáu điểm an toàn"),
        ],
    },

    # 18 (Nữ — REAL MADRID ĐẠI THẮNG REAL SOCIEDAD 4-0 & PHÁT BIỂU MOURINHO VỀ BELLINGHAM)
    {
        "id": 18,
        "art_id": "art_18",
        "group": "LA LIGA",
        "title": "Güler rực sáng giúp Real Madrid thắng 4-0, Mourinho ví Bellingham như ngồi tù",
        "summary": (
            "Không có sự phục vụ của Jude Bellingham vì án treo giò, Real Madrid vẫn bùng nổ dữ dội trong hiệp hai để đè bẹp chủ nhà Real Sociedad với tỷ số 4-0. "
            "Tiền vệ 21 tuổi Arda Güler chơi trận hay nhất mùa giải khi kiến tạo từ phạt góc cho Antonio Rüdiger đánh đầu, tự ghi một siêu phẩm đá phạt trực tiếp rồi dọn cỗ cho Vinícius Júnior sau bàn mở điểm của Camavinga. "
            "Bên cạnh màn trình diễn áp đảo giữ khoảng cách sáu điểm bám đuổi Barcelona, tâm điểm sau trận còn dồn vào phản ứng gay gắt của huấn luyện viên José Mourinho. "
            "Sau khi Real Madrid kháng cáo bất thành chiếc thẻ đỏ của Bellingham ở trận trước, chiến lược gia người Bồ Đào Nha mỉa mai rằng cậu học trò vô tội của ông đang phải chịu cảnh như ngồi tù."
        ),
        "source": "BBC Sport / VnExpress",
        "news_source": "BBC SPORT / VNEXPRESS",
        "credit": "VNEXPRESS / BBC SPORT",
        "stat_badges": {
            "2": {"label": "NGƯỜI HÙNG ANOETA", "value": "ARDA GÜLER: 1 BÀN • 2 KIẾN TẠO", "sub": "Real Sociedad 0-4 Real Madrid (4 bàn hiệp 2)"},
        },
        "slots": [
            _slot("title", 0, [_url(VNE_REAL_1)], "VNEXPRESS", "Arda Güler rực sáng với một bàn thắng và hai kiến tạo trước Real Sociedad"),
            _slot("title", 0, [_url(BBC_MOURINHO)], "BBC SPORT", "HLV José Mourinho phản ứng dữ dội sau khi đơn kháng cáo cho Bellingham bị bác bỏ"),
            _slot("sentence", 1, [_url(VNE_REAL_3)], "VNEXPRESS", "Real Madrid trút cơn mưa bốn bàn thắng vào lưới Real Sociedad trong hiệp hai"),
            _slot("sentence", 2, [_url(VNE_REAL_2)], "VNEXPRESS", "Güler khỏa lấp hoàn hảo khoảng trống sáng tạo mà Bellingham để lại"),
            _slot("sentence", 3, [_url(VNE_REAL_1)], "VNEXPRESS", "Vinícius Júnior và các đồng đội ăn mừng chiến thắng 4-0 đầy thuyết phục"),
            _slot("sentence", 4, [_url(BBC_MOURINHO)], "BBC SPORT", "Mourinho ví ngôi sao người Anh bị treo giò oan ức như đang ngồi tù"),
        ],
    },

    # 19 (Nam — CON TRAI RONALDO ĐƯỢC AL NASSR ĐỀ NGHỊ HỢP ĐỒNG GẦN 1 TRIỆU USD/NĂM)
    {
        "id": 19,
        "art_id": "art_19",
        "group": "BÓNG ĐÁ QUỐC TẾ",
        "title": "Al Nassr đề nghị hợp đồng ba năm gần một triệu USD mỗi năm cho con trai Ronaldo",
        "summary": (
            "Câu lạc bộ Al Nassr đang chuẩn bị kế hoạch ký hợp đồng chuyên nghiệp có thời hạn ba năm với tiền đạo 16 tuổi Cristiano Ronaldo Junior. "
            "Theo truyền thông Ả Rập, đội bóng đang thương thảo với cơ quan quản lý tài chính để đề xuất gói thu nhập lên tới khoảng 900000 euro, tức gần 1 triệu USD mỗi năm nếu tính cả lương thưởng và giá trị thương mại. "
            "Quyết định này được đưa ra chỉ ít ngày sau đó, khi huấn luyện viên Ange Postecoglou lần đầu đôn tài năng trẻ sinh năm 2010 lên tập đội một, sát cánh bên cạnh cha mình. "
            "Tiền đạo trẻ từng rèn luyện tại các học viện của Real Madrid, Juventus và vừa ra mắt U17 Bồ Đào Nha hồi giữa tháng 11 trong chiến thắng Andorra 4-0."
        ),
        "source": "VnExpress / Dân Trí / BBC Sport",
        "news_source": "VNEXPRESS / DÂN TRÍ",
        "credit": "VNEXPRESS / DÂN TRÍ",
        "stat_badges": {
            "2": {"label": "ĐÃI NGỘ TUỔI 16", "value": "GẦN 1 TRIỆU USD / NĂM", "sub": "Hợp đồng chuyên nghiệp 3 năm tại Al Nassr"},
        },
        "slots": [
            _slot("title", 0, [_url(VNE_CR7JR_1)], "VNEXPRESS", "Cristiano Ronaldo Junior lần đầu tập luyện cùng đội một Al Nassr với cha"),
            _slot("title", 0, [_url(DT_CR7JR_2)], "DÂN TRÍ", "Tiền đạo 16 tuổi được đề nghị bản hợp đồng chuyên nghiệp ba năm đầy giá trị"),
            _slot("sentence", 1, [_url(VNE_CR7JR_3)], "VNEXPRESS", "Al Nassr muốn giữ chân tài năng trẻ sáng giá của học viện câu lạc bộ"),
            _slot("sentence", 2, [_url(DT_CR7JR_2)], "DÂN TRÍ", "Tổng thu nhập dự kiến của Cristianinho có thể chạm mốc 25 tỷ đồng mỗi năm"),
            _slot("sentence", 3, [_url(VNE_CR7JR_1)], "VNEXPRESS", "Huấn luyện viên Ange Postecoglou đánh giá cao tiềm năng của cầu thủ sinh năm 2010"),
            _slot("sentence", 4, [_url(VNE_CR7JR_3)], "VNEXPRESS", "Con trai Ronaldo cũng vừa có màn ra mắt ấn tượng ở tuyển U17 Bồ Đào Nha"),
        ],
    },

    # 20 (Nữ — MALAYSIA VÀ LEE CHONG WEI DỌA TẨY CHAY THOMAS & UBER CUP 2028)
    {
        "id": 20,
        "art_id": "art_20",
        "group": "CẦU LÔNG THẾ GIỚI",
        "title": "Làng cầu lông dậy sóng: Malaysia và Lee Chong Wei dọa tẩy chay Thomas Cup 2028",
        "summary": (
            "Làng cầu lông thế giới đang rung chuyển, bởi làn sóng phản đối dữ dội nhắm vào quyết định cải tổ thể thức thi đấu của Liên đoàn Cầu lông Thế giới BWF. "
            "Theo quy định mới cho giải đồng đội nam nữ Thomas và Uber Cup từ năm 2028, số trận đấu mỗi lượt đối đầu bị cắt giảm từ năm xuống còn ba trận, đồng thời áp dụng thể thức 15 điểm mỗi ván từ năm 2027. "
            "Chủ tịch Liên đoàn Cầu lông Malaysia Tengku Zafrul Aziz tuyên bố cân nhắc tẩy chay giải đấu tại Ấn Độ, đồng thời kêu gọi hai cường quốc Trung Quốc cùng Indonesia chung tay hành động. "
            "Huyền thoại Lee Chong Wei cũng lên tiếng ủng hộ lập trường này, vì lo ngại các trận đấu kết thúc quá nhanh sẽ làm mất chiều sâu đội hình và uy tín Olympic của môn cầu lông."
        ),
        "source": "Tuổi Trẻ / India Today",
        "news_source": "TUỔI TRẺ / INDIA TODAY",
        "credit": "TUỔI TRẺ",
        "stat_badges": {
            "2": {"label": "CẢI TỔ GÂY TRANH CÃI", "value": "5 TRẬN -> 3 TRẬN • 15 ĐIỂM", "sub": "Malaysia kêu gọi Trung Quốc & Indonesia tẩy chay"},
        },
        "slots": [
            _slot("title", 0, [_url(TT_BWF_1)], "TUỔI TRẺ", "Huyền thoại Lee Chong Wei cảnh báo cải tổ của BWF đe dọa sức hút môn cầu lông"),
            _slot("title", 0, [_url(TT_BWF_2)], "TUỔI TRẺ", "Nhiều liên đoàn lớn lo ngại giải đồng đội mất đi giá trị chiều sâu lực lượng"),
            _slot("sentence", 1, [_url(TT_BWF_3)], "TUỔI TRẺ", "Quyết định mới của Liên đoàn Cầu lông Thế giới vấp phải phản ứng gay gắt từ châu Á"),
            _slot("sentence", 2, [_url(TT_BWF_2)], "TUỔI TRẺ", "Thể thức rút gọn còn 3 trận mỗi lượt và 15 điểm mỗi ván gây nhiều tranh luận"),
            _slot("sentence", 3, [_url(TT_BWF_1)], "TUỔI TRẺ", "Malaysia công khai kêu gọi các cường quốc cân nhắc phương án tẩy chay"),
            _slot("sentence", 4, [_url(TT_BWF_3)], "TUỔI TRẺ", "Ngay cả nước chủ nhà Ấn Độ cũng muốn duy trì thể thức truyền thống năm trận"),
        ],
    },

    # 21 (Nam — MAX VERSTAPPEN LẦN ĐẦU DỰ GIẢI ĐUA SỨC BỀN DAYTONA 24 HOURS)
    {
        "id": 21,
        "art_id": "art_21",
        "group": "F1 & MOTORSPORT",
        "title": "Max Verstappen xác nhận lần đầu dự giải đua sức bền Daytona 24 Hours",
        "summary": (
            "Nhà vô địch Công thức 1 bốn lần Max Verstappen vừa công bố thử thách mới mẻ, khi xác nhận tham dự giải đua sức bền danh giá Daytona 24 Hours vào cuối tháng 1 năm 2027 tại Mỹ. "
            "Tay đua của đội Red Bull sẽ cầm lái chiếc xe số 03 thuộc hạng mục GT3 cho đội đua riêng Verstappen Racing, sát cánh cùng các tay lái giàu kinh nghiệm như Dani Juncadella và Jules Gounon. "
            "Verstappen chia sẻ anh từng nhiều lần giành chiến thắng tại trường đua Daytona trên game mô phỏng trực tuyến, nên rất khát khao chinh phục danh hiệu ngoài đời thực. "
            "Trước khi bước vào kỳ nghỉ chuyển sang đường đua sức bền, ngôi sao người Hà Lan sẽ khép lại mùa giải F1 2026 ở vị trí á quân tại chặng hạ màn Abu Dhabi cuối tuần này."
        ),
        "source": "BBC Sport / The Guardian / Formula 1",
        "news_source": "BBC SPORT / FORMULA 1",
        "credit": "MOTORSPORT / FORMULA 1",
        "stat_badges": {
            "1": {"label": "THỬ THÁCH MỚI 2027", "value": "DAYTONA 24 HOURS (28–31/01)", "sub": "Max Verstappen lái xe số 03 hạng GT3"},
        },
        "slots": [
            _slot("title", 0, [_url(F1_MAX_1)], "MOTORSPORT", "Max Verstappen chuẩn bị thử sức ở giải đua sức bền danh giá tại Mỹ"),
            _slot("title", 0, [_url(F1_MAX_2)], "FORMULA 1", "Nhà vô địch F1 bốn lần muốn chinh phục Daytona ngoài đời thực"),
            _slot("sentence", 1, [_url(F1_MAX_3)], "MOTORSPORT", "Sự kiện IMSA Daytona 24 Hours 2027 diễn ra vào cuối tháng 1 tại bang Florida"),
            _slot("sentence", 2, [_url(F1_MAX_2)], "FORMULA 1", "Đội đua Verstappen Racing sẽ vận hành chiếc xe hạng GT3 mang số hiệu 03"),
            _slot("sentence", 3, [_url(F1_MAX_1)], "MOTORSPORT", "Tay đua Hà Lan muốn lặp lại thành tích từng làm được trên đường đua ảo"),
            _slot("sentence", 4, [_url(F1_MAX_3)], "MOTORSPORT", "Verstappen khép lại mùa giải F1 2026 ở ngôi á quân sau Kimi Antonelli"),
        ],
    },

    # 22 (Nữ — GIẢI BƠI NGẮN THẾ GIỚI BẮC KINH BÙNG NỔ 12 KỶ LỤC THẾ GIỚI TRONG 2 NGÀY)
    {
        "id": 22,
        "art_id": "art_22",
        "group": "BƠI LỘI THẾ GIỚI",
        "title": "Giải Bơi ngắn Thế giới Bắc Kinh phá tới 12 kỷ lục thế giới chỉ sau hai ngày",
        "summary": (
            "Đường đua xanh tại Cung thể thao dưới nước Bắc Kinh tiếp tục bùng nổ trong đêm thi đấu thứ hai hôm 2 tháng 12, với thêm sáu kỷ lục thế giới mới được thiết lập. "
            "Kình ngư Mỹ Claire Curzan mở màn bằng thông số 53 giây 63 ở nội dung 100 mét ngửa nữ, còn tay bơi Nam Phi Pieter Coetze phá sâu kỷ lục 100 mét ngửa nam với thành tích 47 giây 89. "
            "Ở cự ly 100 mét ếch, Van Mathias trở thành nam vận động viên đầu tiên bơi dưới 55 giây ở bán kết, trong khi Đường Tiền Đình của chủ nhà Trung Quốc xóa bỏ kỷ lục tồn tại từ năm 2013 của nữ. "
            "Ngoài ra, Lani Pallister tiếp tục đoạt huy chương vàng kèm kỷ lục thế giới 800 mét tự do nữ sau chiến tích 400 mét trước đó, góp phần nâng tổng số kỷ lục tại giải lên con số 12."
        ),
        "source": "The Guardian / World Aquatics / SwimSwam",
        "news_source": "THE GUARDIAN / WORLD AQUATICS",
        "credit": "SWIMSWAM / WORLD AQUATICS",
        "stat_badges": {
            "2": {"label": "CƠN MƯA KỶ LỤC", "value": "12 KỶ LỤC TRONG 2 NGÀY", "sub": "Claire Curzan 53.63s • Pieter Coetze 47.89s"},
        },
        "slots": [
            _slot("title", 0, [_url(SWIM_CURZAN)], "SWIMSWAM", "Claire Curzan phá sâu kỷ lục thế giới nội dung 100 mét ngửa nữ tại Bắc Kinh"),
            _slot("title", 0, [_url(FINA_BEIJING)], "WORLD AQUATICS", "Cung thể thao dưới nước Bắc Kinh chứng kiến 12 kỷ lục thế giới chỉ sau hai đêm"),
            _slot("sentence", 1, [_url(YIMG_PALLISTER)], "YAHOO / WORLD AQUATICS", "Bầu không khí rực lửa tại Giải vô địch Bơi ngắn Thế giới 25m năm 2026"),
            _slot("sentence", 2, [_url(SWIM_CURZAN)], "SWIMSWAM", "Claire Curzan và Pieter Coetze đồng loạt thống trị đường đua ngửa 100 mét"),
            _slot("sentence", 3, [_url(FINA_BEIJING)], "WORLD AQUATICS", "Van Mathias và Đường Tiền Đình lập những cột mốc lịch sử ở cự ly bơi ếch"),
            _slot("sentence", 4, [_url(YIMG_PALLISTER)], "YAHOO / WORLD AQUATICS", "Lani Pallister hoàn tất cú đúp huy chương vàng kèm kỷ lục thế giới cho tuyển Úc"),
        ],
    },

    # 23 (Nam — GIẢI VUA CỜ 2026: GUKESH CẦM HÒA VÁN 7, SINDAROV GIỮ LỢI THẾ LỚN)
    {
        "id": 23,
        "art_id": "art_23",
        "group": "CỜ VUA THẾ GIỚI",
        "title": "Vô địch Cờ vua Thế giới: Gukesh cầm hòa ván 7, Sindarov vẫn dẫn 4,5 – 2,5",
        "summary": (
            "Trận chung kết Giải vô địch Cờ vua Thế giới 2026 tại Geneva, vừa đi qua nửa chặng đường với kết quả hòa nghẹt thở ở ván đấu thứ bảy tối 2 tháng 12. "
            "Sau hai thất bại liên tiếp đẩy mình vào thế chân tường, đương kim vô địch Gukesh Dommaraju quyết định từ bỏ khai cuộc quen thuộc để chọn Phòng thủ Pháp khi cầm quân đen. "
            "Kỳ thủ Ấn Độ tạo ra nhiều cơ hội thực chiến tốt, đẩy đối thủ Javokhir Sindarov vào thế cạn thời gian trước khi chấp nhận chia điểm sau 48 nước đi kéo dài bốn giờ rưỡi. "
            "Với tỷ số tạm thời 4,5 – 2,5 sau 7 ván, tài năng Uzbekistan Sindarov vẫn nắm lợi thế cực lớn trong bảy ván còn lại của cuộc đấu tối đa 14 ván."
        ),
        "source": "The Guardian / ChessBase",
        "news_source": "THE GUARDIAN / CHESSBASE",
        "credit": "MSN / GULF NEWS / AFP",
        "stat_badges": {
            "4": {"label": "SAU VÁN 7 TẠI GENEVA", "value": "SINDAROV 4,5 – 2,5 GUKESH", "sub": "Gukesh chặn đứng mạch thua sau 48 nước đi"},
        },
        "slots": [
            _slot("title", 0, [_url(CHESS_MSN)], "MSN / FIDE", "Gukesh Dommaraju và Javokhir Sindarov đối đầu căng thẳng tại Geneva"),
            _slot("title", 0, [_url(CHESS_GN)], "GULF NEWS / AFP", "Đương kim vô địch Gukesh cầm hòa thành công ở ván 7 bằng quân đen"),
            _slot("sentence", 1, [_url(CHESS_MSN)], "MSN / FIDE", "Trận tranh ngôi Vua cờ thế giới 2026 bước qua cột mốc nửa chặng đường"),
            _slot("sentence", 2, [_url(CHESS_GN)], "GULF NEWS / AFP", "Kỳ thủ Ấn Độ táo bạo đổi sang thế trận Phòng thủ Pháp để tìm cơ hội phản công"),
            _slot("sentence", 3, [_url(CHESS_MSN)], "MSN / FIDE", "Cuộc đấu trí kéo dài bốn giờ rưỡi khép lại với kết quả bất phân thắng bại"),
            _slot("sentence", 4, [_url(CHESS_GN)], "GULF NEWS / AFP", "Sindarov vẫn duy trì cách biệt hai điểm trước bảy ván đấu quyết định"),
        ],
    },

    # 24 (Nữ — BOXING: RYAN GARCIA VÀ TEÓFIMO LÓPEZ CHỐT THỎA THUẬN ĐẠI CHIẾN THÁNG 2/2027)
    {
        "id": 24,
        "art_id": "art_24",
        "group": "QUYỀN ANH THẾ GIỚI",
        "title": "Hai ngôi sao Mỹ Ryan Garcia và Teófimo López chốt thỏa thuận đại chiến tháng 2/2027",
        "summary": (
            "Làng quyền anh nhà nghề thế giới vừa đón nhận tin bom tấn, khi hai ngôi sao cá tính Ryan Garcia và Teófimo López đạt thỏa thuận thượng đài tranh đai hạng bán trung ngày 6 tháng 2 năm 2027. "
            "Trận đấu được phát sóng toàn cầu trên nền tảng DAZN, với Las Vegas và New York đang được cân nhắc đăng cai trước buổi họp báo dự kiến tại Los Angeles tuần tới. "
            "Theo báo giới Anh, cặp đấu vẫn cần vượt qua rào cản pháp lý từ phía võ sĩ Anh Jack Catterall, người đang giữ quyền khiêu chiến bắt buộc chiếc đai WBA của López. "
            "Ban tổ chức hiện thương thảo khoản tiền đền bù thỏa đáng, để Catterall nhường đường cho màn so găng trị giá hàng triệu USD giữa hai tay đấm đình đám nước Mỹ."
        ),
        "source": "The Guardian / BoxingScene",
        "news_source": "THE GUARDIAN / BOXINGSCENE",
        "credit": "BOXING NEWS / SECONDSOUT",
        "stat_badges": {
            "1": {"label": "BOM TẤN BOXING 2027", "value": "GARCIA vs LÓPEZ (06/02)", "sub": "Tranh đai hạng bán trung tại Mỹ trên DAZN"},
        },
        "slots": [
            _slot("title", 0, [_url(BOX_GARCIA_1)], "BOXING NEWS", "Ryan Garcia và Teófimo López đồng ý thượng đài vào tháng 2 năm 2027"),
            _slot("title", 0, [_url(BOX_GARCIA_2)], "SECONDSOUT", "Cuộc đối đầu đỉnh cao giữa hai ngôi sao quyền anh hàng đầu nước Mỹ"),
            _slot("sentence", 1, [_url(BOX_GARCIA_1)], "BOXING NEWS", "Thỏa thuận tranh đai hạng bán trung đã hoàn tất các điều khoản cốt lõi"),
            _slot("sentence", 2, [_url(BOX_GARCIA_2)], "SECONDSOUT", "Las Vegas và New York là hai ứng viên hàng đầu cho đêm đại chiến"),
            _slot("sentence", 3, [_url(BOX_GARCIA_1)], "BOXING NEWS", "Phía đối thủ bắt buộc Jack Catterall đang yêu cầu WBA xem xét lại quyền lợi"),
            _slot("sentence", 4, [_url(BOX_GARCIA_2)], "SECONDSOUT", "Nhà phát sóng DAZN nỗ lực dàn xếp để trận đấu bom tấn diễn ra đúng hẹn"),
        ],
    },

    # 25 (Nam — MMA: HUYỀN THOẠI 52 TUỔI MIRKO CRO COP TÁI XUẤT SAU GẦN 8 NĂM VÌ ĐỘT QUỴ)
    {
        "id": 25,
        "art_id": "art_25",
        "group": "VÕ THUẬT MMA",
        "title": "Huyền thoại MMA Mirko Cro Cop tái xuất ở tuổi 52 gần tám năm sau cơn đột quỵ",
        "summary": (
            "Cộng đồng võ thuật tổng hợp vừa chấn động trước thông báo, rằng cựu ngôi sao UFC Mirko Cro Cop sẽ chính thức trở lại lồng bát giác vào đầu năm 2027 ở tuổi 52. "
            "Huyền thoại người Croatia từng buộc phải tuyên bố giải nghệ năm 2019 theo chỉ định y tế, sau khi trải qua cơn đột quỵ nguy hiểm suýt gây liệt nửa người. "
            "Theo xác nhận từ giải đấu Fight Nation Championship, Cro Cop sẽ lĩnh xướng sự kiện FNC 37 tại Munich, Đức ngày 6 tháng 2 năm 2027 trong trận gặp cựu vô địch hạng nặng Hatef Moeil. "
            "Nổi tiếng với những cú đá chân trái sấm sét trong 18 năm sự nghiệp, võ sĩ kỳ cựu khẳng định ông chưa từng ngừng tập luyện và muốn tự tay viết chương kết trọn vẹn cho sự nghiệp."
        ),
        "source": "BBC Sport / Croatia Week",
        "news_source": "BBC SPORT / CROATIA WEEK",
        "credit": "BBC SPORT / GIVEMESPORT / LOWKICKMMA",
        "stat_badges": {
            "3": {"label": "SỰ TRỞ LẠI KỲ LẠ", "value": "FNC 37 • MUNICH (06/02/2027)", "sub": "Cro Cop tái đấu Hatef Moeil ở tuổi 52"},
        },
        "slots": [
            _slot("title", 0, [_url(BBC_CROCOP_1)], "BBC SPORT", "Huyền thoại MMA Mirko Cro Cop trở lại thi đấu ở tuổi 52 sau gần tám năm nghỉ hưu"),
            _slot("title", 0, [_url(GMS_CROCOP_2)], "GIVEMESPORT", "Ngôi sao Croatia muốn tự viết chương cuối sự nghiệp trên sàn đấu FNC 37"),
            _slot("sentence", 1, [_url(LKM_CROCOP_3)], "LOWKICKMMA", "Thông báo tái xuất của Cro Cop gây bất ngờ lớn cho làng võ thuật thế giới"),
            _slot("sentence", 2, [_url(GMS_CROCOP_2)], "GIVEMESPORT", "Ông từng phải dừng thi đấu năm 2019 sau biến cố đột quỵ nghiêm trọng"),
            _slot("sentence", 3, [_url(BBC_CROCOP_1)], "BBC SPORT", "Đối thủ của Cro Cop tại Munich là cựu vương hạng nặng Hatef Moeil"),
            _slot("sentence", 4, [_url(LKM_CROCOP_3)], "LOWKICKMMA", "Người hâm mộ chờ đợi những cú đá chân trái thương hiệu trở lại sàn đấu"),
        ],
    },

    # 26 (100% Giọng Nữ — MỤC TIN VẮN CUỐI VIDEO: CÁC TIN THỂ THAO KHÁC)
    {
        "id": 26,
        "art_id": "art_26",
        "group": "CÁC TIN THỂ THAO KHÁC",
        "title": "Điểm nhanh các tin thể thao đáng chú ý khác",
        "voice_preset": "secondary",
        "summary": (
            "Tại đấu trường esports PUBG PGC 2026, nhà phát hành Krafton bất ngờ chi gói thưởng 100000 USD cho streamer, nhằm kích cầu người xem giữa làn sóng tẩy chay từ Việt Nam sau án phạt cặp đôi Himass và TanVuu. "
            "Ở Đại hội Thể thao toàn quốc 2026, hai đội nữ TP.HCM 1 và Khánh Hòa tạo nên kết quả hy hữu khi cùng nhận huy chương vàng duathlon tiếp sức. "
            "Thông số tổng thời gian của hai đội giống hệt nhau đến phần nghìn giây là 1 giờ 28 phút 38 giây 819. "
            "Tại vòng 10 Giải hạng Nhất quốc gia tối 2 tháng 12, Becamex TP.HCM thắng Quy Nhơn United 2-0 để san bằng mốc 23 điểm với đội đầu bảng Hưng Yên. "
            "Ở cặp đấu còn lại tại sân Bà Rịa, Bình Minh Sài Gòn hạ Thép Cần Thơ 2-0 trong trận cầu căng thẳng có hai thẻ đỏ phút bù giờ. "
            "Trên sân cỏ Ngoại hạng Anh cùng lượt đấu rạng sáng nay, chuỗi 11 trận toàn thắng của Bournemouth dừng lại sau trận hòa 0-0 trước Brighton, trong khi Hull City chia điểm 1-1 với Nottingham Forest nhờ phạt đền của Oli McBurnie. "
            "Tại giải snooker UK Championship, huyền thoại Ronnie O'Sullivan đánh bại Neil Robertson với tỷ số 6-3 để lần thứ 21 góp mặt ở vòng tứ kết. "
            "Ở giải bóng rổ nhà nghề Mỹ NBA, huấn luyện viên Darko Rajakovic của Toronto Raptors bị phạt 25000 USD vì vò nát bảng thống kê, đồng thời chỉ trích trọng tài sau trận thua Houston Rockets 114-119. "
            "Trong làng quyền anh hạng nặng, cựu vô địch thế giới Joseph Parker trải lòng từng nghĩ sự nghiệp chấm dứt, vì án cấm ba tháng do nhiễm chất cấm ngoài ý muốn trước trận gặp Daniel Dubois tháng 1 năm 2027. "
            "Tại Đông Nam Á, Phó Thủ tướng Malaysia yêu cầu thiết lập mức lương sàn khoảng 60 triệu đồng mỗi tháng cho tuyển thủ esports quốc gia, còn Celtic thắng ngược Dundee 3-1 ở giải Scotland. "
            "Khép lại bản tin, tài tử Hollywood Hugh Jackman chuẩn bị đầu tư vào câu lạc bộ Norwich City, còn cựu danh thủ phi tiêu 80 tuổi Bobby George đấu giá ngón chân ngâm rượu vodka để làm từ thiện."
        ),
        "source": "Tuổi Trẻ / Thanh Niên / BBC Sport / Sky Sports / ESPN",
        "news_source": "ĐIỂM ĐỌC TỔNG HỢP",
        "credit": "TUỔI TRẺ / BBC SPORT / SKY SPORTS",
        "stat_badges": {
            "1": {"label": "PUBG PGC 2026", "value": "CHI 100 NGHÌN USD KÍCH CẦU", "sub": "Krafton thưởng lớn cho streamer giữa bão tẩy chay"},
            "2": {"label": "KỶ LỤC HY HỮU", "value": "1H 28P 38,819 GIÂY", "sub": "TP.HCM 1 & Khánh Hòa cùng nhận HCV duathlon nữ"},
            "7": {"label": "UK CHAMPIONSHIP", "value": "O'SULLIVAN 6-3 ROBERTSON", "sub": "Lần thứ 21 vào tứ kết giải snooker danh giá"},
            "8": {"label": "ÁN PHẠT NBA", "value": "RAJAKOVIC PHẠT 25 NGHÌN USD", "sub": "Phản ứng dữ dội sau trận Raptors thua Rockets"},
        },
        "slots": [
            _slot("title", 0, [_url(TT_PUBG_STREAM)], "TUỔI TRẺ", "PUBG chi đậm cho streamer giữa làn sóng tẩy chay tại Việt Nam"),
            _slot("title", 0, [_url(TNT_OSULLIVAN)], "TNT SPORTS", "Ronnie O'Sullivan lần thứ 21 lọt vào tứ kết giải snooker UK Championship"),
            _slot("title", 0, [_url(BBC_JACKMAN)], "BBC SPORT", "Tài tử Hugh Jackman chuẩn bị đầu tư vào câu lạc bộ Norwich City"),
            # Câu 1: PUBG PGC 2026
            _slot("sentence", 1, [_url(TT_PUBG_STREAM)], "TUỔI TRẺ", "Krafton mở cuộc đua thưởng 100000 USD cho streamer đồng hành PGC 2026"),
            # Câu 2-3: Duathlon đồng HCV
            _slot("sentence", 2, [_url(TN_DUATHLON)], "THANH NIÊN", "Đội TP.HCM 1 và Khánh Hòa cùng nhận huy chương vàng duathlon tiếp sức nữ"),
            _slot("sentence", 3, [_url(TN_DUATHLON_2)], "THANH NIÊN", "Thông số hai đội bằng nhau đến phần nghìn giây trên đường đua Đại hội"),
            # Câu 4-5: Giải hạng Nhất
            _slot("sentence", 4, [_url(TT_HANGNHAT_BEC)], "TUỔI TRẺ", "Becamex TP.HCM thắng Quy Nhơn United 2-0 để bắt kịp Hưng Yên"),
            _slot("sentence", 5, [_url(TT_HANGNHAT_RED)], "TUỔI TRẺ", "Va chạm căng thẳng dẫn tới hai thẻ đỏ phút bù giờ tại sân Bà Rịa"),
            # Câu 6: Bournemouth & Hull City
            _slot("sentence", 6, [_url(SKY_HULL_FOREST), _ddgs("Bournemouth Brighton Premier League match")], "SKY SPORTS / BING SEARCH", "Bournemouth hòa Brighton 0-0 và Hull City chia điểm Nottingham Forest 1-1"),
            # Câu 7: Snooker Ronnie O'Sullivan
            _slot("sentence", 7, [_url(BBC_OSULLIVAN), _url(TNT_OSULLIVAN)], "BBC SPORT / TNT SPORTS", "Ronnie O'Sullivan vượt qua Neil Robertson 6-3 tại UK Championship"),
            # Câu 8: NBA Rajakovic
            _slot("sentence", 8, [_url(NBA_RAJAKOVIC)], "HIPTORO / NBA", "HLV Toronto Raptors Darko Rajakovic nhận án phạt 25000 USD từ NBA"),
            # Câu 9: Joseph Parker
            _slot("sentence", 9, [_url(BOX_PARKER)], "THE INDEPENDENT", "Cựu vương Joseph Parker trải lòng trước trận tranh đai gặp Daniel Dubois"),
            # Câu 10: Malaysia esports & Celtic
            _slot("sentence", 10, [_url(TT_MALAY_ESPORT), _url(BBC_CELTIC)], "TUỔI TRẺ / BBC SPORT", "Malaysia tăng lương tuyển thủ esports và Celtic thắng ngược Dundee 3-1"),
            # Câu 11: Hugh Jackman & Bobby George
            _slot("sentence", 11, [_url(BBC_JACKMAN), _ddgs("Bobby George darts player")], "BBC SPORT / BING SEARCH", "Tài tử Hugh Jackman nhắm đầu tư Norwich và câu chuyện đấu giá của Bobby George"),
        ],
    },
]
