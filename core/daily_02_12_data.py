# -*- coding: utf-8 -*-
"""
daily_02_12_data.py — Dữ liệu kịch bản & kế hoạch hình ảnh bản tin 16:9 ngày 02.12.2026
Tuân thủ quy chuẩn:
  - Mở đầu (00): Hiển thị Cyber Ribbon Wall (intro_mode='ribbon_wall') & Thoại Open-Loop Hook (22-28s, Zero-Spoiler)
  - 23 bản tin chính độc lập (01–23): 1 sự kiện / 1 vấn đề = 1 tin (Anti-Bundling), luân phiên Nam/Nữ
  - Mục 24 (CÁC TIN THỂ THAO KHÁC): 100% Giọng Nữ điểm nhanh 10 tin bên lề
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


# ── URL ảnh báo chí sạch gốc 01.12 – 02.12.2026 (Việt Nam & Thế giới) ──

# 1-2. CAHN 0-5 Kashiwa Reysol & HLV Mano Polking
VNE_CAHN_DUEL = "https://i1-thethao.vnecdn.net/2026/12/01/Screenshot-2026-12-01-at-19-09-8195-5186-1796127113.png?w=0&h=0&q=100&dpr=2&fit=crop&s=ToHtLOKYQTgyKPAuAmt59A"
AFC_CAHN_MATCH = "https://www.the-afc.com/image/2026-27_ACL_Elite/Matches/League_Stage/East/MD6/Kashiwa_Reysol-Cong_An_Ha_Noi/Match/Kashiwa-Cong-1.jpg?w=1200&q=80"
VNE_CAHN_PLAYERS = "https://i1-thethao.vnecdn.net/2026/12/01/Screenshot-2026-12-01-at-19-08-1177-9671-1796127113.png?w=0&h=0&q=100&dpr=2&fit=crop&s=c3vAyFklMmdYwO0kEqC2Hw"
DT_CAHN_2 = "https://cdnphoto.dantri.com.vn/zMk4Ij0ixPTjR8QYMAClgSczPdM=/2026/12/01/cahn1aseanfootball1-12-26-1796129102603.jpeg"
TT_CAHN_MATCH = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/1/dm20261201185143001-1796125990430170201798.jpg"
TT_CAHN_3 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/1/base64-17961351290241387554858.jpeg"
TN_CAHN_HOPE_1 = "https://images2.thanhnien.vn/528068263637045248/2026/12/1/21b-online-1796139488019741206363.jpg"
TN_CAHN_HOPE_2 = "https://images2.thanhnien.vn/528068263637045248/2026/12/1/clb-cahn-1796125310575646326754.jpeg"
TN_CAHN_HOPE_3 = "https://images2.thanhnien.vn/528068263637045248/2026/12/1/clb-cahn-1-17961253105291147328475.jpeg"
TT_POLKING_1 = "https://cdn2.tuoitre.vn/471584752817336320/2026/11/24/polking-17955325937271066401121-180-485-1219-2147-crop-17955328104571669048428.jpg"
TT_RATCHABURI_BG = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/1/edit-ratchaburi-beijing-1-1796139296521911328768.jpeg"
TT_POHANG_SHANGHAI = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/1/edit-pohang-shanghai-2-17961321531171170998979.jpeg"

# 3. CLB nữ TP.HCM vô địch Đại hội TDTT 2026 (cú ăn ba)
TN_NUTPHCM_1 = "https://images2.thanhnien.vn/528068263637045248/2026/12/1/20a-online-1796139487953690293955.jpg"
TN_NUTPHCM_KIMCHI = "https://images2.thanhnien.vn/528068263637045248/2026/12/1/kim-chi-thanh-tuan-01-1796136125136161533737.jpg"
TN_NUTPHCM_CUP = "https://images2.thanhnien.vn/528068263637045248/2026/12/1/clb-nu-tphcm-vo-dich-thanh-tuan1-1796135946118535778902.jpg"
TN_NUTPHCM_HUYNHNHU = "https://images2.thanhnien.vn/528068263637045248/2026/12/1/ck-dh-bong-da-nu-clb-tphcm-vs-thai-nguyen-tuan-tran4-17961282651091233198875.jpg"
TT_KIMTHANH_1 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/1/khoi1702-2-17961439150651497678271.jpg"
TT_KIMTHANH_2 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/1/khoi1736-17961365410361351318736.jpg"

# 4. Bóng đá nam U21 Đại hội TDTT 2026
TT_U21_SLNA = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/1/u21-slna-17961305148491832069165.jpeg"
TT_U21_2 = "https://cdn2.tuoitre.vn/471584752817336320/2026/11/26/ark4881-1795699520043823641202-120-0-1720-2560-crop-1795699806530903692848.jpg"
TT_U21_COACH = "https://cdn2.tuoitre.vn/471584752817336320/2026/11/30/17958694862885802257697912860210g598216832735695173158b2e675e043df35f5cd65959ee85c3f-1796041384041947132493-46-319-848-1602-crop-179604597072937891068.jpg"
VFF_U21_1 = "https://www.vff.org.vn/wp-content/uploads/2023/09/DA-TH-SLNA-3-e1695818938249.jpg"
VFF_U21_2 = "https://www.vff.org.vn/wp-content/uploads/2023/09/DA-TH-SLNA-2-e1695818929391.jpg"

# 5. Điền kinh Đại hội TDTT 2026 (Nguyễn Thị Oanh, Lê Thị Cẩm Tú, Lê Tú Chinh, tổng sắp)
DT_OANH_1 = "https://cdnphoto.dantri.com.vn/QpixqFXLdiBMmhy2uMQknN7MKHY=/2026/12/01/lethioanh2quyluong1-12-26-1796113104719.jpeg"
DT_CAMTU_1 = "https://cdnphoto.dantri.com.vn/oYT8SShRU2909F-G-_U9YczFQho=/2026/12/01/camtu2quyluong1-12-26-1796113103219.jpeg"
VNE_CAMTU_1 = "https://i1-thethao.vnecdn.net/2026/12/01/DONG3637-JPG-1796113888-1796114074.jpg?w=1200&h=0&q=100&dpr=1&fit=crop&s=-OhbwElBThjaGcExrrUKsw"
VNE_CAMTU_2 = "https://i1-thethao.vnecdn.net/2026/12/01/DONG3674-JPG-1796113888-1796114074.jpg?w=1200&h=0&q=100&dpr=1&fit=crop&s=4_x1P0RtUIb5oECWzhHhtA"
TT_DIENKINH_1 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/1/dien-kinh-dai-hoi-the-thao-toan-quoc-2026-1796136635606144576972.jpeg"
TT_OANH_2 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/1/nguyen-thi-oanh-dien-kinh-dai-hoi-the-thao-toan-quoc-2-1796097134819864253429-102-56-1067-1601-crop-17960980900811024864440.jpeg"
TT_TUCHINH_1 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/1/le-tu-chinh-dien-kinh-dai-hoi-the-thao-toan-quoc-1-17961076838671758996413.jpg"
TT_TUCHINH_2 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/1/le-tu-chinh-dien-kinh-dai-hoi-the-thao-toan-quoc-2-17961076838632127602853.jpg"

# 6. Phạm Quang Huy 5 HCV bắn súng
TN_PQH_1 = "https://images2.thanhnien.vn/528068263637045248/2026/12/1/tnw-00-pham-quang-huy-qv-17961056294391760424241.jpg"
TN_PQH_2 = "https://images2.thanhnien.vn/528068263637045248/2026/12/1/tnw-pham-quang-huy-qv2-17961055349651892565012.jpeg"
TN_PQH_3 = "https://images2.thanhnien.vn/528068263637045248/2026/12/1/tnw-pham-quang-huy-qv-17961055349121800057224.jpg"

# 7. Quần vợt TP.HCM 5/7 HCV & Lý Hoàng Nam Pickleball
TN_TENNIS_1 = "https://images2.thanhnien.vn/528068263637045248/2026/12/1/tnw-1796099887726495148892215585366649514889221558536660a9e02912410cfd297a6f8c6dce5c213-179610005105435240722.jpg"
TN_TENNIS_2 = "https://images2.thanhnien.vn/528068263637045248/2026/12/1/tnw-17960998876324951488922155853666495148892215585366609b8b6e3abbfd61c14b4ebe51203661d-17961000510281330940936.jpg"
TN_TENNIS_3 = "https://images2.thanhnien.vn/528068263637045248/2026/12/1/93132375515901698162763051817501189201682284n-17961000482781891710657.jpg"
DT_LHN_PICKLE_1 = "https://cdnphoto.dantri.com.vn/jc-b7cOOVSg1A68nkr54e7T5Ah8=/2026/12/01/93435555246311750737825643398476150996910592n-194743-1796004802947-17960048034632017721124-edited-1796100890873.jpg"
DT_LHN_PICKLE_2 = "https://cdnphoto.dantri.com.vn/m6FqyxXdI7phIPnzg6h2YvV6WeM=/2026/04/02/danh-bai-top-4-the-gioi-ly-hoang-nam-tien-vao-tu-ket-don-nam-ppa-hanoi-cup-1775108339033.jpg"

# 8. Bóng chuyền nữ Quân Đội ngược dòng 3-2 Hà Nội
TT_BCQD_1 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/1/quan-doi-ha-noi-bong-chuyen-nu-dai-hoi-the-thao-toan-quoc-17961381549521769984039.jpg"
TT_BCQD_2 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/1/bong-chuyen-nu-quan-doi-dai-hoi-the-thao-toan-quoc--17961381549561272466208.jpg"

# 9. Nguyễn Xuân Son hạng 28 Quả Bóng Vàng châu Á
VNE_XUANSON_1 = "https://i1-thethao.vnecdn.net/2026/12/01/1787149520270-g285066798075390-8543-8178-1796139019.jpg?w=1200&h=675&q=100&dpr=1&fit=crop&s=hRNgrP6Vk2A_SEwLwfJgdQ"
VNE_XUANSON_2 = "https://i1-thethao.vnecdn.net/2026/12/01/Xua-n-Son-2446-1796139019.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=lRN2stpJXO7z58SQG-EoUQ"
LALSACE_LEEKANGIN = "https://cdn-s-www.lalsace.fr/images/68740E0B-A44F-4D09-AB3B-958BE0BC39D4/NW_raw/lee-kang-in-s-est-illustre-lors-de-ses-derniers-matches-avec-le-psg-photo-sipa-1698943519.jpg"

# 10. Lê Quang Liêm Top 15 FIDE
TT_LQL_1 = "https://cdn2.tuoitre.vn/471584752817336320/2026/11/19/556608514851731a7eafek-179505143142017317748.jpg"
TT_LQL_2 = "https://cdn2.tuoitre.vn/471584752817336320/2026/11/26/quangliem-17956670108902055207372-35-31-1557-2465-crop-17956670715181656807905.jpg"

# 11. Trần Quyết Chiến World Cup billiards Hurghada
TN_TQC_1 = "https://images2.thanhnien.vn/528068263637045248/2024/11/26/z598921124369876640fdbdb0aeed427ab0fd3f78e8bdf-17326086106331119729706.jpg"
TN_TQC_2 = "https://images2.thanhnien.vn/528068263637045248/2026/12/1/a75q1134-17961371118772090126355.jpeg"
TN_TQC_3 = "https://images2.thanhnien.vn/528068263637045248/2025/12/27/z7372274774877aa1d7f6858df88394b1b9b545f4531a2-1766873752766941225615.jpg"

# 12-13. Man Utd sa thải Jason Wilcox & Siêu máy tính dự đoán xuống hạng
TN_WILCOX_1 = "https://images2.thanhnien.vn/528068263637045248/2026/12/1/jason-wilcox-trai-17961316607391589158957.jpg"
TN_POCH_1 = "https://images2.thanhnien.vn/528068263637045248/2026/12/1/hlv-pochettino--17961316607101025306983.jpg"
VNE_WILCOX_BERRADA = "https://i1-thethao.vnecdn.net/2026/12/01/berrada-wilcox-1796132323-8248-1796132327.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=d4TJyqtQg6ggGbfsKo1Y7Q"
SKY_WILCOX_1 = "https://e0.365dm.com/26/10/1920x1080/skysports-jason-wilcox_7376908.jpg?20261014154108"
SKY_WILCOX_2 = "https://e0.365dm.com/26/12/1600x900/skysports-man-utd-jason-wilcox_7421468.jpg?20261201142104"
VNE_MU_PC_1 = "https://i1-thethao.vnecdn.net/2026/12/01/pochettino-1796134832-3763-1796134956.webp?w=1200&h=675&q=100&dpr=1&fit=crop&s=4xCJ-JqrXqOHDfmkwx_xVA"
VNE_MU_PC_2 = "https://i1-thethao.vnecdn.net/2026/12/01/Pochettino-1796134773-5570-1796134956.webp?w=1020&h=0&q=100&dpr=1&fit=crop&s=qz53PGc7l1QRPKH_sdRQkA"
VNE_MU_DOWN = "https://i1-thethao.vnecdn.net/2026/12/02/ap26332614378843-1796151638-5886-1796152223.jpg?w=1200&h=675&q=100&dpr=1&fit=crop&s=CcRLRiF1KqeIo58C_sRfNg"
DT_MU_CUIDAU = "https://cdnphoto.dantri.com.vn/R-7aWTyOWB5zSgjQrJWAml0x7iQ=/2026/12/01/man-utd-cui-dau-01445518-edited-1796111017951.jpg"
ESPN_MU_REL = "https://a3.espncdn.com/combiner/i?img=%2Fphoto%2F2026%2F1130%2Fr1753741_1296x729_16%2D9.jpg"

# 14. Coventry 2-0 Ipswich
SKY_COV_1 = "https://e0.365dm.com/26/12/1920x1080/skysports-coventry-ipswich_7421855.jpg?20261201224818"
BBC_COV_1 = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/4724/live/8ef8fd30-edd7-11f1-99b6-a35a62fa4264.jpg"
BBC_COV_2 = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/6db3/live/7e4f8f40-eddb-11f1-88eb-472c1e180078.jpg"
BBC_LAMPARD = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/b970/live/00eafe50-edda-11f1-99b6-a35a62fa4264.jpg"

# 15. VAR tranh cãi (Maresca, Arteta) & Thí điểm EFL Trophy
BBC_ARTETA_1 = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/0a18/live/cce248b0-eda3-11f1-99a1-253766e7ad8b.jpg"
BBC_MARESCA_1 = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/82c6/live/4fb77720-ed7b-11f1-99a1-253766e7ad8b.jpg"
BBC_VAR_CHALL = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/c317/live/35c6ade0-ed6c-11f1-ae3c-8f16736f1535.jpg"
VNE_VAR_1 = "https://i1-thethao.vnecdn.net/2026/12/01/Gyokeres-1796093138-4493-1796093931.webp?w=1020&h=0&q=100&dpr=1&fit=crop&s=Qm9ZV4n5RgZEEgA9rU2WAA"

# 16. Neymar & Mbappé PSG
BBC_NEYMAR_PSG = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/73b2/live/5b2dbfc0-ede3-11f1-8049-f549515279cb.jpg"

# 17. Chelsea Alonso/Fofana & Real Madrid Mourinho/Bellingham
TN_CHELSEA_1 = "https://images2.thanhnien.vn/528068263637045248/2026/12/1/21a-online-179613633906860551080.jpg"
BBC_CHELSEA_FOFANA = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/dc83/live/ae099bf0-eda8-11f1-8bcf-db2bf2d90500.jpg"
BBC_MOURINHO_BELL = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/8d45/live/840052c0-eda0-11f1-b42b-bf3e2a1d8570.jpg"

# 18. U17 World Cup 2026 vòng 1/8 & ẩu đả Croatia - Uruguay
DT_U17_1 = "https://cdnphoto.dantri.com.vn/zSx8gvhUnXP8TUC_IoHuNBHPSdM=/2026/12/02/u17wc2fifa1-12-26-cropped-1796149047367.jpg"
DT_U17_2 = "https://cdnphoto.dantri.com.vn/u8aJW_nSyIfyrOx5zryAU7tfbRY=/2026/12/02/u17wc3fifa1-12-26-cropped-1796149266798.jpg"
VNE_U17_JPN = "https://i1-thethao.vnecdn.net/2026/12/01/hydp3xdaoae5qnh-jpeg-179614035-1490-9009-1796140406.jpg?w=1200&h=675&q=100&dpr=1&fit=crop&s=NPl50xTQ9kCG02VavfJ_cw"
TT_U17_MALI = "https://cdn2.tuoitre.vn/471584752817336320/2026/11/26/edit-u17-mali-4-1795660601639908614832.jpeg"
TT_U17_JPN = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/1/edit-u17-nhat-ban-1-17961379916551729097823.jpeg"

# 19. Vòng loại World Cup nữ 2027 (Anh 4-0 Ukraine, Na Uy 2-1 Xứ Wales)
SKY_ENG_W = "https://e1.365dm.com/26/12/1920x1080/skysports-georgia-stanway-england_7421688.jpg?20261201185320"
BBC_ENG_W = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/49c3/live/d5f2b8e0-eddf-11f1-9e92-19e263d659ed.jpg"
SKY_NOR_W = "https://e2.365dm.com/26/12/1920x1080/skysports-norway-womens-world-cup_7421994.jpg?20261201234119"
BBC_IRE_W = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/ab7a/live/e01f52a0-edc7-11f1-b7a3-452f692948d0.jpg"
BBC_SWE_W = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/47c8/live/5cac2ac0-edd5-11f1-99a1-253766e7ad8b.jpg"

# 20. MLB Lockout
ESPN_MLB_1 = "https://a2.espncdn.com/combiner/i?img=%2Fphoto%2F2026%2F1201%2Fr1753980_1296x729_16%2D9.jpg"
ESPN_MLB_2 = "https://a3.espncdn.com/combiner/i?img=%2Fphoto%2F2026%2F1201%2Fr1753814_1296x729_16%2D9.jpg"
ESPN_MLB_3 = "https://a3.espncdn.com/combiner/i?img=%2Fphoto%2F2026%2F1129%2Fr1753220_1296x729_16%2D9.jpg"

# 21-22. Bơi lội Lani Pallister & MMA Nhật Bản
AUS_SWIM_PODIUM = "https://news.cgtn.com/news/2023-07-30/Chinese-swimmers-break-Asian-records-at-World-Aquatics-Championships-1lR7ycEFSuI/img/444bcc36748d456b8bea715c53408620/444bcc36748d456b8bea715c53408620.jpeg"
BBC_MMA_1 = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/6b8b/live/c264abc0-ed9a-11f1-ab94-57f965707d21.png"
RIZIN_RING = "https://d1uzk9o9cg136f.cloudfront.net/f/16782696/rc/2023/04/10/45dc003e8e0e2a535da9dc6d6ed5fcd975426d64_xlarge.jpg"

# 23. NFL Haloti Ngata qua đời
ESPN_NGATA_1 = "https://a2.espncdn.com/combiner/i?img=%2Fphoto%2F2014%2F0823%2Fnfl_a_ngata_mb_1296x729.jpg"
BBC_NGATA_1 = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/1b37/live/5c7f6c80-ed74-11f1-85fa-2f5ea19ff05f.jpg"

# 24. Mục Các tin thể thao khác
TN_KIET_1 = "https://images2.thanhnien.vn/528068263637045248/2026/12/1/kiet-1-1796098387066660901342.jpeg"
TN_KIET_2 = "https://images2.thanhnien.vn/528068263637045248/2026/12/1/kiet-2-1796098466975420820074.jpeg"
TT_PUBG_NEW = "https://cdn2.tuoitre.vn/471584752817336320/2026/9/24/edit-pubg-gamer-1790215221524699102044-1790217377710814699659.jpeg"
TT_LLH_1 = "https://cdn2.tuoitre.vn/471584752817336320/2026/10/6/lai-ly-huynh-ngu-duong-boi-2-17723556480921699572068-17912710112441764723885.jpg"
VNE_CARLSEN = "https://i1-thethao.vnecdn.net/2026/12/01/carlsen-sindarov-1796123693-1224-1796123750.jpg?w=1200&h=675&q=100&dpr=1&fit=crop&s=zYRitd66unP9IFiYOA6RRQ"
BBC_PANTHERS = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/3e74/live/ff980830-ed7b-11f1-99b6-a35a62fa4264.jpg"
SKY_WOODS_1 = "https://e1.365dm.com/26/12/1920x1080/skysports-tiger-woods-hero-world-challenge_7421567.jpg?20261201162431"
SKY_WOODS_2 = "https://e2.365dm.com/26/12/1920x1080/skysports-tiger-woods-golf_7421537.jpg?20261201154904"
BBC_LITTLER = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/3cf7/live/039a9920-ed86-11f1-bf9c-c38b45a8293b.jpg"
SKY_ALLEN = "https://e1.365dm.com/26/12/1920x1080/skysports-mark-allen-snooker_7421604.jpg?20261201173957"
SKY_BOXING = "https://e0.365dm.com/26/12/1920x1080/skysports-dubois-kabayel_7421920.jpg?20261201223213"
BBC_KENYA = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/0cb4/live/bbe154a0-ed96-11f1-ab94-57f965707d21.jpg"


# ── INTRO PHƯƠNG ÁN 1 (RIBBON WALL + OPEN-LOOP HOOK ZERO-SPOILER) ──
INTRO_DATA: Dict[str, Any] = {
    "id": 0,
    "art_id": "intro_00",
    "group": "TÂM ĐIỂM THỂ THAO 02.12.2026",
    "title": "",
    "hide_title": True,
    "intro_mode": "ribbon_wall",
    "open_loop": True,
    "summary": (
        "Hàng loạt biến cố bất ngờ vừa làm chao đảo thể thao Việt Nam và thế giới trong bản tin Điểm Đọc ngày 2 tháng 12. "
        "Trên đất Nhật Bản, một tấm thẻ đỏ sớm đã đẩy Công an Hà Nội vào kịch bản nghiệt ngã tại Cúp C1 châu Á, trong khi ngôi hậu bóng đá nữ Đại hội phải định đoạt trên chấm luân lưu cân não. "
        "Ở châu Âu, thượng tầng Manchester United vừa rơi thêm một chiếc ghế quyền lực giữa báo động xuống hạng, còn Neymar bất ngờ hé lộ góc khuất với Kylian Mbappé. "
        "Chuyện gì đã thực sự diễn ra, mời quý vị cùng đi ngay vào từng diễn biến chi tiết."
    ),
    "source": "Thanh Niên / VnExpress / Tuổi Trẻ / Dân Trí / BBC Sport / ESPN / Sky Sports / The Guardian",
    "news_source": "VIỆT NAM & THẾ GIỚI",
    "credit": "ĐIỂM ĐỌC TỔNG HỢP",
    "hide_date_chip": False,
    "post_pause_sec": 0.75,
    "voice_preset": "mixed",
    "voice_segments": [
        {
            "voice_preset": "secondary",
            "text": "Hàng loạt biến cố bất ngờ vừa làm chao đảo thể thao Việt Nam và thế giới trong bản tin Điểm Đọc ngày 2 tháng 12.",
        },
        {
            "voice_preset": "primary",
            "text": "Trên đất Nhật Bản, một tấm thẻ đỏ sớm đã đẩy Công an Hà Nội vào kịch bản nghiệt ngã tại Cúp C1 châu Á, trong khi ngôi hậu bóng đá nữ Đại hội phải định đoạt trên chấm luân lưu cân não.",
        },
        {
            "voice_preset": "secondary",
            "text": "Ở châu Âu, thượng tầng Manchester United vừa rơi thêm một chiếc ghế quyền lực giữa báo động xuống hạng, còn Neymar bất ngờ hé lộ góc khuất với Kylian Mbappé.",
        },
        {
            "voice_preset": "primary",
            "text": "Chuyện gì đã thực sự diễn ra, mời quý vị cùng đi ngay vào từng diễn biến chi tiết.",
            "pre_pause_sec": 0.35,
            "is_bridge": True,
        },
    ],
    "stat_badges": {
        "1": {"label": "BẢN TIN NGÀY 02.12", "value": "BIẾN ĐỘNG DỮ DỘI 24 GIỜ QUA"},
        "2": {"label": "VIỆT NAM & CHÂU Á", "value": "BIẾN CỐ ĐẤT NHẬT • ĐẠI HỘI TDTT 2026"},
        "3": {"label": "BÓNG ĐÁ CHÂU ÂU", "value": "CHAO ĐẢO OLD TRAFFORD • GÓC KHUẤT PSG"},
    },
    "slots": [
        # Câu 1 (1 ảnh tâm điểm mở màn)
        _slot("sentence", 1, [_url(AFC_CAHN_MATCH)], "AFC", "Bức tranh thể thao Việt Nam và thế giới dậy sóng sáng 2 tháng 12"),
        # Câu 2 (2 ảnh tâm điểm Việt Nam — Giấu kết quả)
        _slot("sentence", 2, [_url(VNE_CAHN_DUEL)], "VNEXPRESS / AFC", "Biến cố trên đất Nhật Bản ở lượt trận thứ sáu AFC Champions League Elite"),
        _slot("sentence", 2, [_url(TN_NUTPHCM_1)], "THANH NIÊN", "Trận chung kết bóng đá nữ Đại hội Thể thao toàn quốc kéo tới loạt luân lưu"),
        # Câu 3 (2 ảnh tâm điểm Quốc tế — Giấu kết quả)
        _slot("sentence", 3, [_url(TN_WILCOX_1)], "THANH NIÊN / GETTY", "Biến động thượng tầng tiếp theo tại câu lạc bộ Manchester United"),
        _slot("sentence", 3, [_url(BBC_NEYMAR_PSG)], "BBC SPORT", "Neymar bất ngờ lên tiếng về rạn nứt với Kylian Mbappé thời còn ở PSG"),
    ],
}


NEWS_SPECS: List[Dict[str, Any]] = [
    # 01 (Nam — CAHN THUA ĐẬM 0-5 TRÊN SÂN KASHIWA REYSOL)
    {
        "id": 1,
        "art_id": "art_01",
        "group": "AFC CHAMPIONS LEAGUE ELITE",
        "title": "CAHN thảm bại 0-5 trên sân Kashiwa Reysol sau tấm thẻ đỏ phút 21",
        "summary": (
            "Chuyến làm khách của câu lạc bộ Công an Hà Nội trước á quân Nhật Bản Kashiwa Reysol tối 1 tháng 12 tại lượt trận thứ sáu AFC Champions League Elite đã khép lại với thất bại đậm nhất từ đầu giải 0-5. "
            "Bước ngoặt nghiệt ngã ập đến ngay ở phút 21 khi hậu vệ Hoàng Văn Toản nhận thẻ đỏ trực tiếp vì pha kéo ngã cầu thủ chủ nhà trước vòng cấm. "
            "Chơi thiếu người và sứt mẻ lực lượng khi thiếu nhiều trụ cột, đội bóng ngành công an nhanh chóng vỡ trận trước các bàn thắng của Yusuke Segawa, Yusei Yamanouchi, Keito Endo và cú đúp của Mao Hosoya. "
            "Trắng tay rời Nhật Bản, Công an Hà Nội vẫn giậm chân ở 7 điểm và tụt xuống vị trí thứ 11 trên bảng xếp hạng khu vực miền Đông."
        ),
        "source": "VnExpress / Dân Trí / Tuổi Trẻ",
        "news_source": "VNEXPRESS / DÂN TRÍ",
        "credit": "DÂN TRÍ / AFC",
        "stat_badges": {
            "1": {"label": "CÚP C1 CHÂU Á", "value": "KASHIWA 5-0 CAHN", "sub": "Thất bại đậm nhất của đại diện Việt Nam"},
            "2": {"label": "BƯỚC NGOẶT TRẬN ĐẤU", "value": "THẺ ĐỎ PHÚT 21", "sub": "Hoàng Văn Toản bị truất quyền thi đấu"},
            "4": {"label": "BẢNG XẾP HẠNG ĐÔNG Á", "value": "CAHN HẠNG 11 (7 ĐIỂM)", "sub": "Cách nhóm Top 8 chưa xa sau 6 lượt"},
        },
        "slots": [
            _slot("title", 0, [_url(VNE_CAHN_DUEL)], "VNEXPRESS / AFC", "Công an Hà Nội chịu thất bại 0-5 trên sân Kashiwa Reysol tối 1 tháng 12"),
            _slot("title", 0, [_url(DT_CAHN_2)], "DÂN TRÍ / ASEAN FOOTBALL", "Đoàn quân của huấn luyện viên Mano Polking gặp khó trước sức ép từ đại diện Nhật Bản"),
            _slot("sentence", 1, [_url(TT_CAHN_MATCH)], "TUỔI TRẺ / AFC", "Trận đấu lượt thứ sáu AFC Champions League Elite tại sân Sankyo Frontier Kashiwa"),
            _slot("sentence", 2, [_url(TT_CAHN_3)], "TUỔI TRẺ / AFC", "Hoàng Văn Toản nhận thẻ đỏ trực tiếp ở phút 21 khiến thế trận đảo chiều"),
            _slot("sentence", 3, [_url(AFC_CAHN_MATCH)], "AFC", "Mao Hosoya lập cú đúp cùng các pha lập công của Segawa, Yamanouchi và Endo"),
            _slot("sentence", 4, [_url(VNE_CAHN_PLAYERS)], "VNEXPRESS / AFC", "Công an Hà Nội tạm giữ 7 điểm và xếp thứ 11 khu vực miền Đông sau lượt sáu"),
        ],
    },

    # 02 (Nữ — HLV POLKING LÊN TIẾNG & CỤC DIỆN ĐI TIẾP CỦA CAHN)
    {
        "id": 2,
        "art_id": "art_02",
        "group": "AFC CHAMPIONS LEAGUE ELITE",
        "title": "HLV Mano Polking khẳng định CAHN vẫn nắm quyền tự quyết vào vòng 1/8",
        "summary": (
            "Phát biểu sau trận thua nặng nề trên đất Nhật Bản, huấn luyện viên Mano Polking không trách móc học trò mà khẳng định câu lạc bộ Công an Hà Nội vẫn phải ngẩng cao đầu hướng về phía trước. "
            "Chiến lược gia mang hai dòng máu Brazil và Đức nhấn mạnh cơ hội lọt vào Top 8 khu vực miền Đông vẫn hoàn toàn nằm trong tầm kiểm soát của đội bóng ngành công an. "
            "Cục diện bảng đấu bất ngờ ủng hộ đại diện Việt Nam khi ngay cùng lượt trận tối 1 tháng 12, đối thủ xếp thứ tám là Bắc Kinh Quốc An để thua Ratchaburi 0-1 ngay trên sân nhà, giữ nguyên cách biệt 7 điểm bằng với Công an Hà Nội. "
            "Ở hai lượt cuối đầu năm 2027, thầy trò ông Polking sẽ có trận quyết đấu trực tiếp gặp Bắc Kinh Quốc An tại sân Hàng Đẫy và chạm trán Johor Darul Ta'zim để tự định đoạt tấm vé đi tiếp."
        ),
        "source": "Thanh Niên / Tuổi Trẻ",
        "news_source": "THANH NIÊN / TUỔI TRẺ",
        "credit": "THANH NIÊN / CLB CAHN",
        "stat_badges": {
            "2": {"label": "MỤC TIÊU VÒNG KNOCK-OUT", "value": "CÒN QUYỀN TỰ QUYẾT", "sub": "Top 8 miền Đông giành vé vào vòng 1/8"},
            "3": {"label": "CỤC DIỆN HỖ TRỢ", "value": "BẮC KINH THUA 0-1", "sub": "CAHN cùng có 7 điểm với đội hạng 8"},
        },
        "slots": [
            _slot("title", 0, [_url(TT_POLKING_1)], "TUỔI TRẺ", "Huấn luyện viên Mano Polking tin tưởng vào cơ hội đi tiếp của Công an Hà Nội"),
            _slot("title", 0, [_url(TN_CAHN_HOPE_1)], "THANH NIÊN / CLB CAHN", "Đội bóng ngành công an cần sốc lại tinh thần cho hai lượt cuối vòng phân hạng"),
            _slot("sentence", 1, [_url(TN_CAHN_HOPE_2)], "THANH NIÊN / CLB CAHN", "Ông Polking động viên học trò ngẩng cao đầu sau chuyến làm khách tại Nhật Bản"),
            _slot("sentence", 2, [_url(TN_CAHN_HOPE_3)], "THANH NIÊN / CLB CAHN", "Mục tiêu Top 8 miền Đông vẫn mở rộng với thầy trò huấn luyện viên Polking"),
            _slot("sentence", 3, [_url(TT_RATCHABURI_BG)], "TUỔI TRẺ / RATCHABURI", "Bắc Kinh Quốc An thua Ratchaburi 0-1 khiến cuộc đua Top 8 thêm rộng mở"),
            _slot("sentence", 4, [_url(TT_POLKING_1)], "TUỔI TRẺ", "Cuộc tiếp đón Bắc Kinh Quốc An tại Hàng Đẫy đầu năm 2027 mang tính chất chung kết"),
        ],
    },

    # 03 (Nam — CLB NỮ TP.HCM VÔ ĐỊCH ĐẠI HỘI TDTT 2026, LẬP CÚ ĂN BA LỊCH SỬ)
    {
        "id": 3,
        "art_id": "art_03",
        "group": "ĐẠI HỘI THỂ THAO TOÀN QUỐC 2026",
        "title": "Huỳnh Như và Kim Thanh giúp nữ TP.HCM vô địch Đại hội, lập cú ăn ba lịch sử",
        "summary": (
            "Tối 1 tháng 12 trên sân vận động Bà Rịa, trận chung kết môn bóng đá nữ Đại hội Thể thao toàn quốc 2026 giữa câu lạc bộ nữ TP.HCM và Thái Nguyên diễn ra nghẹt thở khi hai đội hòa nhau 0-0 suốt 90 phút chính thức. "
            "Bước vào loạt sút luân lưu định mệnh, thủ môn kỳ cựu Trần Thị Kim Thanh hóa người hùng với hai pha bay người cản phá xuất sắc trước các chân sút đối phương. "
            "Ngay sau đó, đội trưởng Huỳnh Như lạnh lùng thực hiện thành công quả đá quyết định, ấn định chiến thắng 4-2 giúp bóng đá nữ TP.HCM giành tấm huy chương vàng Đại hội sau tám năm chờ đợi. "
            "Chiến công này giúp cô trò huấn luyện viên Đoàn Thị Kim Chi hoàn tất cú ăn ba danh hiệu quốc nội lịch sử trong năm 2026 gồm giải vô địch quốc gia, Cúp quốc gia và Đại hội Thể thao toàn quốc."
        ),
        "source": "Thanh Niên / Tuổi Trẻ",
        "news_source": "THANH NIÊN / TUỔI TRẺ",
        "credit": "THANH NIÊN / TUẤN TRẦN",
        "stat_badges": {
            "2": {"label": "CHUNG KẾT BÀ RỊA", "value": "TP.HCM 0-0 (4-2 PEN)", "sub": "Kim Thanh cản phá xuất sắc 2 lượt luân lưu"},
            "4": {"label": "CỘT MỐC LỊCH SỬ", "value": "CÚ ĂN BA QUỐC NỘI", "sub": "VĐQG + Cúp Quốc gia + HCV Đại hội 2026"},
        },
        "slots": [
            _slot("title", 0, [_url(TN_NUTPHCM_1)], "THANH NIÊN", "Câu lạc bộ nữ TP.HCM đăng quang huy chương vàng bóng đá nữ Đại hội 2026"),
            _slot("title", 0, [_url(TN_NUTPHCM_HUYNHNHU)], "THANH NIÊN / TUẤN TRẦN", "Đội trưởng Huỳnh Như thực hiện thành công quả luân lưu quyết định chức vô địch"),
            _slot("sentence", 1, [_url(TT_KIMTHANH_2)], "TUỔI TRẺ / KHÔI NGUYÊN", "Trận chung kết với Thái Nguyên diễn ra giằng co suốt 90 phút trên sân Bà Rịa"),
            _slot("sentence", 2, [_url(TT_KIMTHANH_1)], "TUỔI TRẺ / KHÔI NGUYÊN", "Thủ môn Trần Thị Kim Thanh tỏa sáng rực rỡ trên chấm luân lưu 11 mét"),
            _slot("sentence", 3, [_url(TN_NUTPHCM_CUP)], "THANH NIÊN / THANH TUẤN", "Nữ TP.HCM đòi lại ngôi hậu Đại hội sau tám năm chờ đợi"),
            _slot("sentence", 4, [_url(TN_NUTPHCM_KIMCHI)], "THANH NIÊN / THANH TUẤN", "Huấn luyện viên Đoàn Thị Kim Chi cùng học trò hoàn tất cú ăn ba lịch sử"),
        ],
    },

    # 04 (Nữ — BÓNG ĐÁ NAM ĐẠI HỘI TDTT 2026: U21 TP.HCM BỊ LOẠI, XÁC ĐỊNH 4 ĐỘI BÁN KẾT)
    {
        "id": 4,
        "art_id": "art_04",
        "group": "ĐẠI HỘI THỂ THAO TOÀN QUỐC 2026",
        "title": "Chủ nhà U21 TP.HCM bị loại sớm, xác định đủ 4 đội vào bán kết bóng đá nam",
        "summary": (
            "Trái ngược với niềm vui của các đồng nghiệp nữ, đội tuyển bóng đá nam U21 TP.HCM đã phải chia tay Đại hội Thể thao toàn quốc 2026 ngay từ vòng bảng dù thắng đậm U21 Đắk Lắk 5-0 vào tối 1 tháng 12. "
            "Nguyên nhân là bởi ở trận đấu cùng giờ tại bảng A, U21 Hà Nội đã đánh bại U21 Quân Đội với tỷ số 2-0 để giành vừa đủ 5 điểm và chiếm ngôi nhì bảng. "
            "Tại bảng B diễn ra cùng ngày, đương kim vô địch U21 Nghệ An thể hiện sức mạnh khi đè bẹp U21 Huế 4-0 nhờ các pha lập công của Quang Linh, Tấn Minh và Nhật Sang để cùng U21 Công an Nhân dân đi tiếp. "
            "Như vậy bốn cái tên xuất sắc nhất góp mặt tại vòng bán kết môn bóng đá nam Đại hội lần này gồm Quân Đội, Hà Nội, Công an Nhân dân và Nghệ An."
        ),
        "source": "Tuổi Trẻ / SGGP",
        "news_source": "TUỔI TRẺ / SGGP",
        "credit": "TUỔI TRẺ",
        "stat_badges": {
            "1": {"label": "NỖI BUỒN CHỦ NHÀ", "value": "U21 TP.HCM BỊ LOẠI", "sub": "Thắng Đắk Lắk 5-0 vẫn không đủ điểm đi tiếp"},
            "4": {"label": "4 ĐỘI VÀO BÁN KẾT", "value": "QUÂN ĐỘI • HÀ NỘI • CAND • NGHỆ AN", "sub": "Xác định đủ 2 cặp đấu tranh vé chung kết"},
        },
        "slots": [
            _slot("title", 0, [_url(TT_U21_SLNA)], "TUỔI TRẺ", "Các đội bóng trẻ tranh tài quyết liệt ở lượt trận cuối vòng bảng bóng đá nam Đại hội"),
            _slot("title", 0, [_url(TT_U21_2)], "TUỔI TRẺ", "U21 TP.HCM chia tay giải đấu trên sân nhà ngay sau vòng bảng"),
            _slot("sentence", 1, [_url(TT_U21_COACH)], "TUỔI TRẺ", "Chiến thắng 5-0 trước U21 Đắk Lắk không đủ giúp chủ nhà TP.HCM giành vé đi tiếp"),
            _slot("sentence", 2, [_url(VFF_U21_1)], "VFF", "U21 Hà Nội thắng U21 Quân Đội 2-0 ở lượt cuối bảng A để chiếm suất bán kết"),
            _slot("sentence", 3, [_url(TT_U21_SLNA)], "TUỔI TRẺ", "U21 Nghệ An vượt qua U21 Huế 4-0 để khẳng định vị thế ở bảng B"),
            _slot("sentence", 4, [_url(VFF_U21_2)], "VFF", "Quân Đội, Hà Nội, Công an Nhân dân và Nghệ An vào vòng bốn đội mạnh nhất"),
        ],
    },

    # 05 (Nam — ĐIỀN KINH ĐẠI HỘI BÙNG NỔ KỶ LỤC & CẬP NHẬT TỔNG SẮP HUY CHƯƠNG)
    {
        "id": 5,
        "art_id": "art_05",
        "group": "ĐẠI HỘI THỂ THAO TOÀN QUỐC 2026",
        "title": "Điền kinh Đại hội bùng nổ kỷ lục mới, TP.HCM cán mốc 144 huy chương vàng",
        "summary": (
            "Sân vận động Thống Nhất ngày 1 tháng 12 chứng kiến cơn mưa kỷ lục Đại hội Thể thao toàn quốc bị phá vỡ trên đường chạy điền kinh. "
            "Chân chạy chủ lực Nguyễn Thị Oanh của đoàn Bắc Ninh giành huy chương vàng cự ly 10000m nữ với thông số 35 phút 32 giây 55 để hoàn tất cú hat-trick vàng tại kỳ đại hội năm nay. "
            "Ở cự ly tốc độ 200m, Ngần Ngọc Nghĩa của đoàn Công an Nhân dân xô đổ kỷ lục nam tồn tại suốt 24 năm với thành tích 20 giây 83, còn tài năng trẻ Lê Thị Cẩm Tú đoàn An Giang phá kỷ lục 16 năm của đàn chị Vũ Thị Hương ở nội dung nữ với 23 giây 16. "
            "Cùng thành tích phá kỷ lục tiếp sức 4x400m hỗn hợp của Hà Nội, bảng tổng sắp tính đến hết ngày 1 tháng 12 ghi nhận chủ nhà TP.HCM dẫn đầu với 144 huy chương vàng, Hà Nội đứng thứ hai với 118 huy chương vàng và Quân Đội xếp thứ ba với 62 huy chương vàng."
        ),
        "source": "Dân Trí / VnExpress / VOV",
        "news_source": "DÂN TRÍ / VNEXPRESS",
        "credit": "DÂN TRÍ / QUÝ LƯỢNG",
        "stat_badges": {
            "2": {"label": "ĐIỀN KINH 10000M NỮ", "value": "NGUYỄN THỊ OANH 35:32.55", "sub": "Hoàn tất cú hat-trick HCV tại Đại hội 2026"},
            "3": {"label": "PHÁ KỶ LỤC 200M", "value": "20.83S NAM • 23.16S NỮ", "sub": "Ngần Ngọc Nghĩa & Lê Thị Cẩm Tú lập cột mốc mới"},
            "4": {"label": "BẢNG TỔNG SẮP 01/12", "value": "TP.HCM 144 • HÀ NỘI 118 HCV", "sub": "Đoàn chủ nhà vượt mốc 402 huy chương các loại"},
        },
        "slots": [
            _slot("title", 0, [_url(DT_OANH_1)], "DÂN TRÍ / QUÝ LƯỢNG", "Nguyễn Thị Oanh hoàn tất hat-trick huy chương vàng trên đường chạy Đại hội"),
            _slot("title", 0, [_url(VNE_CAMTU_1)], "VNEXPRESS / ĐỨC ĐỒNG", "Lê Thị Cẩm Tú bứt tốc phá kỷ lục 16 năm ở nội dung 200m nữ"),
            _slot("sentence", 1, [_url(TT_DIENKINH_1)], "TUỔI TRẺ", "Không khí tranh tài sôi động tại môn điền kinh trên sân Thống Nhất"),
            _slot("sentence", 2, [_url(TT_OANH_2)], "TUỔI TRẺ", "Nguyễn Thị Oanh không có đối thủ ở cự ly 10000m nữ ngày 1 tháng 12"),
            _slot("sentence", 3, [_url(DT_CAMTU_1), _url(VNE_CAMTU_2)], "DÂN TRÍ / VNEXPRESS", "Ngần Ngọc Nghĩa và Lê Thị Cẩm Tú cùng phá kỷ lục tồn tại hơn một thập kỷ ở cự ly 200m"),
            _slot("sentence", 4, [_url(DT_OANH_1)], "DÂN TRÍ / QUÝ LƯỢNG", "Đoàn TP.HCM tiếp tục dẫn đầu bảng tổng sắp với 144 huy chương vàng"),
        ],
    },

    # 06 (Nữ — XẠ THỦ PHẠM QUANG HUY ĐOẠT 5 HCV BẮN SÚNG)
    {
        "id": 6,
        "art_id": "art_06",
        "group": "ĐẠI HỘI THỂ THAO TOÀN QUỐC 2026",
        "title": "Cựu vương ASIAD Phạm Quang Huy giành 5 huy chương vàng bắn súng Đại hội",
        "summary": (
            "Tại trường bắn Trung tâm Huấn luyện Thể thao Quốc gia, xạ thủ số một Việt Nam Phạm Quang Huy tiếp tục chứng minh đẳng cấp vượt trội ở Đại hội Thể thao toàn quốc 2026. "
            "Cựu nhà vô địch ASIAD thi đấu xuất sắc ở các nội dung sở trường như 25m súng ngắn bắn nhanh, súng ngắn ổ quay nam cùng các bài bắn đồng đội và đôi nam nữ phối hợp. "
            "Khép lại hành trình thi đấu tính đến ngày 1 tháng 12, anh mang về tổng cộng 5 huy chương vàng, 2 huy chương bạc và 1 huy chương đồng. "
            "Thành tích ấn tượng này giúp Phạm Quang Huy trở thành vận động viên bắn súng giàu huy chương nhất toàn đại hội, khẳng định sự trưởng thành bản lĩnh hướng tới các đấu trường quốc tế sắp tới."
        ),
        "source": "Thanh Niên / Lao Động",
        "news_source": "THANH NIÊN",
        "credit": "THANH NIÊN / QUANG VŨ",
        "stat_badges": {
            "3": {"label": "THÀNH TÍCH XUẤT SẮC", "value": "5 HCV • 2 HCB • 1 HCĐ", "sub": "Xạ thủ giàu thành tích nhất môn bắn súng Đại hội"},
        },
        "slots": [
            _slot("title", 0, [_url(TN_PQH_1)], "THANH NIÊN / QUANG VŨ", "Xạ thủ Phạm Quang Huy giành năm huy chương vàng tại Đại hội Thể thao toàn quốc 2026"),
            _slot("title", 0, [_url(TN_PQH_2)], "THANH NIÊN / QUANG VŨ", "Cựu vương ASIAD thể hiện phong độ ổn định ở nhiều nội dung súng ngắn"),
            _slot("sentence", 1, [_url(TN_PQH_3)], "THANH NIÊN / QUANG VŨ", "Phạm Quang Huy thi đấu tập trung tại trường bắn ở Đại hội 2026"),
            _slot("sentence", 2, [_url(TN_PQH_2)], "THANH NIÊN / QUANG VŨ", "Anh thống trị từ nội dung cá nhân tới các bài bắn đồng đội và phối hợp"),
            _slot("sentence", 3, [_url(TN_PQH_1)], "THANH NIÊN / QUANG VŨ", "Tổng cộng 8 tấm huy chương được Phạm Quang Huy mang về cho đoàn Hải Phòng"),
            _slot("sentence", 4, [_url(TN_PQH_3)], "THANH NIÊN / QUANG VŨ", "Bước chạy đà quan trọng của tay súng chủ lực Việt Nam cho mùa giải quốc tế"),
        ],
    },

    # 07 (Nam — QUẦN VỢT TP.HCM 5/7 HCV & LÝ HOÀNG NAM CHUYỂN HƯỚNG PICKLEBALL)
    {
        "id": 7,
        "art_id": "art_07",
        "group": "ĐẠI HỘI THỂ THAO TOÀN QUỐC 2026",
        "title": "Quần vợt TP.HCM thắng lớn 5 trên 7 HCV, Lý Hoàng Nam rẽ hướng sang Pickleball",
        "summary": (
            "Kết thúc môn quần vợt tại Đại hội Thể thao toàn quốc 2026 ngày 1 tháng 12, đoàn TP.HCM tạo nên sự thống trị tuyệt đối khi giành tới 5 trên tổng số 7 bộ huy chương vàng. "
            "Thành công rực rỡ này đến từ chiến lược đầu tư chiều sâu cùng sự trở về cống hiến của dàn tay vợt du học sinh Mỹ như Nguyễn Quang Vinh và Đinh Viết Tuấn Minh ở cả nội dung đồng đội lẫn cá nhân. "
            "Ở một diễn biến đáng chú ý khác, nhà đương kim vô địch đơn nam kỳ đại hội trước là Lý Hoàng Nam đã không đăng ký bảo vệ ngôi vương quần vợt do quy định mỗi vận động viên chỉ được thi đấu một môn. "
            "Thay vào đó, anh quyết định đầu quân cho đoàn Công an Nhân dân để tranh tài ở môn pickleball lần đầu tiên được đưa vào chương trình Đại hội Thể thao toàn quốc."
        ),
        "source": "Thanh Niên / Dân Trí / SGGP",
        "news_source": "THANH NIÊN / DÂN TRÍ",
        "credit": "THANH NIÊN / DÂN TRÍ",
        "stat_badges": {
            "1": {"label": "QUẦN VỢT ĐẠI HỘI 2026", "value": "TP.HCM GIÀNH 5/7 HCV", "sub": "Vô địch đồng đội nam, nữ, đơn nữ, đôi nam, đôi nữ"},
            "4": {"label": "BƯỚC CHUYỂN ĐẶC BIỆT", "value": "LÝ HOÀNG NAM -> PICKLEBALL", "sub": "Khoác áo Công an Nhân dân ở kỳ Đại hội đầu tiên có Pickleball"},
        },
        "slots": [
            _slot("title", 0, [_url(TN_TENNIS_1)], "THANH NIÊN", "Đội tuyển quần vợt TP.HCM giành ngôi nhất toàn đoàn với 5 trên 7 huy chương vàng"),
            _slot("title", 0, [_url(DT_LHN_PICKLE_1)], "DÂN TRÍ", "Lý Hoàng Nam chuyển sang thi đấu pickleball trong màu áo Công an Nhân dân"),
            _slot("sentence", 1, [_url(TN_TENNIS_2)], "THANH NIÊN", "Các tay vợt TP.HCM áp đảo các nội dung đồng đội và đôi tại giải"),
            _slot("sentence", 2, [_url(TN_TENNIS_3)], "THANH NIÊN", "Những tài năng trở về từ Mỹ góp công lớn vào thắng lợi của quần vợt thành phố"),
            _slot("sentence", 3, [_url(DT_LHN_PICKLE_2)], "DÂN TRÍ", "Lý Hoàng Nam không dự nội dung quần vợt tại Đại hội Thể thao toàn quốc 2026"),
            _slot("sentence", 4, [_url(DT_LHN_PICKLE_1)], "DÂN TRÍ", "Pickleball lần đầu xuất hiện chính thức tại Đại hội quy tụ nhiều ngôi sao hàng đầu"),
        ],
    },

    # 08 (Nữ — BÓNG CHUYỀN NỮ QUÂN ĐỘI NGƯỢC DÒNG KHÓ TIN 3-2 TRƯỚC HÀ NỘI)
    {
        "id": 8,
        "art_id": "art_08",
        "group": "ĐẠI HỘI THỂ THAO TOÀN QUỐC 2026",
        "title": "Bóng chuyền nữ Quân Đội ngược dòng khó tin 3-2 trước Hà Nội",
        "summary": (
            "Nhà thi đấu Rạch Miễu tối 1 tháng 12 chứng kiến màn lội ngược dòng ngoạn mục của đội tuyển bóng chuyền nữ Quân Đội trước đối thủ giàu duyên nợ Hà Nội tại Đại hội Thể thao toàn quốc 2026. "
            "Sau khi để thua trước Tây Ninh một ngày trước đó, các cô gái áo lính tiếp tục rơi vào thế chân tường khi để Hà Nội dẫn trước hai ván đầu tiên. "
            "Bước ngoặt xuất hiện từ ván thứ ba khi ban huấn luyện điều chỉnh chiến thuật và chuyền hai kỳ cựu Đoàn Thị Lâm Oanh vào sân điều phối lối chơi cực kỳ sắc bén. "
            "Cùng sự bùng nổ của đối chuyền Hoàng Thị Kiều Trinh và chủ công trẻ Phạm Quỳnh Hương, bóng chuyền nữ Quân Đội thắng liền ba ván cuối để hoàn tất chiến thắng 3-2 đầy cảm xúc."
        ),
        "source": "Tuổi Trẻ / Thể Thao Văn Hóa",
        "news_source": "TUỔI TRẺ",
        "credit": "TUỔI TRẺ",
        "stat_badges": {
            "4": {"label": "NGƯỢC DÒNG NGOẠN MỤC", "value": "QUÂN ĐỘI 3-2 HÀ NỘI", "sub": "Thắng liền 3 set sau khi bị dẫn trước 0-2"},
        },
        "slots": [
            _slot("title", 0, [_url(TT_BCQD_1)], "TUỔI TRẺ", "Bóng chuyền nữ Quân Đội tạo màn ngược dòng ấn tượng trước Hà Nội tối 1 tháng 12"),
            _slot("title", 0, [_url(TT_BCQD_2)], "TUỔI TRẺ", "Các cô gái áo lính ăn mừng chiến thắng nghẹt thở 3-2 tại nhà thi đấu Rạch Miễu"),
            _slot("sentence", 1, [_url(TT_BCQD_1)], "TUỔI TRẺ", "Cuộc đối đầu giữa Quân Đội và Hà Nội diễn ra căng thẳng ở bảng tử thần"),
            _slot("sentence", 2, [_url(TT_BCQD_2)], "TUỔI TRẺ", "Đội bóng áo lính chịu áp lực lớn sau khi để thua hai ván mở màn"),
            _slot("sentence", 3, [_url(TT_BCQD_1)], "TUỔI TRẺ", "Sự trở lại của chuyền hai Lâm Oanh giúp nhịp tấn công của Quân Đội khởi sắc"),
            _slot("sentence", 4, [_url(TT_BCQD_2)], "TUỔI TRẺ", "Quân Đội giành thắng lợi chung cuộc 3-2 để giữ vững cơ hội tranh huy chương"),
        ],
    },

    # 09 (Nam — NGUYỄN XUÂN SON XẾP HẠNG 28 QUẢ BÓNG VÀNG CHÂU Á 2026)
    {
        "id": 9,
        "art_id": "art_09",
        "group": "BÓNG ĐÁ VIỆT NAM",
        "title": "Nguyễn Xuân Son đứng hạng 28 Quả Bóng Vàng châu Á 2026",
        "summary": (
            "Tạp chí thể thao Titan Sports ngày 1 tháng 12 chính thức công bố kết quả bình chọn giải thưởng Quả Bóng Vàng châu Á năm 2026. "
            "Tiền đạo nhập tịch Nguyễn Xuân Son nhận được 11 điểm từ hội đồng giám khảo quốc tế, xếp vị trí thứ 28 chung cuộc và là đại diện duy nhất của bóng đá Việt Nam góp mặt trong danh sách Top 30. "
            "Danh hiệu cao quý này là sự ghi nhận xứng đáng cho phong độ bùng nổ của chân sút sinh năm 1997 trong màu áo câu lạc bộ Nam Định lẫn hành trình vô địch Đông Nam Á cùng đội tuyển Việt Nam. "
            "Trong khi đó, ngôi sao Hàn Quốc Lee Kang-in giành chiến thắng áp đảo ở vị trí số một châu Á năm nay."
        ),
        "source": "VnExpress / Titan Sports",
        "news_source": "VNEXPRESS / TITAN SPORTS",
        "credit": "VNEXPRESS",
        "stat_badges": {
            "2": {"label": "QUẢ BÓNG VÀNG CHÂU Á", "value": "XUÂN SON HẠNG 28", "sub": "Đại diện duy nhất của Việt Nam lọt Top 30 (11 điểm)"},
            "4": {"label": "CHỦ NHÂN DANH HIỆU", "value": "LEE KANG-IN SỐ 1", "sub": "Tuyển thủ Hàn Quốc thắng áp đảo cuộc bầu chọn"},
        },
        "slots": [
            _slot("title", 0, [_url(VNE_XUANSON_1)], "VNEXPRESS", "Nguyễn Xuân Son ghi dấu ấn tại giải thưởng Quả Bóng Vàng châu Á 2026"),
            _slot("title", 0, [_url(VNE_XUANSON_2)], "VNEXPRESS", "Tiền đạo đội tuyển Việt Nam nhận 11 điểm từ hội đồng giám khảo quốc tế"),
            _slot("sentence", 1, [_url(VNE_XUANSON_1)], "VNEXPRESS", "Titan Sports công bố bảng xếp hạng Quả Bóng Vàng châu Á vào ngày 1 tháng 12"),
            _slot("sentence", 2, [_url(VNE_XUANSON_2)], "VNEXPRESS", "Nguyễn Xuân Son là cầu thủ Việt Nam duy nhất có mặt trong danh sách 30 đề cử"),
            _slot("sentence", 3, [_url(VNE_XUANSON_1)], "VNEXPRESS", "Phong độ ấn tượng tại V-League và đội tuyển giúp Xuân Son được đánh giá cao"),
            _slot("sentence", 4, [_url(LALSACE_LEEKANGIN)], "SIPA / PSG", "Tiền vệ Lee Kang-in xuất sắc đoạt giải Quả Bóng Vàng châu Á 2026"),
        ],
    },

    # 10 (Nữ — LÊ QUANG LIÊM TRỞ LẠI TOP 15 CỜ VUA THẾ GIỚI)
    {
        "id": 10,
        "art_id": "art_10",
        "group": "CỜ VUA VIỆT NAM",
        "title": "Đại kiện tướng Lê Quang Liêm trở lại Top 15 cờ vua thế giới",
        "summary": (
            "Theo bảng xếp hạng định kỳ tháng 12 năm 2026 vừa được Liên đoàn Cờ vua Thế giới FIDE công bố, kỳ thủ số một Việt Nam Lê Quang Liêm đã chính thức trở lại nhóm 15 kỳ thủ mạnh nhất hành tinh ở nội dung cờ tiêu chuẩn. "
            "Với hệ số Elo đạt mức 2731, đại kiện tướng quê TP.HCM tăng bậc ấn tượng sau chuỗi giải đấu giữ vững thành tích bất bại và tích lũy điểm số ổn định trước các siêu đại kiện tướng hàng đầu. "
            "Đây là cột mốc khẳng định đẳng cấp bền bỉ của Lê Quang Liêm suốt nhiều năm qua dù anh đồng thời đảm nhiệm công tác huấn luyện và giảng dạy cờ vua tại Mỹ. "
            "Thành tích này cũng tạo cú hích tinh thần quan trọng cho cờ vua Việt Nam trước thềm các giải đấu đỉnh cao năm 2027."
        ),
        "source": "Tuổi Trẻ / FIDE",
        "news_source": "TUỔI TRẺ / FIDE",
        "credit": "TUỔI TRẺ / FIDE",
        "stat_badges": {
            "2": {"label": "BXH FIDE THÁNG 12/2026", "value": "TOP 15 THẾ GIỚI (ELO 2731)", "sub": "Kỳ thủ số 1 Việt Nam thăng tiến ấn tượng"},
        },
        "slots": [
            _slot("title", 0, [_url(TT_LQL_1)], "TUỔI TRẺ / FIDE", "Đại kiện tướng Lê Quang Liêm trở lại Top 15 trên bảng xếp hạng FIDE tháng 12"),
            _slot("title", 0, [_url(TT_LQL_2)], "TUỔI TRẺ / FIDE", "Hệ số Elo tiêu chuẩn của Lê Quang Liêm đạt mốc 2731"),
            _slot("sentence", 1, [_url(TT_LQL_1)], "TUỔI TRẺ / FIDE", "Liên đoàn Cờ vua Thế giới FIDE vừa cập nhật bảng xếp hạng đầu tháng 12"),
            _slot("sentence", 2, [_url(TT_LQL_2)], "TUỔI TRẺ / FIDE", "Phong độ ổn định trước các đối thủ mạnh giúp anh tích lũy thêm điểm Elo"),
            _slot("sentence", 3, [_url(TT_LQL_1)], "TUỔI TRẺ / FIDE", "Lê Quang Liêm duy trì đẳng cấp đỉnh cao song song với công tác huấn luyện"),
            _slot("sentence", 4, [_url(TT_LQL_2)], "TUỔI TRẺ / FIDE", "Tin vui cho người hâm mộ cờ vua Việt Nam trước thềm mùa giải mới"),
        ],
    },

    # 11 (Nam — TRẦN QUYẾT CHIẾN MẤT SUẤT ĐẶC CÁCH WORLD CUP BILLIARDS HURGHADA)
    {
        "id": 11,
        "art_id": "art_11",
        "group": "BILLIARDS CAROM 3 BĂNG",
        "title": "Trần Quyết Chiến không được đặc cách vào vòng chính World Cup Hurghada",
        "summary": (
            "Trước thềm chặng World Cup billiards carom ba băng hạ màn năm 2026 tại Hurghada của Ai Cập, cơ thủ số một Việt Nam Trần Quyết Chiến đón nhận thử thách lớn khi không nằm trong nhóm 14 cơ thủ được miễn vòng loại. "
            "Do thành tích chưa bứt phá ở các chặng gần đây, anh rơi xuống vị trí thứ 17 trên bảng xếp hạng sự kiện của Liên đoàn Billiards Thế giới UMB. "
            "Kết quả này buộc Trần Quyết Chiến phải khởi tranh từ vòng loại thứ tư để tự kiếm tấm vé vào vòng đấu chính quy tụ 32 cơ thủ mạnh nhất. "
            "Trong khi đó, ba tay cơ đồng hương gồm Bao Phương Vinh, Chiêm Hồng Thái và Trần Thanh Lực đều bảo toàn được thứ hạng cao để giành suất vào thẳng vòng chính."
        ),
        "source": "Thanh Niên",
        "news_source": "THANH NIÊN",
        "credit": "THANH NIÊN",
        "stat_badges": {
            "2": {"label": "BXH UMB EVENTS", "value": "TRẦN QUYẾT CHIẾN HẠNG 17", "sub": "Phải đấu từ vòng loại thứ tư tại Hurghada"},
            "4": {"label": "VÀO THẲNG VÒNG CHÍNH", "value": "PHƯƠNG VINH • HỒNG THÁI • THANH LỰC", "sub": "3 cơ thủ Việt Nam giữ vững suất hạt giống"},
        },
        "slots": [
            _slot("title", 0, [_url(TN_TQC_1)], "THANH NIÊN", "Trần Quyết Chiến không nhận được suất đặc cách tại chặng World Cup Hurghada"),
            _slot("title", 0, [_url(TN_TQC_2)], "THANH NIÊN", "Cơ thủ số một Việt Nam phải thi đấu từ vòng loại cuối cùng"),
            _slot("sentence", 1, [_url(TN_TQC_3)], "THANH NIÊN", "Bảng danh sách hạt giống chặng World Cup tại Ai Cập vừa được UMB công bố"),
            _slot("sentence", 2, [_url(TN_TQC_1)], "THANH NIÊN", "Vị trí thứ 17 trên bảng xếp hạng sự kiện khiến Quyết Chiến lỡ Top 14"),
            _slot("sentence", 3, [_url(TN_TQC_3)], "THANH NIÊN", "Anh từng vượt qua hoàn cảnh tương tự tại chặng Yanggu để tiến sâu"),
            _slot("sentence", 4, [_url(TN_TQC_2)], "THANH NIÊN", "Bao Phương Vinh, Chiêm Hồng Thái và Trần Thanh Lực đều vào thẳng vòng 32"),
        ],
    },

    # 12 (Nữ — MAN UTD CHÍNH THỨC CHIA TAY GIÁM ĐỐC BÓNG ĐÁ JASON WILCOX)
    {
        "id": 12,
        "art_id": "art_12",
        "group": "NGOẠI HẠNG ANH",
        "title": "Manchester United chính thức sa thải giám đốc bóng đá Jason Wilcox",
        "summary": (
            "Giữa tâm bão khủng hoảng nặng nề, câu lạc bộ Manchester United tối 1 tháng 12 chính thức ra thông báo chia tay giám đốc bóng đá Jason Wilcox theo thỏa thuận chung sau hai năm rưỡi gắn bó. "
            "Quyết định cứng rắn được ban lãnh đạo đưa ra sau cuộc rà soát nội bộ về những sai lầm chuyển nhượng và việc chậm trễ thay đổi nhân sự trên băng ghế huấn luyện. "
            "Trước khi rời ghế, Jason Wilcox cũng vấp phải làn sóng phản đối dữ dội từ cổ động viên tại sân Old Trafford sau trận thua 0-4 trước Brentford khiến ông phải thuê vệ sĩ riêng. "
            "Truyền thông Anh tiết lộ cựu giám đốc thể thao Paul Mitchell đang nổi lên như ứng viên hàng đầu để thay thế, đồng thời trao nhiều quyền quyết định chuyên môn hơn cho huấn luyện viên Mauricio Pochettino."
        ),
        "source": "BBC Sport / Sky Sports / The Guardian / Thanh Niên",
        "news_source": "BBC SPORT / SKY SPORTS",
        "credit": "THANH NIÊN / GETTY",
        "stat_badges": {
            "1": {"label": "BIẾN ĐỘNG OLD TRAFFORD", "value": "JASON WILCOX RỜI GHẾ", "sub": "Chính thức chia tay Man Utd tối 01/12"},
            "4": {"label": "ỨNG VIÊN THAY THẾ", "value": "PAUL MITCHELL DẪN ĐẦU", "sub": "HLV Pochettino được trao thêm quyền tuyển mộ"},
        },
        "slots": [
            _slot("title", 0, [_url(TN_WILCOX_1)], "THANH NIÊN / GETTY", "Giám đốc bóng đá Jason Wilcox chính thức rời Manchester United ngày 1 tháng 12"),
            _slot("title", 0, [_url(SKY_WILCOX_1)], "SKY SPORTS", "Sức ép khủng khiếp từ người hâm mộ và thành tích bết bát khiến Wilcox mất ghế"),
            _slot("sentence", 1, [_url(VNE_WILCOX_BERRADA)], "VNEXPRESS / REUTERS", "CEO Omar Berrada hiện là nhân vật cấp cao hiếm hoi còn lại trong bộ khung cũ"),
            _slot("sentence", 2, [_url(SKY_WILCOX_2)], "SKY SPORTS", "Cuộc đánh giá nội bộ chỉ ra nhiều lỗ hổng ở khâu tuyển trạch cầu thủ"),
            _slot("sentence", 3, [_url(SKY_WILCOX_1)], "SKY SPORTS", "Sự phẫn nộ trên khán đài Old Trafford bùng phát dữ dội sau các thất bại liên tiếp"),
            _slot("sentence", 4, [_url(TN_POCH_1)], "THANH NIÊN / GETTY", "Paul Mitchell được nhắm thay thế để phối hợp cùng huấn luyện viên Mauricio Pochettino"),
        ],
    },

    # 13 (Nam — SIÊU MÁY TÍNH DỰ ĐOÁN MAN UTD XUỐNG HẠNG & THIỆT HẠI KINH TẾ)
    {
        "id": 13,
        "art_id": "art_13",
        "group": "NGOẠI HẠNG ANH",
        "title": "Siêu máy tính dự đoán Man Utd xuống hạng với nguy cơ thiệt hại hàng trăm triệu bảng",
        "summary": (
            "Việc Manchester United chôn chân ở vị trí thứ 19 với vỏn vẹn 8 điểm sau 12 vòng đang khiến các hệ thống phân tích dữ liệu đồng loạt phát đi cảnh báo rớt hạng đáng báo động. "
            "Theo mô hình trí tuệ nhân tạo của BettingLounge, xác suất Quỷ đỏ phải xuống chơi tại giải hạng Nhất vào cuối mùa đã lên tới 54 phần trăm với dự đoán chỉ cán đích ở hạng 18 cùng 36 điểm. "
            "Các hệ thống uy tín khác như Squawka hay Opta cũng đánh giá nguy cơ rớt hạng của đội chủ sân Old Trafford dao động từ 38 đến 46 phần trăm trước chuyến làm khách đầy giông bão tới sân của Newcastle đêm nay. "
            "Báo chí Anh cảnh báo nếu kịch bản thảm họa xảy ra, Manchester United sẽ đối mặt cú sốc tài chính khổng lồ lên tới hàng trăm triệu bảng tiền bản quyền truyền hình và nguy cơ bị đối tác Adidas cắt giảm giá trị hợp đồng tài trợ."
        ),
        "source": "VnExpress / Dân Trí / ESPN",
        "news_source": "VNEXPRESS / DÂN TRÍ / ESPN",
        "credit": "VNEXPRESS / AP",
        "stat_badges": {
            "2": {"label": "MÔ HÌNH DỰ BÁO", "value": "54% NGUY CƠ XUỐNG HẠNG", "sub": "BettingLounge dự đoán MU xếp thứ 18 cuối mùa"},
            "3": {"label": "TRẬN ĐẤU ĐÊM NAY", "value": "NEWCASTLE vs MAN UTD", "sub": "Thử thách sinh tử để thoát nhóm cầm đèn đỏ"},
        },
        "slots": [
            _slot("title", 0, [_url(VNE_MU_DOWN)], "VNEXPRESS / AP", "Siêu máy tính đồng loạt nâng cảnh báo nguy cơ xuống hạng với Manchester United"),
            _slot("title", 0, [_url(ESPN_MU_REL)], "ESPN", "Đội chủ sân Old Trafford đang trải qua khởi đầu tệ nhất kỷ nguyên Ngoại hạng Anh"),
            _slot("sentence", 1, [_url(DT_MU_CUIDAU)], "DÂN TRÍ / REUTERS", "Các cầu thủ Manchester United đối mặt áp lực nặng nề ở vị trí thứ 19"),
            _slot("sentence", 2, [_url(VNE_MU_PC_1)], "VNEXPRESS", "Huấn luyện viên Mauricio Pochettino chật vật ngăn đà trượt dốc của đội bóng"),
            _slot("sentence", 3, [_url(VNE_MU_PC_2)], "VNEXPRESS", "Chuyến hành quân tới sân Newcastle mang ý nghĩa sống còn với Quỷ đỏ"),
            _slot("sentence", 4, [_url(VNE_MU_DOWN)], "VNEXPRESS / AP", "Rớt hạng sẽ khiến Manchester United mất hàng trăm triệu bảng doanh thu và tài trợ"),
        ],
    },

    # 14 (Nữ — NGOẠI HẠNG ANH RẠNG SÁNG 2/12: COVENTRY CITY HẠ IPSWICH 2-0)
    {
        "id": 14,
        "art_id": "art_14",
        "group": "NGOẠI HẠNG ANH",
        "title": "Cú đúp của Thomas-Asante giúp Coventry hạ Ipswich 2-0 dưới thời Frank Lampard",
        "summary": (
            "Ở trận đấu sớm thuộc vòng 13 Ngoại hạng Anh diễn ra rạng sáng 2 tháng 12, tân binh Coventry City tiếp tục phong độ ấn tượng trên sân nhà khi đánh bại Ipswich Town với tỷ số thuyết phục 2-0. "
            "Ngôi sao sáng nhất trận là tiền đạo Brandon Thomas-Asante với cú đúp bàn thắng ghi ở cuối mỗi hiệp đấu, đánh dấu hai pha lập công đầu tiên của anh tại giải đấu cao nhất nước Anh. "
            "Hành trình vươn lên từ bóng đá bán chuyên tới sân chơi đỉnh cao của chân sút này nhận được cơn mưa lời khen từ huấn luyện viên Frank Lampard trong buổi họp báo sau trận. "
            "Ba điểm quý giá giúp Coventry City vươn lên vị trí thứ 14 trên bảng xếp hạng và nới rộng khoảng cách an toàn với nhóm xuống hạng lên thành sáu điểm."
        ),
        "source": "Sky Sports / BBC Football / The Guardian",
        "news_source": "SKY SPORTS / BBC FOOTBALL",
        "credit": "SKY SPORTS",
        "stat_badges": {
            "1": {"label": "KẾT QUẢ VÒNG 13", "value": "COVENTRY 2-0 IPSWICH", "sub": "Brandon Thomas-Asante lập cú đúp cuối mỗi hiệp"},
            "4": {"label": "VỊ TRÍ BẢNG XẾP HẠNG", "value": "COVENTRY HẠNG 14", "sub": "Bỏ xa nhóm cầm đèn đỏ 6 điểm"},
        },
        "slots": [
            _slot("title", 0, [_url(SKY_COV_1)], "SKY SPORTS", "Coventry City đánh bại Ipswich Town 2-0 trong trận đấu rạng sáng 2 tháng 12"),
            _slot("title", 0, [_url(BBC_COV_1)], "BBC SPORT", "Brandon Thomas-Asante ăn mừng bàn thắng đầu tiên tại Ngoại hạng Anh"),
            _slot("sentence", 1, [_url(SKY_COV_1)], "SKY SPORTS", "Đội bóng của huấn luyện viên Frank Lampard kiểm soát tốt thế trận trên sân nhà"),
            _slot("sentence", 2, [_url(BBC_COV_2)], "BBC SPORT", "Hai pha lập công gọn gàng giúp Thomas-Asante hoàn tất ngày thi đấu hoàn hảo"),
            _slot("sentence", 3, [_url(BBC_LAMPARD)], "BBC SPORT", "Huấn luyện viên Frank Lampard ca ngợi tinh thần chiến đấu của cậu học trò"),
            _slot("sentence", 4, [_url(BBC_COV_1)], "BBC SPORT", "Chiến thắng đưa Coventry City vươn lên hạng 14 và tạo lợi thế trụ hạng rõ rệt"),
        ],
    },

    # 15 (Nam — BÓNG ĐÁ ANH THÍ ĐIỂM HLV KHIẾU NẠI TRỌNG TÀI SAU BÃO VAR)
    {
        "id": 15,
        "art_id": "art_15",
        "group": "BÓNG ĐÁ ANH",
        "title": "Bóng đá Anh thí điểm HLV khiếu nại trọng tài sau bão tranh cãi VAR",
        "summary": (
            "Làn sóng tranh cãi quanh công tác trọng tài Ngoại hạng Anh tiếp tục leo thang trong ngày 1 tháng 12 xoay quanh trận hòa 2-2 giữa Arsenal và Manchester City. "
            "Huấn luyện viên Enzo Maresca yêu cầu cơ quan trọng tài Pro Ref phải đưa ra lời xin lỗi công khai cho cả thế giới thấy, trong khi Mikel Arteta phản pháo rằng VAR thực tế vẫn đang nợ Arsenal rất nhiều quyết định đúng đắn. "
            "Đáng chú ý, ngay tối cùng ngày, giới chức bóng đá Anh thông báo sẽ thí điểm hệ thống hỗ trợ video cho phép huấn luyện viên trực tiếp khiếu nại trọng tài ngay tại vòng 16 đội giải EFL Trophy từ tháng 1 năm 2027. "
            "Theo cơ chế mới tương tự quần vợt, mỗi huấn luyện viên được cấp hai thẻ quyền yêu cầu trọng tài chính trực tiếp ra đường biên xem lại màn hình mà không cần phòng VAR tập trung."
        ),
        "source": "BBC Sport / The Guardian / VnExpress",
        "news_source": "BBC SPORT / THE GUARDIAN",
        "credit": "BBC SPORT / VNEXPRESS",
        "stat_badges": {
            "3": {"label": "CẢI CÁCH TRỌNG TÀI ANH", "value": "THÍ ĐIỂM HLV KHIẾU NẠI", "sub": "Áp dụng từ vòng 1/8 EFL Trophy tháng 01/2027"},
            "4": {"label": "CƠ CHẾ MỚI", "value": "2 THẺ KHIẾU NẠI / TRẬN", "sub": "Trọng tài chính xem lại trực tiếp ngoài sân"},
        },
        "slots": [
            _slot("title", 0, [_url(BBC_VAR_CHALL)], "BBC SPORT", "Bóng đá Anh chuẩn bị thí điểm hệ thống cho phép huấn luyện viên khiếu nại trọng tài"),
            _slot("title", 0, [_url(VNE_VAR_1)], "VNEXPRESS", "Tình huống gây bão tranh cãi ở phút bù giờ trận Arsenal hòa Manchester City 2-2"),
            _slot("sentence", 1, [_url(BBC_MARESCA_1)], "BBC SPORT", "Huấn luyện viên Enzo Maresca bức xúc đòi cơ quan trọng tài giải thích thỏa đáng"),
            _slot("sentence", 2, [_url(BBC_ARTETA_1)], "BBC SPORT", "Mikel Arteta đáp trả rằng Arsenal mới là đội chịu nhiều thiệt thòi từ VAR"),
            _slot("sentence", 3, [_url(BBC_VAR_CHALL)], "BBC SPORT", "Giải EFL Trophy được chọn làm nơi thử nghiệm mô hình hỗ trợ video trực tiếp"),
            _slot("sentence", 4, [_url(VNE_VAR_1)], "VNEXPRESS", "Mỗi huấn luyện viên giữ nguyên quyền nếu khiếu nại chính xác theo luật mới"),
        ],
    },

    # 16 (Nữ — NEYMAR TIẾT LỘ CHƯA TỪNG MUỐN RỜI PSG VÀ RẠN NỨT VỚI MBAPPÉ)
    {
        "id": 16,
        "art_id": "art_16",
        "group": "BÓNG ĐÁ QUỐC TẾ",
        "title": "Neymar thừa nhận bị buộc rời PSG vì rạn nứt với Mbappé và từng suýt sang Man City",
        "summary": (
            "Trong cuộc trả lời phỏng vấn gây chú ý được BBC Sport đăng tải rạng sáng 2 tháng 12, tiền đạo Neymar lần đầu tiết lộ những góc khuất đằng sau cuộc chia tay Paris Saint-Germain năm 2023. "
            "Ngôi sao người Brazil khẳng định anh chưa bao giờ muốn rời thủ đô nước Pháp nhưng ban lãnh đạo đội bóng thông báo thẳng rằng anh không còn nằm trong kế hoạch thi đấu. "
            "Theo Neymar, mối quan hệ vốn rất thân thiết giữa anh và Kylian Mbappé bắt đầu rạn nứt nghiêm trọng từ thời điểm Lionel Messi cập bến sân Công viên các Hoàng tử vào năm 2021. "
            "Chân sút 34 tuổi cũng tiết lộ mình từng tiến rất gần tới việc gia nhập Manchester City dưới trướng Pep Guardiola trước khi thương vụ đổ vỡ vì rào cản tài chính."
        ),
        "source": "BBC Sport / Goal",
        "news_source": "BBC SPORT",
        "credit": "BBC SPORT",
        "stat_badges": {
            "2": {"label": "TIẾT LỘ CỦA NEYMAR", "value": "KHÔNG MUỐN RỜI PSG", "sub": "Mối quan hệ với Mbappé rạn nứt từ năm 2021"},
        },
        "slots": [
            _slot("title", 0, [_url(BBC_NEYMAR_PSG)], "BBC SPORT", "Neymar tiết lộ nguyên nhân thật sự đằng sau cuộc chia tay Paris Saint-Germain"),
            _slot("title", 0, [_ddgs("Neymar Kylian Mbappe PSG match")], "BING SEARCH", "Bộ đôi Neymar và Mbappé từng có thời gian rạn nứt trong phòng thay đồ PSG"),
            _slot("sentence", 1, [_url(BBC_NEYMAR_PSG)], "BBC SPORT", "Phát biểu của ngôi sao Brazil trên BBC Sport thu hút sự chú ý lớn của truyền thông"),
            _slot("sentence", 2, [_ddgs("Neymar Paris Saint-Germain football")], "BING SEARCH", "Neymar cho biết ban lãnh đạo PSG chủ động gạt anh khỏi kế hoạch nhân sự"),
            _slot("sentence", 3, [_ddgs("Neymar Messi Mbappe PSG trio")], "BING SEARCH", "Sự xuất hiện của Lionel Messi năm 2021 làm thay đổi bầu không khí tại Paris"),
            _slot("sentence", 4, [_url(BBC_NEYMAR_PSG)], "BBC SPORT", "Anh từng suýt chuyển tới Manchester City trước khi sang Arab Saudi"),
        ],
    },

    # 17 (Nam — ALONSO ỦNG HỘ CĐV LA Ó FOFANA; MOURINHO BÊNH VỰC BELLINGHAM)
    {
        "id": 17,
        "art_id": "art_17",
        "group": "BÓNG ĐÁ CHÂU ÂU",
        "title": "Xabi Alonso ủng hộ CĐV Chelsea phản ứng Fofana; Mourinho bênh vực Jude Bellingham",
        "summary": (
            "Áp lực tại Chelsea và Real Madrid tiếp tục trở thành tâm điểm chú ý của truyền thông châu Âu trước loạt trận giữa tuần. "
            "Tại London, huấn luyện viên Xabi Alonso thẳng thắn tuyên bố người hâm mộ Chelsea hoàn toàn có quyền la ó trung vệ Wesley Fofana sau khi cầu thủ này tự ý thực hiện một cuộc phỏng vấn chưa được câu lạc bộ cho phép. "
            "Trong khi đó tại Tây Ban Nha, thuyền trưởng José Mourinho của Real Madrid công khai bảo vệ tiền vệ Jude Bellingham sau chiếc thẻ đỏ gây tranh cãi ở trận thua Alavés. "
            "Ông Mourinho khẳng định cậu học trò không bao giờ nói dối về những gì xảy ra trên sân, đồng thời hy vọng liên đoàn sẽ hủy bỏ án treo giò để Bellingham kịp góp mặt cuối tuần này."
        ),
        "source": "BBC Football / Thanh Niên",
        "news_source": "BBC FOOTBALL / THANH NIÊN",
        "credit": "BBC SPORT / THANH NIÊN",
        "stat_badges": {
            "2": {"label": "CĂNG THẲNG CHELSEA", "value": "ALONSO NHẮC NHỞ FOFANA", "sub": "Phản ứng mạnh sau cuộc phỏng vấn trái phép"},
            "3": {"label": "KHÁNG CÁO TẠI LA LIGA", "value": "MOURINHO BẢO VỆ BELLINGHAM", "sub": "Real Madrid xin xóa thẻ đỏ trận Alavés"},
        },
        "slots": [
            _slot("title", 0, [_url(BBC_CHELSEA_FOFANA)], "BBC SPORT", "Wesley Fofana đối mặt làn sóng phản đối từ cổ động viên Chelsea"),
            _slot("title", 0, [_url(BBC_MOURINHO_BELL)], "BBC SPORT", "Huấn luyện viên José Mourinho bênh vực Jude Bellingham trước ủy ban kỷ luật"),
            _slot("sentence", 1, [_url(TN_CHELSEA_1)], "THANH NIÊN", "Chelsea và Real Madrid đều đối diện những vấn đề nóng trước vòng đấu mới"),
            _slot("sentence", 2, [_url(BBC_CHELSEA_FOFANA)], "BBC SPORT", "Xabi Alonso tôn trọng quyền phản ứng của khán giả sau sai phạm của Fofana"),
            _slot("sentence", 3, [_url(BBC_MOURINHO_BELL)], "BBC SPORT", "José Mourinho khẳng định Jude Bellingham luôn trung thực trong báo cáo trận đấu"),
            _slot("sentence", 4, [_url(TN_CHELSEA_1)], "THANH NIÊN", "Chelsea cần chiến thắng trước Crystal Palace để giải tỏa sức ép hiện tại"),
        ],
    },

    # 18 (Nữ — U17 WORLD CUP 2026: ĐỦ 16 ĐỘI VÒNG 1/8 & ẨU ĐẢ CROATIA - URUGUAY)
    {
        "id": 18,
        "art_id": "art_18",
        "group": "U17 WORLD CUP 2026",
        "title": "Xác định đủ 16 đội vòng 1/8 U17 World Cup 2026 sau màn ẩu đả của Croatia",
        "summary": (
            "Loạt trận vòng 1/16 U17 World Cup 2026 khép lại tối 1 tháng 12 đã xác định đầy đủ 16 đội tuyển xuất sắc nhất giành quyền vào vòng knock-out tiếp theo tại Qatar. "
            "Ở trận derby Đông Á, U17 Nhật Bản thể hiện sức mạnh vượt trội khi đánh bại U17 Hàn Quốc 3-0 để trở thành đại diện duy nhất của châu Á đi tiếp sau khi U17 Trung Quốc để thua Serbia 2-4. "
            "Hai tấm vé khác trong ngày thuộc về U17 Mali với thắng lợi 4-1 trước Cộng hòa Dominica và U17 Senegal thắng U17 Úc 2-0. "
            "Đáng chú ý nhất là vụ hỗn chiến nổ ra cuối trận U17 Croatia thắng luân lưu Uruguay 6-5 khi thủ môn Lovro Lojen ăn mừng quá khích và xô vào cầu thủ đối phương, khiến ban tổ chức phải can thiệp vãn hồi trật tự."
        ),
        "source": "Thanh Niên / VnExpress / Dân Trí",
        "news_source": "THANH NIÊN / VNEXPRESS / DÂN TRÍ",
        "credit": "DÂN TRÍ / FIFA",
        "stat_badges": {
            "2": {"label": "NIỀM HY VỌNG CHÂU Á", "value": "NHẬT BẢN 3-0 HÀN QUỐC", "sub": "Đại diện châu Á duy nhất lọt vào vòng 1/8"},
            "4": {"label": "SỰ CỐ ĐÁNG TIẾC", "value": "CROATIA 2-2 (6-5 PEN) URUGUAY", "sub": "Cầu thủ hai đội xô xát sau loạt luân lưu"},
        },
        "slots": [
            _slot("title", 0, [_url(DT_U17_1)], "DÂN TRÍ / FIFA", "Đủ 16 đội tuyển mạnh nhất đã ghi tên vào vòng 1/8 U17 World Cup 2026"),
            _slot("title", 0, [_url(VNE_U17_JPN)], "VNEXPRESS / JFA", "U17 Nhật Bản đánh bại U17 Hàn Quốc 3-0 để giữ cờ cho bóng đá châu Á"),
            _slot("sentence", 1, [_url(DT_U17_2)], "DÂN TRÍ / FIFA", "Vòng đấu loại trực tiếp tại Qatar chứng kiến nhiều cặp đấu kịch tính"),
            _slot("sentence", 2, [_url(TT_U17_JPN)], "TUỔI TRẺ", "Nhật Bản trở thành lá cờ đầu duy nhất của châu Á tại vòng 16 đội"),
            _slot("sentence", 3, [_url(TT_U17_MALI)], "TUỔI TRẺ / FIFA", "U17 Mali và U17 Senegal khẳng định ưu thế thể lực để giành vé đi tiếp"),
            _slot("sentence", 4, [_url(DT_U17_1)], "DÂN TRÍ / FIFA", "Trận thắng luân lưu của Croatia trước Uruguay bị phủ bóng bởi vụ xô xát cuối trận"),
        ],
    },

    # 19 (Nam — VÒNG LOẠI WORLD CUP NỮ 2027: ANH THẮNG ĐẬM 4-0, NA UY NGƯỢC DÒNG)
    {
        "id": 19,
        "art_id": "art_19",
        "group": "WORLD CUP NỮ 2027",
        "title": "Tuyển nữ Anh thắng đậm Ukraine 4-0, Na Uy ngược dòng hạ Xứ Wales ở vòng play-off",
        "summary": (
            "Lượt đi vòng play-off cuối cùng tranh vé dự World Cup nữ 2027 khu vực châu Âu diễn ra rạng sáng 2 tháng 12 chứng kiến màn thị uy sức mạnh của đội tuyển nữ Anh trước Ukraine. "
            "Nhờ pha phản lưới nhà của đối thủ cuối hiệp một, bàn thắng của Alessia Russo và cú đúp chớp nhoáng của tiền vệ Georgia Stanway ở phút 80 và 83, Tam Sư giành chiến thắng áp đảo 4-0 để chạm một tay vào tấm vé tới Brazil. "
            "Ở trận đấu khác tại Cardiff, tuyển nữ Na Uy dù bị dẫn trước vẫn lội ngược dòng đánh bại chủ nhà Xứ Wales 2-1 nhờ hai bàn thắng đầu hiệp hai của Caroline Graham Hansen và Signe Gaupset. "
            "Cùng lượt đấu này, đội tuyển nữ Cộng hòa Ireland thắng tối thiểu 1-0 trên sân khách còn Thụy Điển vượt qua Scotland với tỷ số 2-0."
        ),
        "source": "Sky Sports / BBC Football / The Guardian",
        "news_source": "SKY SPORTS / BBC FOOTBALL",
        "credit": "SKY SPORTS",
        "stat_badges": {
            "2": {"label": "LƯỢT ĐI PLAY-OFF", "value": "UKRAINE 0-4 ANH", "sub": "Georgia Stanway lập cú đúp cuối trận"},
            "3": {"label": "CÁC TRẬN ĐẤU KHÁC", "value": "NA UY 2-1 • THỤY ĐIỂN 2-0", "sub": "Lợi thế lớn trước trận lượt về"},
        },
        "slots": [
            _slot("title", 0, [_url(SKY_ENG_W)], "SKY SPORTS", "Georgia Stanway lập cú đúp giúp đội tuyển nữ Anh thắng đậm Ukraine 4-0"),
            _slot("title", 0, [_url(SKY_NOR_W)], "SKY SPORTS", "Đội tuyển nữ Na Uy lội ngược dòng đánh bại Xứ Wales 2-1 tại Cardiff"),
            _slot("sentence", 1, [_url(BBC_ENG_W)], "BBC SPORT", "Đội bóng của huấn luyện viên Sarina Wiegman nắm lợi thế cực lớn trước lượt về tại Wembley"),
            _slot("sentence", 2, [_url(SKY_ENG_W)], "SKY SPORTS", "Alessia Russo và Georgia Stanway liên tiếp xuyên phá hàng thủ Ukraine"),
            _slot("sentence", 3, [_url(SKY_NOR_W)], "SKY SPORTS", "Graham Hansen và Gaupset giúp Na Uy lật ngược thế cờ chỉ trong đầu hiệp hai"),
            _slot("sentence", 4, [_url(BBC_IRE_W), _url(BBC_SWE_W)], "BBC SPORT", "Cộng hòa Ireland và Thụy Điển đều giành chiến thắng sạch lưới ở lượt đi"),
        ],
    },

    # 20 (Nữ — GIẢI BÓNG CHÀY MLB CHÍNH THỨC ĐÌNH CÔNG TOÀN GIẢI TỪ ĐÊM 1/12)
    {
        "id": 20,
        "art_id": "art_20",
        "group": "THỂ THAO MỸ",
        "title": "Giải bóng chày nhà nghề Mỹ MLB chính thức đình công toàn giải từ đêm 1 tháng 12",
        "summary": (
            "Đúng nửa đêm 1 tháng 12 theo giờ miền Đông nước Mỹ, giải bóng chày nhà nghề MLB chính thức ban bố lệnh đình công khóa cửa toàn giải ngay khi thỏa ước lao động tập thể hết hiệu lực. "
            "Nguyên nhân dẫn tới đổ vỡ là sự bế tắc gay gắt giữa giới chủ sở hữu đội bóng muốn áp đặt trần quỹ lương và công đoàn cầu thủ kiên quyết phản đối để bảo vệ quyền lợi thu nhập. "
            "Lệnh đóng cửa ngay lập tức khiến toàn bộ hoạt động ký hợp đồng cầu thủ tự do và trao đổi nhân sự của 30 câu lạc bộ bị đóng băng vô thời hạn. "
            "Giới chuyên môn tại Mỹ cảnh báo nếu hai bên không sớm tìm được tiếng nói chung, cuộc đối đầu pháp lý và đình công lần này có thể kéo dài nhiều tháng và đe dọa trực tiếp lịch thi đấu mùa giải 2027."
        ),
        "source": "ESPN",
        "news_source": "ESPN",
        "credit": "ESPN",
        "stat_badges": {
            "1": {"label": "BIẾN CỐ THỂ THAO MỸ", "value": "MLB CHÍNH THỨC ĐÌNH CÔNG", "sub": "Đóng băng giao dịch toàn bộ 30 câu lạc bộ"},
            "2": {"label": "TÂM ĐIỂM BẤT ĐỒNG", "value": "TRANH CÃI TRẦN QUỸ LƯƠNG", "sub": "Thỏa ước CBA hết hạn nửa đêm 01/12"},
        },
        "slots": [
            _slot("title", 0, [_url(ESPN_MLB_1)], "ESPN", "Giải bóng chày MLB bước vào giai đoạn đình công từ nửa đêm 1 tháng 12"),
            _slot("title", 0, [_url(ESPN_MLB_2)], "ESPN", "Toàn bộ thị trường chuyển nhượng của 30 đội bóng lập tức bị đóng băng"),
            _slot("sentence", 1, [_url(ESPN_MLB_1)], "ESPN", "Giới chủ giải bóng chày nhà nghề Mỹ chính thức kích hoạt lệnh khóa cửa"),
            _slot("sentence", 2, [_url(ESPN_MLB_2)], "ESPN", "Đề xuất áp dụng trần lương như NBA và NFL vấp phải sự phản đối quyết liệt"),
            _slot("sentence", 3, [_url(ESPN_MLB_3)], "ESPN", "Thương vụ ký mới cầu thủ tự do bị tạm dừng trên khắp nước Mỹ"),
            _slot("sentence", 4, [_url(ESPN_MLB_1)], "ESPN", "Nguy cơ chậm tiến độ tập huấn mùa giải 2027 đang hiện hữu rõ rệt"),
        ],
    },

    # 21 (Nam — BƠI LỘI THẾ GIỚI: LANI PALLISTER PHÁ KỶ LỤC THẾ GIỚI 400M TỰ DO)
    {
        "id": 21,
        "art_id": "art_21",
        "group": "BƠI LỘI THẾ GIỚI",
        "title": "Kình ngư Lani Pallister phá kỷ lục thế giới 400m tự do bể ngắn tại Bắc Kinh",
        "summary": (
            "Đường đua xanh Giải vô địch Bơi lội Thế giới bể ngắn 25m tại Bắc Kinh ngày 1 tháng 12 vừa bùng nổ với cột mốc lịch sử mới từ kình ngư người Úc Lani Pallister. "
            "Ở nội dung chung kết 400m tự do nữ, Pallister bứt tốc ngoạn mục để cán đích đầu tiên sau 3 phút 49 giây 35. "
            "Thông số ấn tượng này giúp cô trở thành nữ vận động viên đầu tiên trong lịch sử phá vỡ rào cản 3 phút 50 giây và xô đổ sâu kỷ lục thế giới cũ 3 phút 50 giây 25 của Summer McIntosh. "
            "Cùng tấm huy chương vàng danh giá của Pallister, đồng hương Jenna Forrester đoạt huy chương bạc còn kình ngư chủ nhà Lý Băng Khiết giành huy chương đồng."
        ),
        "source": "The Guardian / SwimSwam",
        "news_source": "THE GUARDIAN / SWIMSWAM",
        "credit": "BING SEARCH",
        "stat_badges": {
            "2": {"label": "KỶ LỤC THẾ GIỚI MỚI", "value": "3 PHÚT 49 GIÂY 35", "sub": "Nữ kình ngư đầu tiên vượt mốc 3:50.00 bể ngắn 25m"},
        },
        "slots": [
            _slot("title", 0, [_ddgs("Lani Pallister Australian swimmer freestyle")], "BING SEARCH", "Kình ngư người Úc Lani Pallister thiết lập kỷ lục thế giới 400m tự do bể ngắn"),
            _slot("title", 0, [_ddgs("World Aquatics Swimming Championships Beijing Water Cube")], "BING SEARCH", "Giải vô địch bơi lội thế giới bể ngắn 2026 diễn ra sôi động tại Bắc Kinh"),
            _slot("sentence", 1, [_ddgs("Lani Pallister swimming medal gold")], "BING SEARCH", "Lani Pallister tỏa sáng rực rỡ trong ngày thi đấu 1 tháng 12"),
            _slot("sentence", 2, [_ddgs("women 400m freestyle swimming race pool")], "BING SEARCH", "Cô hoàn thành cự ly 400m với thông số lịch sử 3 phút 49 giây 35"),
            _slot("sentence", 3, [_ddgs("Lani Pallister Australian swimmer freestyle")], "BING SEARCH", "Kỷ lục cũ của Summer McIntosh bị phá sâu gần một giây"),
            _slot("sentence", 4, [_url(AUS_SWIM_PODIUM)], "WORLD AQUATICS", "Đoàn Úc giành trọn hai vị trí dẫn đầu trên bục nhận huy chương"),
        ],
    },

    # 22 (Nữ — VÕ SĨ MMA NHẬT BẢN SHO SEKIHARA QUA ĐỜI Ở TUỔI 35)
    {
        "id": 22,
        "art_id": "art_22",
        "group": "VÕ THUẬT THẾ GIỚI",
        "title": "Võ sĩ MMA Nhật Bản Sho Sekihara qua đời ở tuổi 35 sau đòn quật đầu",
        "summary": (
            "Làng võ thuật tổng hợp thế giới rúng động trước thông tin võ sĩ người Nhật Bản Sho Sekihara qua đời ở tuổi 35 sau chấn thương nặng gặp phải trên sàn đấu. "
            "Trong trận ra mắt giải RIZIN 55 gặp đối thủ Takumi Hamada, tay đấm hạng ruồi bị quật ngã đập đầu mạnh xuống sàn ở cuối hiệp ba dẫn tới xuất huyết não cấp tính. "
            "Dù được đưa đi cấp cứu khẩn cấp và trải qua hai ca phẫu thuật não liên tiếp, anh vẫn không qua khỏi sau thời gian hôn mê sâu. "
            "Ban tổ chức RIZIN đã lập ủy ban điều tra độc lập để rà soát quy trình y tế, đồng thời làm dấy lên làn sóng kêu gọi cấm hoàn toàn các đòn quật cắm đầu tương tự luật của UFC."
        ),
        "source": "BBC Sport / ESPN",
        "news_source": "BBC SPORT / ESPN",
        "credit": "BBC SPORT",
        "stat_badges": {
            "1": {"label": "TƯỞNG NIỆM VÕ SĨ", "value": "SHO SEKIHARA (1991–2026)", "sub": "Qua đời sau chấn thương não tại RIZIN 55"},
        },
        "slots": [
            _slot("title", 0, [_url(BBC_MMA_1)], "BBC SPORT", "Võ sĩ người Nhật Bản Sho Sekihara qua đời ở tuổi 35 sau tai nạn sàn đấu",),
            _slot("title", 0, [_ddgs("RIZIN MMA Japan octagon cage arena")], "BING SEARCH", "Sự cố đáng tiếc xảy ra tại sự kiện võ thuật RIZIN ở Nhật Bản"),
            _slot("sentence", 1, [_url(BBC_MMA_1)], "BBC SPORT", "Cộng đồng võ thuật quốc tế bàng hoàng trước sự ra đi của tay đấm 35 tuổi"),
            _slot("sentence", 2, [_url(RIZIN_RING)], "RIZIN FF", "Đòn quật ngã cuối hiệp ba khiến anh chấn thương vùng đầu nghiêm trọng"),
            _slot("sentence", 3, [_url(BBC_MMA_1)], "BBC SPORT", "Hai ca phẫu thuật khẩn cấp vẫn không thể cứu sống võ sĩ hạng ruồi"),
            _slot("sentence", 4, [_ddgs("RIZIN MMA Japan octagon cage arena")], "BING SEARCH", "Tranh cãi về việc cấm các đòn quật đầu nguy hiểm đang bùng lên mạnh mẽ"),
        ],
    },

    # 23 (Nam — HUYỀN THOẠI NFL HALOTI NGATA ĐỘT NGỘT QUA ĐỜI Ở TUỔI 42)
    {
        "id": 23,
        "art_id": "art_23",
        "group": "BÓNG BẦU DỤC MỸ NFL",
        "title": "Huyền thoại vô địch Super Bowl Haloti Ngata đột ngột qua đời ở tuổi 42",
        "summary": (
            "Thể thao Mỹ tiếp tục đón nhận tin buồn lớn trong ngày 1 tháng 12 khi huyền thoại phòng ngự của câu lạc bộ Baltimore Ravens là Haloti Ngata đột ngột qua đời ở tuổi 42. "
            "Theo xác nhận từ cảnh sát hạt Summit bang Utah, cựu ngôi sao nặng ký gặp sự cố y tế tim mạch đột ngột ngay tại nhà riêng và không qua khỏi. "
            "Trong 13 mùa giải chinh chiến tại giải bóng bầu dục nhà nghề NFL, Haloti Ngata từng năm lần góp mặt ở trận Pro Bowl, hai lần vào đội hình tiêu biểu toàn giải và là nhân tố trụ cột giúp Ravens vô địch Super Bowl lần thứ 47. "
            "Ban lãnh đạo Baltimore Ravens cùng hàng loạt đồng đội và người hâm mộ đã gửi lời tri ân sâu sắc tới tượng đài từng được vinh danh trong ngôi đền danh vọng của đội bóng."
        ),
        "source": "BBC Sport / ESPN / The Guardian",
        "news_source": "BBC SPORT / ESPN",
        "credit": "ESPN / BBC SPORT",
        "stat_badges": {
            "1": {"label": "TƯỞNG NIỆM HUYỀN THOẠI", "value": "HALOTI NGATA (42 TUỔI)", "sub": "Nhà vô địch Super Bowl XLVII cùng Baltimore Ravens"},
        },
        "slots": [
            _slot("title", 0, [_url(ESPN_NGATA_1)], "ESPN", "Huyền thoại Baltimore Ravens Haloti Ngata qua đời đột ngột ở tuổi 42"),
            _slot("title", 0, [_url(BBC_NGATA_1)], "BBC SPORT", "Cộng đồng bóng bầu dục Mỹ bày tỏ niềm tiếc thương sâu sắc trước sự ra đi của Ngata"),
            _slot("sentence", 1, [_url(ESPN_NGATA_1)], "ESPN", "Baltimore Ravens ra thông báo bàng hoàng trước tin dữ ngày 1 tháng 12"),
            _slot("sentence", 2, [_url(BBC_NGATA_1)], "BBC SPORT", "Cảnh sát bang Utah xác nhận cựu cầu thủ gặp biến cố tim mạch tại nhà riêng"),
            _slot("sentence", 3, [_url(ESPN_NGATA_1)], "ESPN", "Ông từng 5 lần dự Pro Bowl và góp công lớn vào chức vô địch Super Bowl"),
            _slot("sentence", 4, [_url(BBC_NGATA_1)], "BBC SPORT", "Haloti Ngata được vinh danh vĩnh viễn trong lịch sử câu lạc bộ Baltimore Ravens"),
        ],
    },

    # 24 (100% Giọng Nữ — MỤC TIN VẮN CUỐI VIDEO: CÁC TIN THỂ THAO KHÁC)
    {
        "id": 24,
        "art_id": "art_24",
        "group": "CÁC TIN THỂ THAO KHÁC",
        "title": "Điểm nhanh các tin thể thao đáng chú ý khác",
        "voice_preset": "secondary",
        "summary": (
            "Tại Đại hội Thể thao toàn quốc 2026, cựu nữ hoàng tốc độ Lê Tú Chinh chính thức trở lại đường chạy điền kinh trong màu áo đoàn An Giang sau tám năm vắng bóng và quãng thời gian dài điều trị chấn thương nặng. "
            "Ở sân chơi V-League, trung vệ trẻ cao một mét chín sáu Đinh Quang Kiệt đang đối mặt nhiều áp lực khi liên tiếp mắc sai sót trong màu áo câu lạc bộ Công an TP.HCM. "
            "Tại đấu trường esports thế giới PGC 2026 khởi tranh ở Thượng Hải và Istanbul, các đại diện PUBG Việt Nam bước vào giải với thử thách lớn khi thiếu vắng bộ đôi chủ lực Himass và TanVuu vì án phạt. "
            "Ở làng cờ tướng, kỳ thủ số một Việt Nam Lại Lý Huynh đón tin vui khi chuyên trang Quảng Tượng Võng cải tổ hệ thống tính điểm Tượng Kỳ Anh Hùng Bảng, tạo điều kiện thăng tiến mạnh cho anh. "
            "Còn ở cờ vua thế giới, kỳ thủ số một Magnus Carlsen thừa nhận hoàn toàn ngỡ ngàng trước nước thí xe táo bạo ở ván sáu của Javokhir Sindarov trước thềm ván bảy diễn ra hôm nay 2 tháng 12. "
            "Tại đấu trường AFC Champions League Elite, hai đại diện Trung Quốc cùng nhận thất bại tối 1 tháng 12 khi Shanghai Port thua Pohang Steelers 1-2 và Beijing Guoan gục ngã 0-1 trước Ratchaburi trên sân nhà. "
            "Trên sân bóng rổ NBA sáng 2 tháng 12, Cleveland Cavaliers vượt qua Indiana Pacers với tỷ số 128-119, trong khi Ủy viên trưởng Adam Silver tiết lộ sẵn sàng xem xét rút ngắn trận đấu từ 48 xuống còn 40 phút để giảm chấn thương. "
            "Tại giải bóng bầu dục NFL, cầu thủ chạy cánh Chuba Hubbard bùng nổ với 198 yards và ba lần ghi điểm giúp Carolina Panthers thắng đậm Tampa Bay Buccaneers 38-20. "
            "Ở môn golf và quần vợt, huyền thoại Tiger Woods xác nhận tái xuất tại Hero World Challenge sau 867 ngày dưỡng thương đồng thời lên tiếng về sự sụp đổ của LIV Golf, còn hai tượng đài Roger Federer và Rafael Nadal có buổi tái ngộ đánh tập đầy cảm xúc tại Mallorca. "
            "Khép lại bản tin, nhà vô địch phóng phi tiêu Luke Littler tuyên bố sẵn sàng đánh đổi danh hiệu thế giới thứ ba lấy suất trụ hạng cho Manchester United, cơ thủ snooker Mark Allen thắng Yuan Sijun 6-3 ngày trở lại UK Championship, ông bầu Frank Warren xúc tiến trận thống nhất đai hạng nặng giữa Daniel Dubois và Agit Kabayel năm 2027, còn liên đoàn bóng đá Kenya bất ngờ sa thải huấn luyện viên Benni McCarthy chỉ bảy tháng trước giải vô địch châu Phi."
        ),
        "source": "Tuổi Trẻ / Thanh Niên / VnExpress / BBC Sport / Sky Sports / ESPN",
        "news_source": "ĐIỂM ĐỌC TỔNG HỢP",
        "credit": "TUỔI TRẺ / SKY SPORTS / BBC SPORT",
        "stat_badges": {
            "1": {"label": "ĐẠI HỘI TDTT 2026", "value": "LÊ TÚ CHINH TÁI XUẤT", "sub": "Trở lại đường chạy trong màu áo An Giang sau 8 năm"},
            "5": {"label": "GIẢI VUA CỜ 2026", "value": "VÁN 7 DIỄN RA HÔM NAY", "sub": "Carlsen kinh ngạc trước nước thí xe của Sindarov"},
            "7": {"label": "NBA SÁNG 02/12", "value": "CAVALIERS 128-119 PACERS", "sub": "Adam Silver cân nhắc trận đấu 40 phút"},
            "9": {"label": "GOLF & QUẦN VỢT", "value": "WOODS TÁI XUẤT • FEDERER – NADAL", "sub": "Tiger Woods trở lại sau 867 ngày nghỉ"},
        },
        "slots": [
            _slot("title", 0, [_url(TT_TUCHINH_1)], "TUỔI TRẺ", "Lê Tú Chinh trở lại đường chạy Đại hội Thể thao toàn quốc 2026"),
            _slot("title", 0, [_url(SKY_WOODS_1)], "SKY SPORTS", "Tiger Woods sẵn sàng tái xuất tại Hero World Challenge"),
            _slot("title", 0, [_url(BBC_LITTLER)], "BBC SPORT", "Luke Littler và nhiều diễn biến nóng của thể thao thế giới"),
            # Câu 1: Lê Tú Chinh
            _slot("sentence", 1, [_url(TT_TUCHINH_1), _url(TT_TUCHINH_2)], "TUỔI TRẺ", "Nữ hoàng tốc độ một thời Lê Tú Chinh trở lại sau tám năm và chấn thương"),
            # Câu 2: Đinh Quang Kiệt
            _slot("sentence", 2, [_url(TN_KIET_1), _url(TN_KIET_2)], "THANH NIÊN", "Trung vệ cao 1m96 Đinh Quang Kiệt đối mặt áp lực tại Công an TP.HCM"),
            # Câu 3: PUBG PGC 2026
            _slot("sentence", 3, [_url(TT_PUBG_NEW)], "TUỔI TRẺ", "PUBG Việt Nam bước vào giải thế giới PGC 2026 thiếu vắng Himass và TanVuu"),
            # Câu 4: Lại Lý Huynh
            _slot("sentence", 4, [_url(TT_LLH_1)], "TUỔI TRẺ", "Lại Lý Huynh hưởng lợi khi làng cờ tướng Trung Quốc đổi cách tính bảng xếp hạng"),
            # Câu 5: Carlsen & Sindarov
            _slot("sentence", 5, [_url(VNE_CARLSEN)], "VNEXPRESS / FIDE", "Magnus Carlsen đánh giá cao nước thí xe táo bạo của Javokhir Sindarov"),
            # Câu 6: Hai CLB Trung Quốc thua AFC
            _slot("sentence", 6, [_url(TT_POHANG_SHANGHAI), _url(TT_RATCHABURI_BG)], "TUỔI TRẺ", "Shanghai Port và Beijing Guoan cùng nhận thất bại tại AFC Champions League Elite"),
            # Câu 7: NBA Cavaliers & Adam Silver
            _slot("sentence", 7, [_ddgs("Cleveland Cavaliers Indiana Pacers NBA basketball game")], "BING SEARCH", "Cleveland Cavaliers đánh bại Indiana Pacers 128-119 tại NBA sáng 2 tháng 12"),
            # Câu 8: NFL Panthers vs Buccaneers
            _slot("sentence", 8, [_url(BBC_PANTHERS)], "BBC SPORT", "Chuba Hubbard tỏa sáng giúp Carolina Panthers vượt qua Tampa Bay Buccaneers 38-20"),
            # Câu 9: Tiger Woods & Federer - Nadal
            _slot("sentence", 9, [_url(SKY_WOODS_2), _ddgs("Roger Federer Rafael Nadal tennis court Mallorca")], "SKY SPORTS / BING SEARCH", "Tiger Woods tái xuất sau 867 ngày và khoảnh khắc hội ngộ của Federer cùng Nadal"),
            # Câu 10: Littler, Allen, Dubois-Kabayel, Kenya McCarthy
            _slot("sentence", 10, [_url(BBC_LITTLER), _url(SKY_ALLEN)], "BBC SPORT / SKY SPORTS", "Luke Littler cổ vũ Man Utd trụ hạng và Mark Allen thắng ngày trở lại UK Championship"),
            _slot("sentence", 10, [_url(SKY_BOXING), _url(BBC_KENYA)], "SKY SPORTS / BBC SPORT", "Xúc tiến trận Dubois gặp Kabayel và Kenya chia tay HLV Benni McCarthy"),
        ],
    },
]
