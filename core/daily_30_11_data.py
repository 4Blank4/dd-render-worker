# -*- coding: utf-8 -*-
"""
daily_30_11_data.py — Dữ liệu kịch bản & kế hoạch hình ảnh bản tin 16:9 ngày 30.11.2026
Tuân thủ quy chuẩn Anti-Bundling (1 sự kiện / 1 vấn đề = 1 tin, 3–5 câu súc tích):
  - Intro (00): Song giọng Nữ & Nam, hide_title=True
  - 21 bản tin chính độc lập (01–21): mỗi tin 1 vấn đề rõ ràng, luân phiên Nam/Nữ
  - Mục 22 (CÁC TIN THỂ THAO KHÁC): 100% Giọng Nữ điểm nhanh 8 tin bên lề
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


def _local(p: str) -> tuple[str, str]:
    return ("local", p)


def _slot(slot_type: str, sent_idx: int, sources: List[tuple[str, str]], credit: str, desc: str) -> Dict[str, Any]:
    return {
        "type": slot_type,
        "sentence_idx": sent_idx,
        "sources": sources,
        "credit": credit,
        "desc": desc,
    }


# ── URL ảnh báo chí sạch gốc 29–30.11.2026 (Việt Nam & Thế giới) ──

# 1. V-League vòng 9 & Bóng đá Việt Nam
TN_HP_VT_1 = "https://images2.thanhnien.vn/528068263637045248/2026/11/29/17959534966754565676173657170456g6314023621468146139484f7c00bc94ebc915e78676d5752916-1795955636051520117388.jpeg"
VNE_DUYKHANG_1 = "https://i1-thethao.vnecdn.net/2026/11/29/1795954125579-g428685043937662-6628-2608-1795964764.jpg?w=1200&h=675&q=100&dpr=1&fit=crop&s=dDTAZsB6o4Y2E1YlRGQlvw"
VNE_DUYKHANG_2 = "https://i1-thethao.vnecdn.net/2026/11/29/1795954125579-g428685043937662-5424-5032-1795964764.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=472U4TY07FiIpfbUmuMlJw"
VNE_DUYKHANG_3 = "https://i1-thethao.vnecdn.net/2026/11/29/1795954125623-g428685043937662-3839-2787-1795964764.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=P6TkBoCDbsLmAE4lbsg6Pg"
TT_THECONG_1 = "https://cdn2.tuoitre.vn/471584752817336320/2026/11/29/the-cong-1-1795957305041719838086.jpeg"
TN_THECONG_2 = "https://images2.thanhnien.vn/528068263637045248/2026/11/29/20a-online-17959633900021863884154.jpg"

TN_TH_DN_1 = "https://images2.thanhnien.vn/528068263637045248/2026/11/29/thfc-vs-dnfc-minh-tu1-17959517128541078139817.jpg"
TN_TH_DN_2 = "https://images2.thanhnien.vn/528068263637045248/2026/11/29/thfc-vs-dnfc-minh-tu-179595171302183255755.jpg"
TN_TH_DN_CDV = "https://images2.thanhnien.vn/528068263637045248/2026/11/29/cdv-th-vs-dnai-minh-tu-179595277917320854126.jpg"
TN_VL_BXH_1 = "https://images2.thanhnien.vn/528068263637045248/2026/11/29/17959541604108217108177449037788g1930470924944573471aee42e1e582bdd44bef4251293ac2d58-17959549559911774162080.jpg"
TN_VL_BXH_2 = "https://images2.thanhnien.vn/528068263637045248/2026/11/29/17959534961728217108177449037788g193047092494457347122549f86bc1927185186203b6405847e-17959550398061836892137.jpg"

TN_CAHN_AFC = "https://images2.thanhnien.vn/528068263637045248/2026/11/29/17955252897644565676173657170456g6314023621468146139167fd7db599732e959660d09e675dd6b-1795950740460910527754.jpg"
TT_CAHN_AFC = "https://cdn2.tuoitre.vn/471584752817336320/2026/11/29/cong-an-ha-noi-vissel-1-1795938373377294540312.jpg"

VNE_LUC_1 = "https://i1-thethao.vnecdn.net/2026/11/29/nguye-n-lu-c-jpeg-1795930356-4057-1795930689.jpg?w=1200&h=675&q=100&dpr=1&fit=crop&s=mJgANcfcnxSv96DyOioBaA"
VNE_LUC_2 = "https://i1-thethao.vnecdn.net/2026/11/29/nguye-n-lu-c-3-5201-1795930689.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=hml18ISxxRgTcxqVbgGSjw"
DT_LUC_1 = "https://cdnphoto.dantri.com.vn/D7tcVo8TYkgpYPZsVTbQlrvSzKo=/thumb_w/1020/2026/11/29/21-1795935271925-17959352723451515878274-edited-1795944068678.jpg"
DT_LUC_2 = "https://cdnphoto.dantri.com.vn/Bj2KM35zl2sPopAlsdKyjRPgwog=/thumb_w/1020/2026/11/29/nguyen-luc-1795944184661.jpg"

# 2. Đại hội Thể thao toàn quốc 2026
TT_TAEK_1 = "https://cdn2.tuoitre.vn/471584752817336320/2026/11/29/khoi1260-1795934337677787510291.jpg"
TT_TAEK_2 = "https://cdn2.tuoitre.vn/471584752817336320/2026/11/29/khoi1383-17959362021581048073267.jpg"
TT_DAIHOI_1 = "https://cdn2.tuoitre.vn/471584752817336320/2026/11/30/tttq-30112026-edit-17959990957641033894072-471-274-1271-1802-crop-17959991814945729406.jpg"
TN_ATH_1 = "https://images2.thanhnien.vn/528068263637045248/2026/11/29/tnw-21b-online-17959633911182122802614.jpg"

TT_FUTSAL_1 = "https://cdn2.tuoitre.vn/471584752817336320/2026/11/29/thai-son-nam-1795952251479970888537.jpg"
TT_FUTSAL_2 = "https://cdn2.tuoitre.vn/471584752817336320/2026/11/29/nha-thi-dau-17959524081641802532877.jpg"

TT_BASKET_1 = "https://cdn2.tuoitre.vn/471584752817336320/2026/11/29/truong-thao-vy-bong-ro-dai-hoi-the-thao-toan-quoc-2-1795966333531345138406.jpg"
TT_BASKET_2 = "https://cdn2.tuoitre.vn/471584752817336320/2026/11/29/bong-ro-dai-hoi-the-thao-toan-quoc-2-17959663335361017058828.jpeg"
TT_BASKET_3 = "https://cdn2.tuoitre.vn/471584752817336320/2026/11/30/truong-thao-my-bong-ro-dai-hoi-the-thao-toan-quoc-1-17959663335271533509862-9-382-912-2107-crop-17959665471961279507967-77-0-903-1577-crop-17960010778831658461102.jpeg"

TT_U21_1 = "https://cdn2.tuoitre.vn/471584752817336320/2026/11/29/93618413210860426545847898835843664699599035n-1795972359938638554300.jpeg"
TT_U21_2 = "https://cdn2.tuoitre.vn/471584752817336320/2026/11/30/93213636811721220318582877280479009284254560n-17959741958531926004852-0-0-1072-2048-crop-17959742198771716075786-68-80-1047-1950-crop-1796000283053114481777.jpeg"

TT_THANHBAO_1 = "https://cdn2.tuoitre.vn/471584752817336320/2026/11/29/nguyen-thanh-bao-lai-ly-huynh-1-17959334705661310731605.jpg"
TT_THANHBAO_2 = "https://cdn2.tuoitre.vn/471584752817336320/2026/11/29/edit-nguyen-thanh-bao-17959330334371438408200.png"
TT_LAILYHUYNH = "https://cdn2.tuoitre.vn/471584752817336320/2026/10/6/lai-ly-huynh-ngu-duong-boi-2-17723556480921699572068-17912710112441764723885.jpg"

# 3. Bóng đá Quốc tế
TN_ARS_MC = "https://images2.thanhnien.vn/528068263637045248/2026/11/29/2026-11-29t181720z2014848447up1embt1esusgrtrmadp3soccer-england-ars-mci-17959768918871315365733.jpg"
DT_ARS_MC = "https://cdnphoto.dantri.com.vn/iq7js95mLHG9vEH_48vcfvrIBHM=/thumb_w/1020/2026/11/30/man-city-arsenal-1795978642703.jpg"
DT_HAALAND = "https://cdnphoto.dantri.com.vn/-uQ7zc5OoC1y5wHmhEygYxb2b_k=/thumb_w/1020/2026/11/30/haaland-1795978305672.jpg"
DT_TIMBER = "https://cdnphoto.dantri.com.vn/UEHA6HAJfFhp6ZGyjneboz_Ykeo=/thumb_w/1020/2026/11/30/timber-1795978429759.jpg"
SKY_TIMBER = "https://e0.365dm.com/26/11/1600x900/skysports-jurrien-timber-arsenal_7419949.jpg?20261129181943"
VNE_MC_ARS = "https://i1-thethao.vnecdn.net/2026/11/30/man-city-JPG-2672-1795977200.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=4JgX1EXisswA704l3AKqAg"

VNE_GYO_1 = "https://i1-thethao.vnecdn.net/2026/11/30/gyokeres-JPG-4643-1795993884.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=oxo4bX25Wp2ZdjUp5y3PZw"
VNE_VAR_1 = "https://i1-thethao.vnecdn.net/2026/11/30/var-jpeg-1795993783-7525-1795993885.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=vszuY1-A9xCWuPzrFQz8LA"
VNE_GYO_2 = "https://i1-thethao.vnecdn.net/2026/11/30/gyokeres-JPG-7503-1795992804.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=k-JOsU7uD-CtVCKajBHbNw"
VNE_GYO_3 = "https://i1-thethao.vnecdn.net/2026/11/30/gyokeres-jpeg-1795992794-1512-1795992804.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=mfP4Ovxcz42k3yNZ2-bV5g"
VNE_ARTETA = "https://i1-thethao.vnecdn.net/2026/11/30/AP26333645077480-9979-1795993291.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=upepG3VVrxj7fyO94ibwYA"
SKY_GYO = "https://e0.365dm.com/26/11/1600x900/skysports-viktor-gyokeres-arsenal_7420002.jpg?20261129184633"

DT_LIV_1 = "https://cdnphoto.dantri.com.vn/HhIXmUkmel-PAnZ7krxuglq0s0k=/thumb_w/1020/2026/11/29/liverpool-1795966392175.jpg"
DT_LIV_2 = "https://cdnphoto.dantri.com.vn/G70V95DN7D50ghaDdHPv54Tews4=/thumb_w/1020/2026/11/29/liverpool2-1795966835955.jpg"
VNE_LIV = "https://i1-thethao.vnecdn.net/2026/11/29/Liverpool-4796-1795961573.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=f3fMy9f4pDwUmJecD4MhTA"
VNE_BARCOLA = "https://iv1.vnecdn.net/thethao/images/web/2026/11/29/tien-dao-liverpool-bi-che-cuoi-voi-cu-sut-ra-bien-doc-1795961198.jpg?w=0&h=0&q=100&dpr=1&fit=crop&s=YX6t0Nmwutv-kad9Q4EbDQ"

VNE_POCH = "https://i1-thethao.vnecdn.net/2026/11/29/Pochettino-8742-1795967690.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=F4w9umSSy4rgZmRk4f8L8w"
VNE_PALACE = "https://i1-thethao.vnecdn.net/2026/11/29/crystal-palace-1795968793-4600-1795968796.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=Ixs90hrvCJ6ewC7By4TmOQ"
SKY_PALACE_HULL = "https://e0.365dm.com/26/11/1600x900/skysports-hull-mcburnie-palace_7419661.jpg?20261129154949"
SKY_FRANK = "https://e0.365dm.com/26/11/1600x900/skysports-thomas-frank-crystal-palace_7419672.png?20261129155158"
DT_MU_EXEC_1 = "https://cdnphoto.dantri.com.vn/R2F20HAsY7yQxOROrqEOv7z4rQY=/thumb_w/1020/2026/11/29/94809aeb-fc9f-43a5-9699-de262010bd25-1795941423837.jpg"
DT_MU_EXEC_2 = "https://cdnphoto.dantri.com.vn/1PN_-jhlO_p6f07axc729IWx4_E=/thumb_w/1020/2026/11/29/b9952f0b-bd1f-4a33-a8e2-5c31eb88193a-1795941451173.jpg"

VNE_BARCA_1 = "https://i1-thethao.vnecdn.net/2026/11/30/Barca-9308-1795972306.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=T28nNUIcyialcDhRQV-jZQ"
VNE_RAPHINHA = "https://i1-thethao.vnecdn.net/2026/11/30/Raphinha-8263-1795973424.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=MazaTbTrKbIvIbJJd1uEmw"
DT_BARCA_1 = "https://cdnphoto.dantri.com.vn/g-gRoxBoN4ZA3QhPTaGNWhwEeFY=/thumb_w/1020/2026/11/30/barcelona1-cropped-1795993329834.jpg"
DT_BARCA_2 = "https://cdnphoto.dantri.com.vn/aGx3J4V-92WixeDeYF014b1xcdY=/thumb_w/1020/2026/11/30/barca2-1795993319348.webp"

# 4. Thể thao Thế giới đa môn & Tin khác
SKY_F1_MERC = "https://e0.365dm.com/26/11/1600x900/skysports-kimi-antonelli-george-russell_7420021.jpg?20261129185651"
SKY_F1_RUSSELL = "https://e0.365dm.com/26/11/1600x900/skysports-f1-george-russell_7420135.jpg?20261129205731"
SKY_F1_FERRARI = "https://e0.365dm.com/26/11/1600x900/skysports-lewis-hamilton-charles-leclerc_7420132.jpg?20261129205313"
BBC_F1_1 = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/2de4/live/6bb3e2a0-ec3c-11f1-be29-e31c0c0834eb.jpg"
BBC_F1_2 = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/db24/live/a45d3200-ec3c-11f1-be29-e31c0c0834eb.jpg"
BBC_F1_3 = "https://ichef.bbci.co.uk/ace/standard/2560/cpsprodpb/3fda/live/4ec0d910-ec31-11f1-8af5-9744093ca9e9.jpg"

SKY_DAVIS_ITALY = "https://e0.365dm.com/26/11/1600x900/skysports-italy-davis-cup_7420188.jpg?20261129220556"
SKY_DAVIS_MUSETTI = "https://e0.365dm.com/26/11/1600x900/skysports-lorenzo-musetti-davis-cup_7420155.jpg?20261129212431"
SKY_DAVIS_ALCARAZ = "https://e0.365dm.com/26/11/1600x900/skysports-carlos-alcaraz-davis-cup_7420154.jpg?20261129212305"
DT_DAVIS_ALC = "https://cdnphoto.dantri.com.vn/C9wm4bBYTimJUsQqSiMFbXkTBF4=/thumb_w/1020/2026/11/30/alcaraz-1795994626311.jpeg"
DT_DAVIS_ITA = "https://cdnphoto.dantri.com.vn/Jq5YWg69zSPWkPyQxZNRCaVXIpY=/thumb_w/1020/2026/11/30/italy2-1795994627247.webp"
BBC_DAVIS = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/fb7e/live/2dcbebf0-ec4a-11f1-ab49-81fc5f09120f.jpg"

TT_CHESS_1 = "https://cdn2.tuoitre.vn/471584752817336320/2026/11/29/179599134449320643990500541560912543979831309363411c73288caf09930ee4d4879a5a3c6ecb8-17959918920111519617426.jpg"

SKY_RUGBY_1 = "https://e1.365dm.com/26/11/1600x900/skysports-lucu-dupont-bielle-biarrey_7420074.jpg"
SKY_RUGBY_2 = "https://e2.365dm.com/26/11/1600x900/skysports-attissogbe-france_7420077.jpg?20261129194156"
SKY_RUGBY_3 = "https://e0.365dm.com/26/11/1600x900/skysports-dupont-attissogbe_7420076.jpg?20261129194122"
SKY_RUGBY_4 = "https://e0.365dm.com/26/11/1600x900/skysports-libbok-south-africa_7420080.jpg?20261129194836"

VNE_JOSHUA = "https://i1-thethao.vnecdn.net/2026/11/29/Joshua-1795957789-8076-1795958202.webp?w=1020&h=0&q=100&dpr=1&fit=crop&s=L3O_UzignwzPjsFayH1meg"
VNE_FURY = "https://i1-thethao.vnecdn.net/2026/11/29/Fury-1795957860-8001-1795958202.webp?w=1020&h=0&q=100&dpr=1&fit=crop&s=08KPEPkIqfdrs1DAi1EIkA"

TN_QUANGVIET = "https://images2.thanhnien.vn/528068263637045248/2026/11/29/ong-quang-viet-trai-17959283799272082483858.jpg"
TT_KHAMMAI = "https://cdn2.tuoitre.vn/471584752817336320/2026/11/29/patiwat-khammai-thu-mon-thai-lan-17959825813901703804901-159-0-1024-1653-crop-17959825985281709453386.jpeg"
TN_NHATHOA = "https://images2.thanhnien.vn/528068263637045248/2026/11/29/atoo8403-1795947230269453324031.jpg"
TN_KIMYOUNG = "https://images2.thanhnien.vn/528068263637045248/2026/11/29/kim-young-1795969841523370282430.jpg"
TT_FAN = "https://cdn2.tuoitre.vn/471584752817336320/2024/8/4/fan-zhendong-bong-ban-olympic-2024-phan-chan-dong-1722777980067152067869.jpg"
TT_LIANG = "https://cdn2.tuoitre.vn/471584752817336320/2026/11/29/luong-tinh-con-1795958889117162226908.jpg"
TT_CEJUDO_1 = "https://cdn2.tuoitre.vn/471584752817336320/2026/11/29/song-yadong-cejudo-1-17959490975541538464677.jpg"
TT_CEJUDO_2 = "https://cdn2.tuoitre.vn/471584752817336320/2026/11/29/song-yadong-cejudo-2-1795949566402633984001.jpg"
BBC_DARTS = "https://ichef.bbci.co.uk/ace/standard/813/cpsprodpb/fc83/live/6bac4e40-ec4c-11f1-9d37-813188a1f0b2.jpg"
TT_CR7 = "https://cdn2.tuoitre.vn/471584752817336320/2026/10/24/edit-ronaldo-982-17928043251061462501470.png"


# ── DỮ LIỆU INTRO (CẢNH 00 — SONG GIỌNG NỮ & NAM) ──
INTRO_DATA: Dict[str, Any] = {
    "id": 0,
    "art_id": "intro_00",
    "group": "TÂM ĐIỂM THỂ THAO 30.11.2026",
    "title": "",
    "hide_title": True,
    "summary": (
        "Chào mừng quý vị đến với Điểm Đọc trong bản tin tổng hợp thể thao ngày 30 tháng 11 năm 2026, cập nhật những diễn biến nóng nhất của thể thao Việt Nam và thế giới. "
        "Tại sân cỏ quốc nội, Hải Phòng tạo nên màn rượt đuổi 3-2 trước Thể Công Viettel trong hiệp một bùng nổ bàn thắng, còn đoàn TP.HCM chạm mốc 120 huy chương vàng tại Đại hội Thể thao toàn quốc. "
        "Trên đấu trường châu Âu, tâm điểm Ngoại hạng Anh giữa Arsenal và Manchester City khép lại với tỷ số hòa 2-2 cùng làn sóng tranh cãi VAR dữ dội, trong khi Barcelona đè bẹp Deportivo 5-1 để bỏ xa Real Madrid sáu điểm. "
        "Ở các môn thể thao thế giới, Kimi Antonelli thắng áp đảo tại chặng đua Formula 1 Qatar, Italy vô địch Davis Cup năm thứ tư liên tiếp và trận tranh ngôi Vua cờ 2026 chứng kiến bước ngoặt đầu tiên ở ván năm."
    ),
    "source": "Thanh Niên / VnExpress / Tuổi Trẻ / Dân Trí / BBC Sport / Sky Sports / The Guardian",
    "news_source": "VIỆT NAM & THẾ GIỚI",
    "credit": "ĐIỂM ĐỌC TỔNG HỢP",
    "hide_date_chip": False,
    "voice_preset": "mixed",
    "voice_segments": [
        {
            "voice_preset": "secondary",
            "text": "Chào mừng quý vị đến với Điểm Đọc trong bản tin tổng hợp thể thao ngày 30 tháng 11 năm 2026, cập nhật những diễn biến nóng nhất của thể thao Việt Nam và thế giới.",
        },
        {
            "voice_preset": "primary",
            "text": "Tại sân cỏ quốc nội, Hải Phòng tạo nên màn rượt đuổi 3-2 trước Thể Công Viettel trong hiệp một bùng nổ bàn thắng, còn đoàn TP.HCM chạm mốc 120 huy chương vàng tại Đại hội Thể thao toàn quốc.",
        },
        {
            "voice_preset": "secondary",
            "text": "Trên đấu trường châu Âu, tâm điểm Ngoại hạng Anh giữa Arsenal và Manchester City khép lại với tỷ số hòa 2-2 cùng làn sóng tranh cãi VAR dữ dội, trong khi Barcelona đè bẹp Deportivo 5-1 để bỏ xa Real Madrid sáu điểm.",
        },
        {
            "voice_preset": "primary",
            "text": "Ở các môn thể thao thế giới, Kimi Antonelli thắng áp đảo tại chặng đua Formula 1 Qatar, Italy vô địch Davis Cup năm thứ tư liên tiếp và trận tranh ngôi Vua cờ 2026 chứng kiến bước ngoặt đầu tiên ở ván năm.",
        },
    ],
    "stat_badges": {
        "1": {"label": "BẢN TIN NGÀY", "value": "30.11.2026", "sub": "Toàn cảnh Việt Nam & Thế giới"},
        "2": {"label": "V-LEAGUE & ĐẠI HỘI", "value": "HẢI PHÒNG 3-2 • TP.HCM 120 HCV", "sub": "Sân Lạch Tray bùng nổ; cuộc đua huy chương gay cấn"},
        "3": {"label": "BÓNG ĐÁ CHÂU ÂU", "value": "ARSENAL 2-2 MAN CITY • BARCA 5-1", "sub": "Bão VAR tại Emirates; Raphinha lập hat-trick"},
        "4": {"label": "THỂ THAO THẾ GIỚI", "value": "F1 QATAR • DAVIS CUP • VUA CỜ", "sub": "Antonelli thắng lớn; Italy vô địch 4 năm liền"},
    },
    "slots": [
        # Câu 1 (4 ảnh)
        _slot("sentence", 1, [_url(DT_ARS_MC)], "DÂN TRÍ / GETTY", "Cuộc thư hùng căng thẳng giữa Arsenal và Manchester City tại sân Emirates"),
        _slot("sentence", 1, [_url(TN_HP_VT_1)], "THANH NIÊN / CLB HẢI PHÒNG", "Màn rượt đuổi tỷ số nghẹt thở giữa Hải Phòng và Thể Công Viettel"),
        _slot("sentence", 1, [_url(TT_FUTSAL_1)], "TUỔI TRẺ / QUANG ĐỊNH", "Không khí sôi động tại Đại hội Thể thao toàn quốc 2026"),
        _slot("sentence", 1, [_url(SKY_F1_MERC)], "SKY SPORTS", "Đội đua Mercedes thống trị chặng Formula 1 Qatar Grand Prix"),
        # Câu 2 (4 ảnh)
        _slot("sentence", 2, [_url(VNE_DUYKHANG_1)], "VNEXPRESS / PHÚC HƯNG", "Tiền đạo trẻ Hoàng Trọng Duy Khang ghi bàn giúp Hải Phòng thắng 3-2"),
        _slot("sentence", 2, [_url(TT_THECONG_1)], "TUỔI TRẺ / ĐẠI DƯƠNG", "Thể Công Viettel lún sâu với chuỗi 13 trận liên tiếp không thắng"),
        _slot("sentence", 2, [_url(TT_TAEK_1)], "TUỔI TRẺ / QUANG ĐỊNH", "Đoàn chủ nhà TP.HCM bứt phá đạt mốc 120 huy chương vàng"),
        _slot("sentence", 2, [_url(TT_DAIHOI_1)], "TUỔI TRẺ / QUANG ĐỊNH", "Hà Nội bám đuổi quyết liệt TP.HCM trên bảng tổng sắp huy chương"),
        # Câu 3 (4 ảnh)
        _slot("sentence", 3, [_url(TN_ARS_MC)], "THANH NIÊN / REUTERS", "Arsenal hai lần gỡ hòa trước Manchester City trong trận cầu tâm điểm vòng 12"),
        _slot("sentence", 3, [_url(VNE_GYO_1)], "VNEXPRESS / AP", "Pha chạm tay gây tranh cãi của Viktor Gyökeres ở phút bù giờ cuối cùng"),
        _slot("sentence", 3, [_url(VNE_BARCA_1)], "VNEXPRESS / EFE", "Barcelona thắng đậm Deportivo 5-1 để độc chiếm ngôi đầu La Liga"),
        _slot("sentence", 3, [_url(DT_BARCA_1)], "DÂN TRÍ / GETTY", "Raphinha và Lamine Yamal tỏa sáng đưa Barcelona bỏ xa Real Madrid sáu điểm"),
        # Câu 4 (4 ảnh)
        _slot("sentence", 4, [_url(BBC_F1_1)], "BBC SPORT", "Nhà vô địch thế giới Kimi Antonelli giành chiến thắng thứ 10 trong mùa tại Lusail"),
        _slot("sentence", 4, [_url(SKY_DAVIS_ITALY)], "SKY SPORTS", "Đội tuyển quần vợt Italy ăn mừng chức vô địch Davis Cup thứ tư liên tiếp"),
        _slot("sentence", 4, [_url(TT_CHESS_1)], "TUỔI TRẺ / FIDE", "Javokhir Sindarov tạo bước ngoặt trước Gukesh Dommaraju ở ván năm trận tranh ngôi Vua cờ"),
        _slot("sentence", 4, [_url(SKY_RUGBY_1)], "SKY SPORTS", "Tuyển Pháp vô địch Nations Championship sau màn lội ngược dòng trước Nam Phi"),
    ],
}


NEWS_SPECS: List[Dict[str, Any]] = [
    # 01 (Nam — HẢI PHÒNG THẮNG THỂ CÔNG VIETTEL 3-2)
    {
        "id": 1,
        "art_id": "art_01",
        "group": "VÒNG 9 V-LEAGUE",
        "title": "Hải Phòng thắng ngược Thể Công Viettel 3-2, đội bóng áo lính nối dài 13 trận không thắng",
        "summary": (
            "Tối 29 tháng 11 trên sân Lạch Tray, câu lạc bộ Hải Phòng và Thể Công Viettel cống hiến hiệp một rực lửa với năm bàn thắng được ghi. "
            "Camilo Minh mở tỷ số cho đội chủ nhà ở phút 21 sau sai lầm của thủ môn Nguyễn Văn Việt, trước khi Hernandes Rodrigues và Khuất Văn Khang giúp đội khách dẫn ngược 2-1. "
            "Tuy nhiên, chân sút 18 tuổi Hoàng Trọng Duy Khang gỡ hòa 2-2 ở phút 38 để trở thành cầu thủ trẻ nhất ghi bàn tại V-League 2026-2027, rồi đội trưởng Nguyễn Hữu Sơn sút xa gần 30 mét ấn định thắng lợi 3-2 ở phút 44. "
            "Kết quả này đưa Hải Phòng lên hạng tám với 13 điểm, còn Thể Công Viettel nối dài chuỗi 13 trận liên tiếp không thắng trên mọi đấu trường và rơi xuống vị trí áp chót với sáu điểm."
        ),
        "source": "Thanh Niên / Tuổi Trẻ / VnExpress",
        "news_source": "THANH NIÊN / VNEXPRESS",
        "credit": "THANH NIÊN / VPF",
        "stat_badges": {
            "1": {"label": "SÂN LẠCH TRAY TỐI 29/11", "value": "HẢI PHÒNG 3-2 VIETTEL", "sub": "5 bàn thắng bùng nổ ngay trong hiệp 1"},
            "3": {"label": "KỶ LỤC MÙA GIẢI", "value": "DUY KHANG (18 TUỔI)", "sub": "Cầu thủ trẻ nhất ghi bàn tại V-League 2026-2027"},
            "4": {"label": "KHỦNG HOẢNG ÁO LÍNH", "value": "13 TRẬN KHÔNG THẮNG", "sub": "Thể Công Viettel tụt xuống hạng 13 (6 điểm)"},
        },
        "slots": [
            _slot("title", 0, [_url(TN_HP_VT_1)], "THANH NIÊN / CLB HẢI PHÒNG", "Các cầu thủ Hải Phòng ăn mừng bàn thắng vào lưới Thể Công Viettel trên sân Lạch Tray"),
            _slot("title", 0, [_url(TT_THECONG_1)], "TUỔI TRẺ / ĐẠI DƯƠNG", "Thể Công Viettel tiếp tục lún sâu vào khủng hoảng sau trận thua thứ ba liên tiếp"),
            _slot("sentence", 1, [_url("https://static-images.vnncdn.net/vps_images_publish/000001/000003/2025/5/23/the-cong-viettel-vs-hai-phong-96472.jpg?width=0&s=JniBE9rIhNfYyKAe6BmIuw")], "VIETNAMNET", "Bầu không khí nảy lửa tại Lạch Tray chứng kiến năm bàn thắng trong hiệp một"),
            _slot("sentence", 2, [_url(TN_HP_VT_1)], "THANH NIÊN / CLB HẢI PHÒNG", "Hải Phòng và Thể Công Viettel rượt đuổi tỷ số nghẹt thở ngay hiệp một"),
            _slot("sentence", 3, [_url(VNE_DUYKHANG_1)], "VNEXPRESS / PHÚC HƯNG", "Hoàng Trọng Duy Khang dứt điểm góc xa gỡ hòa 2-2 ở 18 tuổi 109 ngày"),
            _slot("sentence", 3, [_url(VNE_DUYKHANG_2)], "VNEXPRESS / PHÚC HƯNG", "Pha ăn mừng đầy phấn khích của tài năng trẻ gốc Huế trên sân Lạch Tray"),
            _slot("sentence", 4, [_url(VNE_DUYKHANG_3), _url(TT_THECONG_1)], "VNEXPRESS / TUỔI TRẺ", "Hải Phòng vươn lên hạng tám còn Thể Công Viettel chìm ở vị trí áp chót"),
        ],
    },

    # 02 (Nữ — THANH HÓA HẠ ĐỒNG NAI 1-0 & BXH V-LEAGUE)
    {
        "id": 2,
        "art_id": "art_02",
        "group": "VÒNG 9 V-LEAGUE",
        "title": "Thanh Hóa hạ Đồng Nai 1-0, bảng xếp hạng V-League căng thẳng sau vòng chín",
        "summary": (
            "Ở cặp đấu còn lại ngày 29 tháng 11, đội chót bảng Đồng Nai tiếp tục thiếu vắng đội trưởng Nguyễn Công Phượng do chấn thương trong chuyến làm khách trên sân Thanh Hóa. "
            "Dù chơi phòng ngự đầy nỗ lực trong hiệp một, đội bóng của huấn luyện viên Nguyễn Việt Thắng vẫn gục ngã ở phút 58 sau pha dứt điểm cận thành của tiền đạo Saliou Guindo. "
            "Thất bại 0-1 khiến Đồng Nai chôn chân ở đáy bảng với vỏn vẹn bốn điểm và mới ghi được hai bàn sau chín vòng đấu. "
            "Trong khi đó, Thanh Hóa vươn lên hạng năm với 15 điểm bằng Công an Hà Nội, bám đuổi đội nhì bảng bất bại Sông Lam Nghệ An có 17 điểm và đội dẫn đầu Thép Xanh Nam Định đang sở hữu 20 điểm."
        ),
        "source": "Thanh Niên / Tuổi Trẻ / Dân Trí",
        "news_source": "THANH NIÊN / TUỔI TRẺ",
        "credit": "THANH NIÊN / MINH TÚ",
        "stat_badges": {
            "2": {"label": "BÀN THẮNG DUY NHẤT", "value": "THANH HÓA 1-0 ĐỒNG NAI", "sub": "Saliou Guindo lập công ở phút 58"},
            "3": {"label": "ĐÁY BẢNG V-LEAGUE", "value": "ĐỒNG NAI 4 ĐIỂM", "sub": "Vắng Công Phượng; mới ghi 2 bàn sau 9 vòng"},
            "4": {"label": "NHÓM DẪN ĐẦU", "value": "NAM ĐỊNH 20 • SLNA 17", "sub": "Thanh Hóa đạt 15 điểm, vươn lên hạng 5"},
        },
        "slots": [
            _slot("title", 0, [_url(TN_TH_DN_1)], "THANH NIÊN / MINH TÚ", "Màn so tài quyết liệt giữa câu lạc bộ Thanh Hóa và Đồng Nai chiều tối 29 tháng 11"),
            _slot("title", 0, [_url(TN_VL_BXH_1)], "THANH NIÊN / VPF", "Thép Xanh Nam Định tiếp tục dẫn đầu bảng xếp hạng V-League sau vòng chín"),
            _slot("sentence", 1, [_url(TN_TH_DN_2)], "THANH NIÊN / MINH TÚ", "Đồng Nai thi đấu đầy cố gắng khi thiếu vắng ngôi sao Nguyễn Công Phượng"),
            _slot("sentence", 2, [_url(TN_TH_DN_1)], "THANH NIÊN / MINH TÚ", "Saliou Guindo tận dụng cơ hội trong vòng cấm ghi bàn duy nhất ở phút 58"),
            _slot("sentence", 3, [_url(TN_TH_DN_CDV)], "THANH NIÊN / MINH TÚ", "Khán giả xứ Thanh cổ vũ cuồng nhiệt giúp đội nhà giành trọn ba điểm"),
            _slot("sentence", 4, [_url(TN_VL_BXH_2)], "THANH NIÊN / VPF", "Sông Lam Nghệ An bất bại giữ ngôi nhì bảng, chỉ kém Nam Định ba điểm"),
        ],
    },

    # 03 (Nam — BÓNG ĐÁ VIỆT NAM ÁP SÁT SINGAPORE & TIỀN THƯỞNG CAHN)
    {
        "id": 3,
        "art_id": "art_03",
        "group": "ĐẤU TRƯỜNG CHÂU Á",
        "title": "Bóng đá Việt Nam áp sát Singapore trên bảng xếp hạng AFC, CAHN nhận thưởng hơn 27 tỷ đồng",
        "summary": (
            "Theo thống kê mới nhất từ chuyên trang Footy Rankings cuối tuần qua, bóng đá Việt Nam đã thu hẹp cách biệt với Singapore trên bảng xếp hạng các giải vô địch câu lạc bộ Đông Á xuống chỉ còn 0,013 điểm. "
            "Cụ thể, Việt Nam đạt 39,075 điểm ở vị trí thứ tám và tiến sát ngưỡng vượt qua hạng bảy của Singapore đang giữ 39,088 điểm để giành lại suất trực tiếp dự AFC Champions League Elite. "
            "Động lực lớn nhất cho bước nhảy vọt này đến từ màn trình diễn ấn tượng của câu lạc bộ Công an Hà Nội với hai chiến thắng trước Cảng Thượng Hải và Vissel Kobe. "
            "Nhờ thành tích sau năm lượt trận vòng phân hạng, đội bóng ngành công an đã tích lũy được 1,05 triệu USD tiền thưởng, tương đương khoảng 27,13 tỷ đồng và đứng thứ 13 châu lục."
        ),
        "source": "Tuổi Trẻ / Thanh Niên",
        "news_source": "TUỔI TRẺ / THANH NIÊN",
        "credit": "THANH NIÊN / CAHN FC",
        "stat_badges": {
            "1": {"label": "FOOTY RANKINGS ĐÔNG Á", "value": "CHỈ KÉM 0,013 ĐIỂM", "sub": "Việt Nam (39,075) áp sát Singapore (39,088)"},
            "4": {"label": "TIỀN THƯỞNG CHÂU LỤC", "value": "1,05 TRIỆU USD (~27,13 TỶ)", "sub": "CAHN xếp thứ 13 nhóm nhận thưởng cao nhất AFC"},
        },
        "slots": [
            _slot("title", 0, [_url(TN_CAHN_AFC)], "THANH NIÊN / CAHN FC", "Công an Hà Nội thi đấu ấn tượng tại đấu trường AFC Champions League Elite"),
            _slot("title", 0, [_url(TT_CAHN_AFC)], "TUỔI TRẺ / CAHN FC", "Chiến thắng trước Vissel Kobe giúp bóng đá Việt Nam bứt phá điểm số châu Á"),
            _slot("sentence", 1, [_url(TT_CAHN_AFC)], "TUỔI TRẺ / CAHN FC", "Việt Nam chỉ còn kém Singapore đúng 0,013 điểm trong cuộc đua suất hạng bảy"),
            _slot("sentence", 2, [_ddgs("Cong An Ha Noi AFC Champions League match")], "BING SEARCH", "Suất tham dự giải đấu cấp câu lạc bộ hàng đầu châu Á đang ở rất gần Việt Nam"),
            _slot("sentence", 3, [_url(TN_CAHN_AFC)], "THANH NIÊN / CAHN FC", "Công an Hà Nội liên tiếp đánh bại các đại diện mạnh từ Trung Quốc và Nhật Bản"),
            _slot("sentence", 4, [_ddgs("Alexandre Polking Cong An Ha Noi coach")], "BING SEARCH", "Khoản thưởng 1,05 triệu USD sẽ còn tăng nếu thầy trò HLV Polking vào vòng 16 đội"),
        ],
    },

    # 04 (Nữ — CHU NGỌC NGUYỄN LỰC TOP CHÂU Á TẠI U17 WORLD CUP 2026)
    {
        "id": 4,
        "art_id": "art_04",
        "group": "U17 WORLD CUP 2026",
        "title": "Chu Ngọc Nguyễn Lực lọt nhóm thống kê hàng đầu châu Á tại U17 World Cup 2026",
        "summary": (
            "Dù đội tuyển U17 Việt Nam khép lại hành trình vòng bảng U17 World Cup 2026 tại Qatar, tiền vệ Chu Ngọc Nguyễn Lực vẫn để lại hàng loạt thông số chuyên môn nổi bật. "
            "Qua ba trận đấu, cầu thủ mang áo số 10 thực hiện 11 pha rê bóng qua người thành công với tỷ lệ 50 phần trăm, xếp hạng năm toàn giải và là đại diện duy nhất của châu Á góp mặt trong top 10. "
            "Không chỉ giàu kỹ thuật, Nguyễn Lực còn đứng thứ sáu toàn giải và dẫn đầu châu Á về cường độ bứt tốc với trung bình 11 lần nước rút mỗi 90 phút, cùng quãng đường di chuyển 9,7 ki-lô-mét. "
            "Ngoài ra, tài năng trẻ thuộc biên chế Hà Nội FC còn dẫn đầu giải về số bàn thắng từ các tình huống cố định với hai pha lập công vào lưới U17 Bỉ và U17 New Zealand."
        ),
        "source": "Dân Trí / VnExpress",
        "news_source": "DÂN TRÍ / VNEXPRESS",
        "credit": "DÂN TRÍ / VFF",
        "stat_badges": {
            "2": {"label": "KỸ THUẬT CÁ NHÂN", "value": "TOP 5 RÊ BÓNG WORLD CUP", "sub": "11 lần qua người thành công (duy nhất châu Á)"},
            "3": {"label": "NỀN TẢNG THỂ LỰC", "value": "TOP 6 BỨT TỐC • 9,7 KM/TRẬN", "sub": "Trung bình 11 lần nước rút mỗi 90 phút"},
            "4": {"label": "TÌNH HUỐNG CỐ ĐỊNH", "value": "2 BÀN THẮNG ĐẲNG CẤP", "sub": "Ghi bàn trước U17 Bỉ và U17 New Zealand"},
        },
        "slots": [
            _slot("title", 0, [_url(VNE_LUC_1)], "VNEXPRESS / VFF", "Tiền vệ Chu Ngọc Nguyễn Lực tỏa sáng rực rỡ trong màu áo U17 Việt Nam"),
            _slot("title", 0, [_url(DT_LUC_1)], "DÂN TRÍ / VFF", "Nguyễn Lực sở hữu nhiều chỉ số thống kê đứng đầu châu Á tại Qatar"),
            _slot("sentence", 1, [_url(DT_LUC_2)], "DÂN TRÍ / VFF", "Nhạc trưởng số 10 chơi nổi bật trước các đối thủ hàng đầu thế giới"),
            _slot("sentence", 2, [_url("https://vstatic.vietnam.vn/vietnam/resource/IMAGE/2026/11/27/1795712767908_17956997605117038654571401170666g8366964996231194713fdb0084cfe60d8008c46dcfc9bad6836-17957109376261295135427-445-269-1400-2092-crop-179571127940912748.jpeg")], "VFF / VIETNAM.VN", "Nguyễn Lực xếp hạng năm toàn giải về số pha rê bóng qua người thành công"),
            _slot("sentence", 3, [_url(DT_LUC_1)], "DÂN TRÍ / VFF", "Cầu thủ của Hà Nội FC di chuyển trung bình 9,7 ki-lô-mét mỗi 90 phút"),
            _slot("sentence", 4, [_url(VNE_LUC_1)], "VNEXPRESS / VFF", "Hai siêu phẩm đá phạt giúp Nguyễn Lực dẫn đầu giải về bàn thắng cố định"),
        ],
    },

    # 05 (Nam — BẢNG TỔNG SẮP ĐẠI HỘI TDTT TOÀN QUỐC 2026)
    {
        "id": 5,
        "art_id": "art_05",
        "group": "ĐẠI HỘI TDTT TOÀN QUỐC 2026",
        "title": "TP.HCM chạm mốc 120 huy chương vàng, Hà Nội bứt phá rút ngắn cách biệt trên bảng tổng sắp",
        "summary": (
            "Tính đến hết ngày thi đấu 29 tháng 11 tại Đại hội Thể thao toàn quốc 2026, đoàn chủ nhà TP.HCM tiếp tục dẫn đầu bảng tổng sắp với 120 huy chương vàng, 98 huy chương bạc và 124 huy chương đồng. "
            "Một trong những điểm tựa giúp TP.HCM giữ vững ngôi đầu là môn Taekwondo khi khép lại trưa 29 tháng 11 với bảy huy chương vàng, qua đó lần thứ ba liên tiếp đứng nhất toàn đoàn. "
            "Ở phía sau, đoàn Hà Nội tăng tốc mạnh mẽ khi giành thêm 16 huy chương vàng trong ngày để nâng tổng thành tích lên 105 huy chương vàng, nổi bật với kỷ lục đại hội 353 điểm ở cự ly 30 mét cung một dây của cung thủ Hoàng Phương Thảo. "
            "Xếp ở các vị trí tiếp theo trong nhóm dẫn đầu lần lượt là Quân đội với 49 huy chương vàng, Công an Nhân dân 40 huy chương vàng và Hải Phòng 34 huy chương vàng."
        ),
        "source": "Tuổi Trẻ / Thanh Niên",
        "news_source": "TUỔI TRẺ / THANH NIÊN",
        "credit": "TUỔI TRẺ / QUANG ĐỊNH",
        "stat_badges": {
            "1": {"label": "DẪN ĐẦU BẢNG TỔNG SẮP", "value": "TP.HCM 120 HCV (342 HC)", "sub": "Nhất toàn đoàn Taekwondo lần thứ 3 liên tiếp"},
            "3": {"label": "BÁM ĐUỔI QUYẾT LIỆT", "value": "HÀ NỘI 105 HCV", "sub": "Tăng 16 HCV trong ngày; kỷ lục bắn cung 30m"},
            "4": {"label": "TOP 5 TOÀN ĐOÀN", "value": "QUÂN ĐỘI 49 • CAND 40", "sub": "Hải Phòng xếp hạng 5 với 34 huy chương vàng"},
        },
        "slots": [
            _slot("title", 0, [_url(TT_DAIHOI_1)], "TUỔI TRẺ / QUANG ĐỊNH", "Cuộc đua huy chương giữa TP.HCM và Hà Nội bước vào giai đoạn nước rút"),
            _slot("title", 0, [_url(TT_TAEK_1)], "TUỔI TRẺ / QUANG ĐỊNH", "Đội Taekwondo TP.HCM giành ngôi nhất toàn đoàn với bảy huy chương vàng"),
            _slot("sentence", 1, [_url(TT_DAIHOI_1)], "TUỔI TRẺ / QUANG ĐỊNH", "TP.HCM đạt tổng cộng 342 huy chương các loại sau ngày thi đấu 29 tháng 11"),
            _slot("sentence", 2, [_url(TT_TAEK_2)], "TUỔI TRẺ / QUANG ĐỊNH", "Lý Hồng Phúc cùng đồng đội khép lại môn Taekwondo bằng tấm HCV đối kháng nam"),
            _slot("sentence", 3, [_url(TN_ATH_1)], "THANH NIÊN / KHẢ HÒA", "Đoàn Hà Nội bứt phá mạnh mẽ lên mốc 105 huy chương vàng trên nhiều mặt trận"),
            _slot("sentence", 4, [_url("https://htv.mediacdn.vn/zoom/1200_630/155334506109014016/2026/11/27/dai-hoi-the-thao-toan-quoc-x-17957863579621699374538-15-0-685-1280-crop-179578678243266070089.jpg")], "HTV THỂ THAO", "Quân đội và Công an Nhân dân giữ vững hai vị trí tiếp theo trong top 4"),
        ],
    },

    # 06 (Nữ — FUTSAL NAM TP.HCM GIẢI CƠN KHÁT VÀNG SAU 12 NĂM)
    {
        "id": 6,
        "art_id": "art_06",
        "group": "ĐẠI HỘI TDTT TOÀN QUỐC 2026",
        "title": "Thắng Hà Nội 5-2, futsal nam TP.HCM giải cơn khát huy chương vàng Đại hội sau 12 năm",
        "summary": (
            "Chiều 29 tháng 11 tại nhà thi đấu futsal phường Chánh Hưng chật kín khán giả, trận chung kết môn futsal nam Đại hội Thể thao toàn quốc 2026 diễn ra đầy kịch tính giữa TP.HCM và Hà Nội. "
            "Đại diện thủ đô hai lần vươn lên dẫn trước trong hiệp một nhờ các pha lập công của Nguyễn Đa Hải và Nguyễn Trọng Kiên, xen giữa là bàn gỡ hòa của Nguyễn Thanh Tâm. "
            "Sang hiệp hai, bản lĩnh của dàn sao đội chủ nhà lên tiếng đúng lúc để lội ngược dòng ghi liền bốn bàn, khép lại trận đấu với chiến thắng thuyết phục 5-2. "
            "Tấm huy chương vàng danh giá này giúp futsal TP.HCM đòi lại món nợ trước chính Hà Nội ở chung kết bốn năm trước và chấm dứt 12 năm chờ đợi ngôi vương Đại hội."
        ),
        "source": "Tuổi Trẻ",
        "news_source": "TUỔI TRẺ",
        "credit": "TUỔI TRẺ / QUANG ĐỊNH",
        "stat_badges": {
            "1": {"label": "CHUNG KẾT CHÁNH HƯNG", "value": "TP.HCM 5-2 HÀ NỘI", "sub": "Nhà thi đấu chật kín khán giả cổ vũ"},
            "4": {"label": "CỘT MỐC LỊCH SỬ", "value": "CHẤM DỨT 12 NĂM CHỜ ĐỢI", "sub": "Đòi nợ thất bại trước Hà Nội cách đây 4 năm"},
        },
        "slots": [
            _slot("title", 0, [_url(TT_FUTSAL_1)], "TUỔI TRẺ / QUANG ĐỊNH", "Đội futsal nam TP.HCM thi đấu bùng nổ để thắng ngược Hà Nội 5-2"),
            _slot("title", 0, [_url(TT_FUTSAL_2)], "TUỔI TRẺ / QUANG ĐỊNH", "Khán giả lấp kín khán đài nhà thi đấu Chánh Hưng chiều 29 tháng 11"),
            _slot("sentence", 1, [_url("https://static.bongda24h.vn/medias/original/2026/04/23/futsal-thai-son-nam-2304205852.jpg")], "BÓNG ĐÁ 24H", "Ban tổ chức phải đóng cửa sớm vì lượng người hâm mộ vượt quá sức chứa"),
            _slot("sentence", 2, [_url(TT_FUTSAL_1)], "TUỔI TRẺ / QUANG ĐỊNH", "Hà Nội khởi đầu tốt khi khép lại hiệp một với lợi thế dẫn 2-1"),
            _slot("sentence", 3, [_ddgs("Chau Doan Phat futsal TP HCM thi dau")], "BING SEARCH", "Các cầu thủ TP.HCM bùng nổ trong hiệp hai để thắng chung cuộc 5-2"),
            _slot("sentence", 4, [_url(TT_FUTSAL_2)], "TUỔI TRẺ / QUANG ĐỊNH", "Chức vô địch giải cơn khát vàng Đại hội kéo dài suốt 12 năm của futsal TP.HCM"),
        ],
    },

    # 07 (Nam — BÓNG RỔ TP.HCM VÀ CẶP SONG SINH TRƯƠNG THẢO VY - THẢO MY)
    {
        "id": 7,
        "art_id": "art_07",
        "group": "ĐẠI HỘI TDTT TOÀN QUỐC 2026",
        "title": "Cặp song sinh Việt kiều Trương Thảo Vy và Thảo My đưa bóng rổ nữ TP.HCM vào chung kết Đại hội",
        "summary": (
            "Tại bán kết môn bóng rổ nữ 5x5 Đại hội Thể thao toàn quốc 2026 chiều 29 tháng 11, đội tuyển TP.HCM trình diễn sức mạnh vượt trội khi đánh bại Công an Nhân dân với tỷ số cách biệt 96-31. "
            "Cặp song sinh Việt kiều Trương Thảo Vy và Trương Thảo My, những người từng mang về huy chương vàng SEA Games 2023, tiếp tục làm đầu tàu dẫn dắt lối chơi khi riêng Thảo Vy ghi tới 18 điểm. "
            "Ở trận bán kết còn lại, đội nữ Hà Nội vượt qua Cần Thơ 61-55 để tạo nên cuộc đại chiến tranh huy chương vàng với chủ nhà TP.HCM. "
            "Niềm vui của bóng rổ thành phố mang tên Bác còn được nhân đôi khi đội tuyển nam TP.HCM cũng đánh bại Hà Nội ở bán kết để giành vé vào chung kết."
        ),
        "source": "Tuổi Trẻ",
        "news_source": "TUỔI TRẺ",
        "credit": "TUỔI TRẺ / ĐỨC LONG",
        "stat_badges": {
            "1": {"label": "BÁN KẾT NỮ 5X5", "value": "TP.HCM 96-31 CAND", "sub": "Thắng lợi cách biệt tới 65 điểm"},
            "2": {"label": "SONG SINH TỎA SÁNG", "value": "TRƯƠNG THẢO VY 18 ĐIỂM", "sub": "Cùng Trương Thảo My dẫn dắt lối chơi TP.HCM"},
        },
        "slots": [
            _slot("title", 0, [_url(TT_BASKET_1)], "TUỔI TRẺ / ĐỨC LONG", "Trương Thảo Vy dẫn đầu danh sách ghi điểm đưa TP.HCM vào chung kết"),
            _slot("title", 0, [_url(TT_BASKET_3)], "TUỔI TRẺ / ĐỨC LONG", "Trương Thảo My góp công lớn giúp bóng rổ nữ TP.HCM áp đảo đối thủ"),
            _slot("sentence", 1, [_url(TT_BASKET_2)], "TUỔI TRẺ / ĐỨC LONG", "Đội nữ TP.HCM thể hiện sức mạnh vượt trội trước Công an Nhân dân"),
            _slot("sentence", 2, [_url(TT_BASKET_1)], "TUỔI TRẺ / ĐỨC LONG", "Cặp song sinh Việt kiều khẳng định đẳng cấp ngay cả ở mặt trận phòng ngự"),
            _slot("sentence", 3, [_url(TT_BASKET_3)], "TUỔI TRẺ / ĐỨC LONG", "TP.HCM sẽ đối đầu với Hà Nội trong trận tranh huy chương vàng"),
            _slot("sentence", 4, [_url(TT_BASKET_2)], "TUỔI TRẺ / ĐỨC LONG", "Cả hai đội tuyển bóng rổ nam và nữ TP.HCM đều góp mặt ở chung kết"),
        ],
    },

    # 08 (Nữ — BÓNG ĐÁ NAM ĐẠI HỘI: U21 CAND & U21 QUÂN ĐỘI VÀO BÁN KẾT)
    {
        "id": 8,
        "art_id": "art_08",
        "group": "ĐẠI HỘI TDTT TOÀN QUỐC 2026",
        "title": "Xác định hai đội đầu tiên vào bán kết bóng đá nam Đại hội Thể thao toàn quốc 2026",
        "summary": (
            "Lượt trận tối 29 tháng 11 ở môn bóng đá nam Đại hội Thể thao toàn quốc 2026 đã chính thức xác định hai cái tên đầu tiên góp mặt tại vòng bán kết. "
            "Ở bảng B, U21 Công an Nhân dân thị uy sức mạnh với chiến thắng đậm 5-1 trước U21 Huế để độc chiếm ngôi đầu với bảy điểm sau ba trận, dù lực lượng đăng ký chỉ có 15 cầu thủ. "
            "Trong khi đó tại bảng A, U21 Quân đội thắng thuyết phục U21 Đắk Lắk 3-1 trên sân Đông Hòa để giữ thành tích toàn thắng và sớm giành vé đi tiếp. "
            "Ở hai cặp đấu còn lại, đương kim vô địch U21 Nghệ An vượt qua U21 Đồng Tháp 2-1, còn chủ nhà U21 TP.HCM đánh rơi chiến thắng ở phút 87 khi để U21 Hà Nội gỡ hòa 1-1."
        ),
        "source": "Tuổi Trẻ",
        "news_source": "TUỔI TRẺ",
        "credit": "TUỔI TRẺ / VFF",
        "stat_badges": {
            "2": {"label": "NHẤT BẢNG B", "value": "U21 CAND 5-1 U21 HUẾ", "sub": "Sớm vào bán kết với 7 điểm sau 3 trận"},
            "3": {"label": "NHẤT BẢNG A", "value": "U21 QUÂN ĐỘI 3-1 ĐẮK LẮK", "sub": "Toàn thắng 2 lượt trận đầu tiên"},
        },
        "slots": [
            _slot("title", 0, [_url(TT_U21_1)], "TUỔI TRẺ / VFF", "Các trận đấu môn bóng đá nam Đại hội Thể thao toàn quốc diễn ra sôi nổi"),
            _slot("title", 0, [_url(TT_U21_2)], "TUỔI TRẺ / VFF", "U21 Công an Nhân dân và U21 Quân đội sớm giành vé vào bán kết"),
            _slot("sentence", 1, [_url("https://static.bongda24h.vn/medias/original/2024/08/12/clb_hagl_co_quyet_dinh_mang_tinh_lich_su_trong_dao_tao_tre.jpg")], "BÓNG ĐÁ 24H", "Hai đội bóng ngành công an và quân đội thể hiện sự vượt trội ở vòng bảng"),
            _slot("sentence", 2, [_ddgs("U21 Cong An Nhan Dan bong da Viet Nam")], "BING SEARCH", "Thầy trò HLV Phùng Thanh Phương thắng đậm U21 Huế 5-1 dù thiếu nhân sự"),
            _slot("sentence", 3, [_url(TT_U21_2)], "TUỔI TRẺ / VFF", "U21 Quân đội toàn thắng sau hai lượt trận tại bảng A"),
            _slot("sentence", 4, [_ddgs("U21 TP HCM U21 Ha Noi bong da Viet Nam")], "BING SEARCH", "U21 TP.HCM bị U21 Hà Nội gỡ hòa 1-1 đầy đáng tiếc ở phút 87"),
        ],
    },

    # 09 (Nam — NGUYỄN THÀNH BẢO THẮNG LẠI LÝ HUYNH & ELO CỜ TƯỚNG)
    {
        "id": 9,
        "art_id": "art_09",
        "group": "CỜ TƯỚNG ĐỈNH CAO",
        "title": "Lão tướng 48 tuổi Nguyễn Thành Bảo đánh bại nhà vô địch thế giới Lại Lý Huynh tại Đại hội",
        "summary": (
            "Cuối tuần qua tại Đại hội Thể thao toàn quốc 2026, kỳ thủ 48 tuổi Nguyễn Thành Bảo tạo nên chiến thắng vang dội khi trực tiếp đánh bại đương kim vô địch thế giới Lại Lý Huynh ở chung kết cờ nhanh đôi nam. "
            "Thắng lợi quyết định này giúp đội tuyển cờ tướng Đồng Nai vượt qua TP.HCM với tỷ số 1,5-0,5, giành tấm huy chương vàng duy nhất tại đại hội năm nay và tròn 20 năm sau ngôi vô địch cá nhân của Thành Bảo năm 2006. "
            "Dù vừa thất bại ở nội dung cờ nhanh trong nước, Lại Lý Huynh vẫn đón tin vui trên bảng xếp hạng Elo quốc tế của Quảng Tượng Võng công bố tối 29 tháng 11. "
            "Nhờ biến động điểm số từ giải vô địch cá nhân Trung Quốc, kỳ thủ số một Việt Nam tăng bảy bậc lên hạng 35 thế giới với hệ số Elo 2572 và chỉ còn kém nhóm top 30 đúng sáu điểm."
        ),
        "source": "Tuổi Trẻ",
        "news_source": "TUỔI TRẺ",
        "credit": "TUỔI TRẺ / LĐCTVN",
        "stat_badges": {
            "1": {"label": "CHUNG KẾT CỜ NHANH ĐÔI NAM", "value": "ĐỒNG NAI 1,5-0,5 TP.HCM", "sub": "Nguyễn Thành Bảo (48 tuổi) hạ Lại Lý Huynh"},
            "4": {"label": "BXH ELO QUẢNG TƯỢNG VÕNG", "value": "LẠI LÝ HUYNH HẠNG 35", "sub": "Tăng 7 bậc lên hệ số Elo 2572 điểm"},
        },
        "slots": [
            _slot("title", 0, [_url(TT_THANHBAO_1)], "TUỔI TRẺ / LĐCTVN", "Màn đấu trí đỉnh cao giữa Nguyễn Thành Bảo và Lại Lý Huynh"),
            _slot("title", 0, [_url(TT_LAILYHUYNH)], "TUỔI TRẺ / LĐCTVN", "Nhà vô địch thế giới Lại Lý Huynh tăng bảy bậc trên bảng xếp hạng Elo"),
            _slot("sentence", 1, [_url(TT_THANHBAO_2)], "TUỔI TRẺ / LĐCTVN", "Kỳ thủ 48 tuổi Nguyễn Thành Bảo giữ phong độ bền bỉ sau hai thập kỷ"),
            _slot("sentence", 2, [_url(TT_THANHBAO_1)], "TUỔI TRẺ / LĐCTVN", "Chiến thắng của Thành Bảo giúp Đồng Nai đoạt huy chương vàng trước TP.HCM"),
            _slot("sentence", 3, [_url(TT_LAILYHUYNH)], "TUỔI TRẺ / LĐCTVN", "Lại Lý Huynh thăng tiến mạnh mẽ nhờ các đối thủ Trung Quốc mất điểm Elo"),
            _slot("sentence", 4, [_ddgs("co tuong Viet Nam Lai Ly Huynh thi dau")], "BING SEARCH", "Khoảng cách giữa Lại Lý Huynh và hạng 30 thế giới hiện chỉ là sáu điểm Elo"),
        ],
    },

    # 10 (Nữ — ARSENAL 2-2 MAN CITY & BXH NGOẠI HẠNG ANH)
    {
        "id": 10,
        "art_id": "art_10",
        "group": "NGOẠI HẠNG ANH • VÒNG 12",
        "title": "Arsenal hai lần gỡ hòa trước Manchester City trong đại chiến rực lửa tại Emirates",
        "summary": (
            "Trận cầu tâm điểm vòng 12 Ngoại hạng Anh rạng sáng 30 tháng 11 giữa Arsenal và Manchester City tại sân Emirates khép lại với tỷ số hòa 2-2 đầy kịch tính. "
            "Thiếu vắng tiền vệ Declan Rice vì chấn thương, đội chủ nhà hai lần rơi vào thế rượt đuổi khi Erling Haaland mở tỷ số ở phút 34 rồi Enzo Fernández tái lập thế dẫn bàn đầu hiệp hai. "
            "Tuy nhiên, bản lĩnh của Pháo thủ lên tiếng đúng lúc với pha đánh đầu gỡ hòa của Kai Havertz ở phút 40 và tình huống tận dụng sai lầm thủ môn Gianluigi Donnarumma của Jurriën Timber ở phút 83. "
            "Chỉ giành được một điểm nhưng Arsenal vẫn vững vàng trên ngôi đầu bảng với 29 điểm, duy trì khoảng cách sáu điểm nhiều hơn chính Manchester City vừa vươn lên vị trí thứ hai."
        ),
        "source": "BBC Sport / Sky Sports / VnExpress / Thanh Niên",
        "news_source": "BBC SPORT / VNEXPRESS",
        "credit": "THANH NIÊN / DÂN TRÍ",
        "stat_badges": {
            "1": {"label": "TÂM ĐIỂM EMIRATES", "value": "ARSENAL 2-2 MAN CITY", "sub": "Chủ nhà 2 lần bị dẫn trước vẫn giữ 1 điểm"},
            "2": {"label": "CÁC CẦU THỦ GHI BÀN", "value": "HAALAND • ENZO • HAVERTZ • TIMBER", "sub": "Jurriën Timber ấn định tỷ số ở phút 83"},
            "4": {"label": "BẢNG XẾP HẠNG VÒNG 12", "value": "ARSENAL 29 • MAN CITY 23", "sub": "Pháo thủ giữ vững cách biệt 6 điểm trên đỉnh"},
        },
        "slots": [
            _slot("title", 0, [_url(TN_ARS_MC)], "THANH NIÊN / REUTERS", "Trận đại chiến giữa Arsenal và Manchester City diễn ra căng thẳng đến phút cuối"),
            _slot("title", 0, [_url(DT_ARS_MC)], "DÂN TRÍ / GETTY", "Hai ứng viên vô địch Ngoại hạng Anh chia điểm trong kịch bản rượt đuổi"),
            _slot("sentence", 1, [_url(VNE_MC_ARS)], "VNEXPRESS / AP", "Sân Emirates chứng kiến màn so tài đỉnh cao giữa thầy trò Arteta và Maresca"),
            _slot("sentence", 2, [_url(DT_HAALAND)], "DÂN TRÍ / GETTY", "Erling Haaland dứt điểm tinh tế mở tỷ số cho Manchester City ở phút 34"),
            _slot("sentence", 3, [_url(DT_TIMBER), _url(SKY_TIMBER)], "DÂN TRÍ / SKY SPORTS", "Jurriën Timber ghi bàn quyết định ở phút 83 sau sai sót của Donnarumma"),
            _slot("sentence", 4, [_url(DT_ARS_MC)], "DÂN TRÍ / GETTY", "Arsenal tiếp tục dẫn đầu Ngoại hạng Anh với 29 điểm sau vòng 12"),
        ],
    },

    # 11 (Nam — BÃO VAR ARSENAL - MAN CITY, KHIẾU NẠI PRO REF & ÁN CẤM ARTETA)
    {
        "id": 11,
        "art_id": "art_11",
        "group": "NGOẠI HẠNG ANH • TRANH CÃI VAR",
        "title": "Manchester City gửi công văn khiếu nại trọng tài, huấn luyện viên Mikel Arteta bị cấm chỉ đạo",
        "summary": (
            "Ngay sau trận hòa 2-2 tại Emirates, Manchester City tuyên bố sẽ gửi công văn chính thức tới cơ quan quản lý trọng tài Pro Ref trong ngày 30 tháng 11 để yêu cầu giải thích ba quyết định gây tranh cãi. "
            "Tình huống khiến đội khách bức xúc nhất diễn ra ở phút bù giờ thứ bảy, khi cú đánh đầu cận thành của Josko Gvardiol đưa bóng trúng tay tiền đạo Viktor Gyökeres nhưng trọng tài John Brooks và VAR Darren England từ chối thổi phạt đền. "
            "Huấn luyện viên Enzo Maresca mỉa mai giải thích tay ở tư thế tự nhiên chẳng khác nào tư thế của một thủ môn, đồng thời cho rằng bàn gỡ 2-2 của Arsenal có pha phạm lỗi với Donnarumma và Jurriën Timber xứng đáng nhận thẻ đỏ. "
            "Ở phía bên kia, huấn luyện viên Mikel Arteta cũng nhận tin không vui khi tấm thẻ vàng vì vẫy tay đòi phạt ở phút 14 đã đủ mốc ba thẻ từ đầu mùa, khiến ông bị cấm chỉ đạo ở trận gặp Brentford ngày 2 tháng 12."
        ),
        "source": "BBC Sport / The Guardian / Sky Sports / VnExpress",
        "news_source": "THE GUARDIAN / VNEXPRESS",
        "credit": "VNEXPRESS / SKY SPORTS",
        "stat_badges": {
            "2": {"label": "PHÚT 90+7 GÂY BÃO", "value": "VAR TỪ CHỐI PHẠT ĐỀN", "sub": "Bóng từ đầu Gvardiol trúng tay Viktor Gyökeres"},
            "3": {"label": "MAN CITY KHIẾU NẠI", "value": "YÊU CẦU GIẢI TRÌNH 3 TÌNH HUỐNG", "sub": "HLV Enzo Maresca công khai chỉ trích công tác VAR"},
            "4": {"label": "ÁN PHẠT ARSENAL", "value": "CẤM CHỈ ĐẠO MIKEL ARTETA", "sub": "Đủ 3 thẻ vàng; vắng mặt trận gặp Brentford 2/12"},
        },
        "slots": [
            _slot("title", 0, [_url(VNE_GYO_1)], "VNEXPRESS / AP", "Pha chạm tay của Viktor Gyökeres ở phút 90+7 khiến Manchester City phẫn nộ"),
            _slot("title", 0, [_url(VNE_ARTETA)], "VNEXPRESS / AP", "Huấn luyện viên Mikel Arteta bị treo quyền chỉ đạo ở vòng đấu tiếp theo"),
            _slot("sentence", 1, [_url("https://e0.365dm.com/26/11/1600x900/skysports-premier-league-arsenal_7419957.jpg?20261129182517")], "SKY SPORTS", "Manchester City đòi Pro Ref giải thích ba quyết định trọng tài trong ngày 30 tháng 11"),
            _slot("sentence", 2, [_url(VNE_GYO_2), _url(SKY_GYO)], "VNEXPRESS / SKY SPORTS", "Tổ VAR xác định tay tiền đạo Arsenal khép sát người và không thổi phạt đền"),
            _slot("sentence", 3, [_url(VNE_MC_ARS)], "VNEXPRESS / AP", "Phía đội khách cho rằng các quyết định bất lợi đang lặp lại nhiều vòng liên tiếp"),
            _slot("sentence", 4, [_url(VNE_ARTETA)], "VNEXPRESS / AP", "Mikel Arteta nhận thẻ vàng thứ ba mùa này ngay ở phút 14 vì phản ứng"),
        ],
    },

    # 12 (Nữ — LIVERPOOL 1-1 EVERTON & BARCOLA)
    {
        "id": 12,
        "art_id": "art_12",
        "group": "NGOẠI HẠNG ANH • VÒNG 12",
        "title": "Liverpool hòa Everton 1-1 ở derby Merseyside, tân binh Bradley Barcola gây bão vì cú sút ra biên",
        "summary": (
            "Tại trận derby Merseyside lần thứ 249 diễn ra trên sân Hill Dickinson tối 29 tháng 11, Liverpool dù mở tỷ số sớm vẫn bị Everton cầm chân với tỷ số hòa 1-1. "
            "Tiền vệ Dominik Szoboszlai đưa đội khách vươn lên ngay phút thứ năm bằng cú sút chìm hiểm hóc, nhưng đến phút 25 hậu vệ Jeremie Frimpong lại vô tình đánh đầu phản lưới nhà sau quả tạt của Kiernan Dewsbury-Hall. "
            "Kết quả này cắt đứt chuỗi bốn trận thắng liên tiếp của thầy trò huấn luyện viên Andoni Iraola, khiến Liverpool đứng thứ tư với 22 điểm và bị người hâm mộ chế giễu khi tiền đạo trị giá 123 triệu bảng Bradley Barcola sút bóng bay thẳng ra đường biên dọc ở phút 55. "
            "Sau trận, huấn luyện viên Andoni Iraola thừa nhận đây là kết quả không đạt yêu cầu khi Liverpool đánh mất sự sắc nét thường thấy."
        ),
        "source": "BBC Sport / The Guardian / Dân Trí / VnExpress",
        "news_source": "THE GUARDIAN / DÂN TRÍ",
        "credit": "DÂN TRÍ / VNEXPRESS",
        "stat_badges": {
            "1": {"label": "DERBY MERSEYSIDE 249", "value": "EVERTON 1-1 LIVERPOOL", "sub": "Szoboszlai mở tỷ số (5'); Frimpong phản lưới (25')"},
            "3": {"label": "ĐỨT MẠCH THẮNG", "value": "LIVERPOOL HẠNG 4 (22 ĐIỂM)", "sub": "Bradley Barcola sút thẳng ra biên gây xôn xao"},
        },
        "slots": [
            _slot("title", 0, [_url(DT_LIV_1)], "DÂN TRÍ / GETTY", "Trận derby Merseyside giữa Everton và Liverpool diễn ra quyết liệt"),
            _slot("title", 0, [_url(VNE_BARCOLA)], "VNEXPRESS / REUTERS", "Tân binh 123 triệu bảng Bradley Barcola gây thất vọng với cú sút hỏng ăn"),
            _slot("sentence", 1, [_url(DT_LIV_2)], "DÂN TRÍ / GETTY", "Liverpool không thể giữ trọn ba điểm trên sân Hill Dickinson"),
            _slot("sentence", 2, [_url(VNE_LIV)], "VNEXPRESS / AP", "Dominik Szoboszlai lập công sớm nhưng Frimpong vô tình phản lưới ở phút 25"),
            _slot("sentence", 3, [_url(VNE_BARCOLA)], "VNEXPRESS / REUTERS", "Pha dứt điểm ở phút 55 của Barcola bay thẳng ra biên dọc"),
            _slot("sentence", 4, [_url("https://contentfulproxy.stadion.io/rm6ms1yxue4m/5yz7t2TJm2AUiebHap0Zju/26ec66283180cc511f4d263381c0ad9c/Liverpool_team_huddle_Anfield_-_18.11.2026.jpg?fm=webp&fit=fill&f=bottom_left&w=1920&h=1080&q=75")], "LIVERPOOL FC", "HLV Andoni Iraola không hài lòng với sự thiếu sắc bén của các học trò"),
        ],
    },

    # 13 (Nam — MAN UTD THOÁT ĐÁY BẢNG NHỜ CRYSTAL PALACE THUA HULL 2-3 & THƯỢNG TẦNG MU)
    {
        "id": 13,
        "art_id": "art_13",
        "group": "NGOẠI HẠNG ANH • KHỦNG HOẢNG",
        "title": "Manchester United thoát cảnh chót bảng nhờ Crystal Palace thua Hull City, thượng tầng Old Trafford lung lay",
        "summary": (
            "Sau thất bại nặng nề 0-4 ngay trên sân nhà trước Brentford, Manchester United dưới thời huấn luyện viên Mauricio Pochettino đứng trước nguy cơ rơi xuống đáy bảng xếp hạng Ngoại hạng Anh với vỏn vẹn tám điểm sau 12 vòng. "
            "Tuy nhiên, Quỷ đỏ tạm giữ được vị trí thứ 19 nhờ đội chót bảng Crystal Palace của huấn luyện viên Thomas Frank tiếp tục thua Hull City 2-3 ngay tại Selhurst Park tối 29 tháng 11. "
            "Oli McBurnie, Sorba Thomas và Regan Slater giúp Hull City dẫn trước tới 3-0 khiến hai bàn muộn ở phút bù giờ của Crystal Palace trở nên vô nghĩa, kéo dài chuỗi sáu trận thua liên tiếp và giữ Palace ở đáy bảng với bảy điểm. "
            "Trước tình cảnh bết bát của Manchester United, chuyên gia Fabrizio Romano tiết lộ giới chủ câu lạc bộ đang cân nhắc sa thải Giám đốc điều hành Omar Berrada cùng Giám đốc bóng đá Jason Wilcox."
        ),
        "source": "Sky Sports / The Guardian / VnExpress / Dân Trí",
        "news_source": "SKY SPORTS / DÂN TRÍ",
        "credit": "SKY SPORTS / VNEXPRESS",
        "stat_badges": {
            "1": {"label": "ÁP CHÓT NGOẠI HẠNG ANH", "value": "MAN UTD HẠNG 19 (8 ĐIỂM)", "sub": "Thầy trò HLV Pochettino vừa thua Brentford 0-4"},
            "3": {"label": "ĐÁY BẢNG VÒNG 12", "value": "PALACE 2-3 HULL CITY", "sub": "Crystal Palace thua trận thứ 6 liên tiếp (7 điểm)"},
            "4": {"label": "BIẾN ĐỘNG OLD TRAFFORD", "value": "BERRADA & WILCOX NGUY CƠ BAY GHẾ", "sub": "Theo nguồn tin từ nhà báo Fabrizio Romano"},
        },
        "slots": [
            _slot("title", 0, [_url(VNE_POCH)], "VNEXPRESS / AP", "HLV Mauricio Pochettino đối mặt áp lực cực lớn khi Man Utd đứng áp chót"),
            _slot("title", 0, [_url(SKY_PALACE_HULL)], "SKY SPORTS", "Oli McBurnie tỏa sáng giúp Hull City đánh bại Crystal Palace 3-2"),
            _slot("sentence", 1, [_url(VNE_POCH)], "VNEXPRESS / AP", "Manchester United mới thắng một trận sau 12 vòng và chỉ có tám điểm"),
            _slot("sentence", 2, [_url(SKY_FRANK)], "SKY SPORTS", "HLV Thomas Frank chưa thể giúp Crystal Palace thoát khỏi chuỗi sáu trận thua"),
            _slot("sentence", 3, [_url(VNE_PALACE), _url(SKY_PALACE_HULL)], "VNEXPRESS / SKY SPORTS", "Hull City dẫn 3-0 đến phút 80 và vươn lên vị trí thứ chín"),
            _slot("sentence", 4, [_url(DT_MU_EXEC_1), _url(DT_MU_EXEC_2)], "DÂN TRÍ / GETTY", "Giám đốc Omar Berrada và Jason Wilcox có thể bị sa thải vì chuyển nhượng kém hiệu quả"),
        ],
    },

    # 14 (Nữ — BOURNEMOUTH 11 TRẬN THẮNG, TOTTENHAM 2-0 SUNDERLAND, NEWCASTLE 1-0 BRIGHTON)
    {
        "id": 14,
        "art_id": "art_14",
        "group": "NGOẠI HẠNG ANH • VÒNG 12",
        "title": "Bournemouth lập chuỗi 11 chiến thắng liên tiếp, Tottenham và Newcastle cùng ca khúc khải hoàn",
        "summary": (
            "Bournemouth của huấn luyện viên Marco Rose tiếp tục trở thành hiện tượng lớn nhất năm giải vô địch hàng đầu châu Âu khi đánh bại Fulham 2-1 ngay trên sân khách tối 29 tháng 11. "
            "Marcus Tavernier mở tỷ số và Justin Kluivert ấn định thắng lợi trước khi nhận thẻ đỏ cuối trận, giúp Bournemouth nối dài chuỗi thắng lên 11 trận trên mọi đấu trường, trong đó có sáu trận liên tiếp ở Ngoại hạng Anh để đạt 21 điểm. "
            "Ở trận đấu khác, Tottenham của huấn luyện viên Roberto De Zerbi đánh bại Sunderland 2-0 trong thế chơi hơn người từ phút 12 sau thẻ đỏ của Thomas Meunier, nổi bật với cú đúp của James Maddison gồm một bàn đá phạt góc trực tiếp. "
            "Trong khi đó, Newcastle chấm dứt chuỗi trận trồi sụt bằng chiến thắng 1-0 trước Brighton nhờ quả phạt đền sớm của Harvey Barnes, qua đó khiến Brighton nhận thất bại đầu tiên trên sân nhà mùa này."
        ),
        "source": "BBC Sport / The Guardian",
        "news_source": "BBC SPORT / THE GUARDIAN",
        "credit": "BING SEARCH",
        "stat_badges": {
            "2": {"label": "KỶ LỤC CHÂU ÂU", "value": "BOURNEMOUTH 11 TRẬN THẮNG", "sub": "Hạ Fulham 2-1, đạt 21 điểm ở Ngoại hạng Anh"},
            "3": {"label": "SIÊU PHẨM PHẠT GÓC", "value": "TOTTENHAM 2-0 SUNDERLAND", "sub": "James Maddison lập cú đúp; Spurs vươn lên hạng 8"},
            "4": {"label": "GIẢI CƠN KHÁT THẮNG", "value": "NEWCASTLE 1-0 BRIGHTON", "sub": "Harvey Barnes ghi bàn duy nhất trên chấm 11m"},
        },
        "slots": [
            _slot("title", 0, [_ddgs("Justin Kluivert Bournemouth Fulham football")], "BING SEARCH", "Justin Kluivert ghi bàn ấn định chiến thắng 2-1 cho Bournemouth trước Fulham"),
            _slot("title", 0, [_ddgs("James Maddison Tottenham Hotspur Premier League")], "BING SEARCH", "James Maddison tỏa sáng với cú đúp vào lưới Sunderland"),
            _slot("sentence", 1, [_ddgs("Marco Rose Bournemouth manager")], "BING SEARCH", "HLV Marco Rose giúp Bournemouth trở thành đội có phong độ cao nhất châu Âu"),
            _slot("sentence", 2, [_ddgs("Bournemouth players celebrate win")], "BING SEARCH", "Chiến thắng thứ 11 liên tiếp giúp Bournemouth chỉ còn kém top 4 đúng một điểm"),
            _slot("sentence", 3, [_ddgs("James Maddison Tottenham celebration")], "BING SEARCH", "Maddison ghi bàn thẳng từ chấm phạt góc giúp Tottenham vươn lên hạng tám"),
            _slot("sentence", 4, [_ddgs("Harvey Barnes Newcastle United")], "BING SEARCH", "Harvey Barnes thực hiện thành công quả phạt đền giúp Newcastle hạ Brighton"),
        ],
    },

    # 15 (Nam — BARCELONA 5-1 DEPORTIVO, RAPHINHA HAT-TRICK, BỎ XA REAL MADRID 6 ĐIỂM)
    {
        "id": 15,
        "art_id": "art_15",
        "group": "LA LIGA • VÒNG 14",
        "title": "Raphinha lập hat-trick giúp Barcelona thắng Deportivo 5-1, bỏ xa Real Madrid sáu điểm",
        "summary": (
            "Rạng sáng 30 tháng 11 ở vòng 14 La Liga trên sân Riazor, Barcelona trút cơn mưa bàn thắng vào lưới chủ nhà Deportivo với tỷ số đậm 5-1. "
            "Lamine Yamal mở tỷ số ngay phút thứ hai rồi góp thêm hai đường kiến tạo, Dani Olmo đánh đầu nâng tỷ số ở phút 20, còn đội trưởng Raphinha bùng nổ với cú hat-trick trong hiệp hai để dẫn đầu danh sách Vua phá lưới với 18 bàn. "
            "Thắng lợi tưng bừng giúp thầy trò huấn luyện viên Hansi Flick vững vàng trên đỉnh bảng với 39 điểm, tạo khoảng cách năm điểm với đội nhì bảng Atlético Madrid trước cuộc đối đầu trực tiếp giữa tuần. "
            "Đáng chú ý, đại kình địch Real Madrid đã tụt xuống vị trí thứ ba với 33 điểm sau cú sốc thua Alavés 1-2 trên sân nhà một ngày trước đó, trong trận cầu Jude Bellingham bị truất quyền thi đấu."
        ),
        "source": "BBC Sport / The Guardian / Dân Trí / VnExpress",
        "news_source": "VNEXPRESS / THE GUARDIAN",
        "credit": "DÂN TRÍ / VNEXPRESS",
        "stat_badges": {
            "1": {"label": "SÂN RIAZOR RẠNG SÁNG 30/11", "value": "DEPORTIVO 1-5 BARCELONA", "sub": "Yamal 1 bàn 2 kiến tạo; Dani Olmo góp 1 bàn"},
            "2": {"label": "VUA PHÁ LƯỚI LA LIGA", "value": "RAPHINHA LẬP HAT-TRICK", "sub": "Đạt 18 bàn thắng sau 14 vòng đấu"},
            "3": {"label": "ĐỈNH BẢNG LA LIGA", "value": "BARCA 39 • ATLETI 34 • REAL 33", "sub": "Bỏ xa kình địch Real Madrid tới 6 điểm"},
        },
        "slots": [
            _slot("title", 0, [_url(VNE_BARCA_1)], "VNEXPRESS / EFE", "Barcelona đè bẹp Deportivo 5-1 để củng cố vững chắc ngôi đầu La Liga"),
            _slot("title", 0, [_url(VNE_RAPHINHA)], "VNEXPRESS / EFE", "Đội trưởng Raphinha ăn mừng cú hat-trick trong hiệp hai trên sân Riazor"),
            _slot("sentence", 1, [_url(DT_BARCA_1)], "DÂN TRÍ / GETTY", "Song tấu Lamine Yamal và Raphinha khiến hàng thủ Deportivo sụp đổ"),
            _slot("sentence", 2, [_url(VNE_RAPHINHA)], "VNEXPRESS / EFE", "Raphinha nâng thành tích lên 18 bàn thắng ở La Liga mùa này"),
            _slot("sentence", 3, [_url(DT_BARCA_2)], "DÂN TRÍ / GETTY", "Đoàn quân HLV Hansi Flick dẫn đầu với 39 điểm trước đại chiến Atlético Madrid"),
            _slot("sentence", 4, [_url("https://media.citizen.co.za/wp-content/uploads/2023/08/Jude-Bellingham-Real-Madrid-Athletic-Bilbao-La-Liga-1200x800.jpg")], "CITIZEN / AFP", "Real Madrid nhận thất bại sốc 1-2 trước Alavés khiến Jude Bellingham bị thẻ đỏ"),
        ],
    },

    # 16 (Nữ — BÓNG ĐÁ CHÂU ÂU: DORTMUND THUA LEVERKUSEN, NEUER GIẢI NGHỆ, COMO 3-0 JUVENTUS)
    {
        "id": 16,
        "art_id": "art_16",
        "group": "BÓNG ĐÁ CHÂU ÂU",
        "title": "Dortmund lỡ cơ hội bứt phá ở Bundesliga, Manuel Neuer dự kiến giải nghệ và Juventus thua thảm Como",
        "summary": (
            "Tại vòng đấu cuối tuần của Bundesliga, Borussia Dortmund bỏ lỡ cơ hội nới rộng cách biệt lên bốn điểm so với Bayern Munich khi để thua ngược Bayer Leverkusen 1-2 ngay trên sân nhà. "
            "Trước đó, Bayern Munich bất ngờ bị Hamburg cầm hòa, đồng thời thủ thành kỳ cựu Manuel Neuer xác nhận anh dự kiến sẽ chính thức giải nghệ vào cuối mùa giải năm nay. "
            "Chuyển sang Serie A, Juventus trải qua buổi tối thảm họa khi tiền đạo Randal Kolo Muani bị truất quyền thi đấu ngay phút thứ năm vì đánh nguội, dẫn tới trận thua đậm 0-3 trên sân của Como với các bàn thắng của Nico Paz và cú đúp từ Anastasios Douvikas. "
            "Tại các giải đấu khác, Marseille thắng Auxerre 2-0 để lên hạng ba Ligue 1, còn Porto hạ Sporting 2-0 nhằm duy trì mạch toàn thắng cả 12 trận đầu mùa tại Bồ Đào Nha."
        ),
        "source": "The Guardian Sport / BBC Sport",
        "news_source": "THE GUARDIAN / BBC SPORT",
        "credit": "BING SEARCH",
        "stat_badges": {
            "1": {"label": "BUNDESLIGA", "value": "DORTMUND 1-2 LEVERKUSEN", "sub": "Patrik Schick và Equi Fernández giúp khách lội ngược dòng"},
            "2": {"label": "THÔNG BÁO GIẢI NGHỆ", "value": "MANUEL NEUER", "sub": "Thủ thành Bayern dự kiến treo găng cuối mùa"},
            "3": {"label": "SERIE A", "value": "COMO 3-0 JUVENTUS", "sub": "Kolo Muani thẻ đỏ phút 5; Douvikas lập cú đúp"},
        },
        "slots": [
            _slot("title", 0, [_ddgs("Borussia Dortmund Bayer Leverkusen Bundesliga")], "BING SEARCH", "Bayer Leverkusen ngược dòng thắng 2-1 ngay tại sân của Dortmund"),
            _slot("title", 0, [_ddgs("Manuel Neuer Bayern Munich goalkeeper")], "BING SEARCH", "Thủ môn kỳ cựu Manuel Neuer xác nhận dự kiến giải nghệ cuối mùa"),
            _slot("sentence", 1, [_ddgs("Patrik Schick Bayer Leverkusen celebration")], "BING SEARCH", "Dortmund không tận dụng được cú sẩy chân của Bayern Munich"),
            _slot("sentence", 2, [_ddgs("Manuel Neuer Bayern Munich")], "BING SEARCH", "Huyền thoại khung gỗ nước Đức chuẩn bị khép lại sự nghiệp lẫy lừng"),
            _slot("sentence", 3, [_ddgs("Nico Paz Como Serie A football")], "BING SEARCH", "Nico Paz và đồng đội giúp Como đè bẹp Juventus chơi thiếu người 3-0"),
            _slot("sentence", 4, [_ddgs("FC Porto Primeira Liga football")], "BING SEARCH", "Porto thắng Sporting 2-0 để giữ mạch toàn thắng 12 vòng ở Bồ Đào Nha"),
        ],
    },

    # 17 (Nam — F1 QATAR GP: KIMI ANTONELLI THẮNG CHẶNG THỨ 10)
    {
        "id": 17,
        "art_id": "art_17",
        "group": "FORMULA 1 • QATAR GP",
        "title": "Kimi Antonelli thắng áp đảo tại Formula 1 Qatar GP, George Russell gặp vận rủi mảnh vỡ",
        "summary": (
            "Chặng đua áp chót mùa giải Formula 1 năm 2026 tại đường đua Lusail tối 29 tháng 11 chứng kiến màn thống trị tuyệt đối của đội đua Mercedes với chiến thắng 1-2. "
            "Nhà đương kim vô địch thế giới Kimi Antonelli cán đích đầu tiên với cách biệt hơn 31 giây, đánh dấu thắng lợi thứ 10 trong mùa giải trước sự bám đuổi bất thành của phần còn lại. "
            "Người giành pole George Russell khởi đầu đầy ấn tượng nhưng sớm gặp vận rủi từ vòng hai khi mảnh vỡ từ xe của Arvid Lindblad găm thẳng vào sàn xe, làm hỏng khí động học và khiến anh mất 10 giây ở lần vào pit thứ hai để gỡ bỏ. "
            "Phía sau hai chiếc Mercedes, Oscar Piastri của McLaren về thứ ba, Max Verstappen về tư để chắc suất á quân cá nhân, còn Lewis Hamilton và Charles Leclerc về đích thứ sáu và bảy giúp Ferrari giữ chắc ngôi nhì bảng đội đua."
        ),
        "source": "Sky Sports / BBC Sport / The Guardian",
        "news_source": "SKY SPORTS / BBC SPORT",
        "credit": "SKY SPORTS / BBC SPORT",
        "stat_badges": {
            "2": {"label": "CHIẾN THẮNG ÁP ĐẢO", "value": "KIMI ANTONELLI P1 (+31S)", "sub": "Thắng lợi thứ 10 trong mùa giải 2026"},
            "3": {"label": "VẬN RỦI TỪ VÒNG 2", "value": "GEORGE RUSSELL P2", "sub": "Mảnh vỡ găm dưới sàn xe làm mất tốc độ"},
            "4": {"label": "CỤC DIỆN CHUNG CUỘC", "value": "PIASTRI P3 • FERRARI HẠNG NHÌ", "sub": "Verstappen về 4 và chắc suất á quân tay đua"},
        },
        "slots": [
            _slot("title", 0, [_url(SKY_F1_MERC)], "SKY SPORTS", "Kimi Antonelli và George Russell hoàn tất chiến thắng 1-2 cho Mercedes tại Qatar"),
            _slot("title", 0, [_url(BBC_F1_1)], "BBC SPORT", "Đương kim vô địch Kimi Antonelli giành chiến thắng thứ 10 ở mùa giải 2026"),
            _slot("sentence", 1, [_url(BBC_F1_3)], "BBC SPORT", "Hai chiếc xe mũi tên bạc làm chủ hoàn toàn tốc độ dưới ánh đèn Lusail"),
            _slot("sentence", 2, [_url(BBC_F1_1)], "BBC SPORT", "Tay đua trẻ người Italy về nhất với khoảng cách hơn 31 giây"),
            _slot("sentence", 3, [_url(SKY_F1_RUSSELL)], "SKY SPORTS", "George Russell không giấu nổi tiếc nuối vì mảnh vỡ găm dưới gầm xe"),
            _slot("sentence", 4, [_url(SKY_F1_FERRARI), _url(BBC_F1_2)], "SKY SPORTS / BBC SPORT", "Hamilton và Leclerc cán đích thứ sáu và bảy giúp Ferrari bảo toàn hạng nhì đội đua"),
        ],
    },

    # 18 (Nữ — DAVIS CUP 2026: ITALY VÔ ĐỊCH 4 NĂM LIÊN TIẾP)
    {
        "id": 18,
        "art_id": "art_18",
        "group": "QUẦN VỢT • DAVIS CUP 2026",
        "title": "Đánh bại Tây Ban Nha của Alcaraz, đội tuyển Italy vô địch Davis Cup năm thứ tư liên tiếp",
        "summary": (
            "Tại trận chung kết Davis Cup 2026 diễn ra ở Bologna tối 29 tháng 11, đội chủ nhà Italy xuất sắc đánh bại Tây Ban Nha 2-1 để lần thứ tư liên tiếp nâng cao chiếc cúp bạc danh giá. "
            "Dù thiếu vắng ngôi sao số một Jannik Sinner vì chấn thương đầu gối, Lorenzo Musetti vẫn gồng gánh đội tuyển khi lội ngược dòng hạ Rafael Jodar 6-7, 6-2, 6-1 ở trận đơn mở màn. "
            "Carlos Alcaraz giúp Tây Ban Nha thắp lại hy vọng bằng thắng lợi 6-2, 7-6 trước Flavio Cobolli để san bằng tỷ số 1-1 sau hai lượt đánh đơn. "
            "Bước vào trận đánh đôi quyết định, Musetti cùng Andrea Vavassori chơi thăng hoa đánh bại cặp Alcaraz và Marcel Granollers với tỷ số 6-2, 7-5, giúp Italy nối dài mạch 17 trận bất bại tại Davis Cup từ năm 2023."
        ),
        "source": "BBC Sport / Sky Sports / Dân Trí",
        "news_source": "SKY SPORTS / DÂN TRÍ",
        "credit": "SKY SPORTS / DÂN TRÍ",
        "stat_badges": {
            "1": {"label": "CHUNG KẾT BOLOGNA", "value": "ITALY 2-1 TÂY BAN NHA", "sub": "Italy vô địch Davis Cup lần thứ 4 liên tiếp"},
            "3": {"label": "NỖ LỰC CỦA ALCARAZ", "value": "THẮNG ĐƠN 6-2, 7-6", "sub": "Không đủ giúp Tây Ban Nha lật ngược thế cờ"},
            "4": {"label": "TRẬN ĐÔI QUYẾT ĐỊNH", "value": "MUSETTI - VAVASSORI 6-2, 7-5", "sub": "Nối dài mạch 17 trận thắng liên tiếp từ 2023"},
        },
        "slots": [
            _slot("title", 0, [_url(SKY_DAVIS_ITALY)], "SKY SPORTS", "Các tay vợt Italy ăn mừng chức vô địch Davis Cup thứ tư liên tiếp ngay trên sân nhà"),
            _slot("title", 0, [_url(DT_DAVIS_ALC)], "DÂN TRÍ / GETTY", "Carlos Alcaraz lỗi hẹn với danh hiệu Davis Cup đầu tiên cùng Tây Ban Nha"),
            _slot("sentence", 1, [_url(BBC_DAVIS)], "BBC SPORT", "Italy trở thành đội tuyển đầu tiên vô địch bốn lần liên tiếp theo thể thức hiện đại"),
            _slot("sentence", 2, [_url(SKY_DAVIS_MUSETTI)], "SKY SPORTS", "Lorenzo Musetti toàn thắng cả năm trận anh góp mặt trong tuần lễ tại Bologna"),
            _slot("sentence", 3, [_url(SKY_DAVIS_ALCARAZ)], "SKY SPORTS", "Alcaraz vượt qua Flavio Cobolli trong hai set để đưa trận chung kết về thế cân bằng"),
            _slot("sentence", 4, [_url(DT_DAVIS_ITA)], "DÂN TRÍ / GETTY", "Andrea Vavassori giao bóng ăn điểm trực tiếp ấn định chiến thắng cho Italy"),
        ],
    },

    # 19 (Nam — VUA CỜ 2026: SINDAROV HẠ GUKESH Ở VÁN 5)
    {
        "id": 19,
        "art_id": "art_19",
        "group": "CỜ VUA THẾ GIỚI 2026",
        "title": "Bước ngoặt trận tranh ngôi Vua cờ 2026: Javokhir Sindarov hạ Gukesh Dommaraju ở ván năm",
        "summary": (
            "Sau bốn ván đầu tiên bất phân thắng bại tại Geneva ở Thụy Sĩ, trận tranh ngôi Vua cờ 2026 giữa hai kỳ thủ cùng 20 tuổi đã chứng kiến bước ngoặt đầu tiên ở ván thứ năm kết thúc rạng sáng 30 tháng 11. "
            "Khi thế cờ đang cân bằng nhưng đồng hồ chỉ còn dưới tám phút để đi chín nước trước mốc kiểm soát thời gian, nhà đương kim vô địch Gukesh Dommaraju bất ngờ mắc sai lầm nghiêm trọng ở nước 31 đổi hậu. "
            "Kẻ thách đấu người Uzbekistan Javokhir Sindarov lập tức tận dụng thời cơ, đưa ván đấu vào thế tàn cuộc Xe thắng tuyệt đối và buộc Gukesh phải đầu hàng sau 47 nước đi. "
            "Chiến thắng bản lề giúp Sindarov tạm vươn lên dẫn trước 3-2 trong cuộc đấu 14 ván trị giá 2,5 triệu USD, trước khi hai kỳ thủ bước vào ván sáu tối nay."
        ),
        "source": "The Guardian Sport / Tuổi Trẻ",
        "news_source": "THE GUARDIAN / TUỔI TRẺ",
        "credit": "TUỔI TRẺ / FIDE",
        "stat_badges": {
            "1": {"label": "VÁN 5 TẠI GENEVA", "value": "SINDAROV DẪN TRƯỚC 3-2", "sub": "Phá vỡ thế cân bằng sau 4 ván hòa liên tiếp"},
            "2": {"label": "BƯỚC NGOẶT ÁP LỰC GIỜ", "value": "SAI LẦM NƯỚC 31...Qd2", "sub": "Gukesh cạn giờ và rơi vào tàn cuộc Xe thua"},
        },
        "slots": [
            _slot("title", 0, [_url(TT_CHESS_1)], "TUỔI TRẺ / FIDE", "Javokhir Sindarov giành chiến thắng đầu tiên trước Gukesh Dommaraju tại ván năm"),
            _slot("title", 0, [_ddgs("Gukesh Dommaraju chess FIDE championship")], "BING SEARCH", "Đương kim vô địch Gukesh Dommaraju mắc sai lầm đáng tiếc vì thiếu thời gian"),
            _slot("sentence", 1, [_url(TT_CHESS_1)], "TUỔI TRẺ / FIDE", "Trận chung kết trẻ nhất lịch sử cờ vua thế giới đã có kết quả thắng thua đầu tiên"),
            _slot("sentence", 2, [_ddgs("Gukesh Dommaraju chess thinking")], "BING SEARCH", "Gukesh chỉ còn chưa đầy tám phút suy nghĩ khi đi nước hậu tai hại"),
            _slot("sentence", 3, [_url("https://images.indianexpress.com/2026/04/javokhir-sindarov-candidates-niki-riga.jpg?w=1600")], "FIDE", "Kỳ thủ hạng tư thế giới người Uzbekistan xử lý chuẩn xác để thắng sau 47 nước"),
            _slot("sentence", 4, [_url(TT_CHESS_1)], "TUỔI TRẺ / FIDE", "Cuộc đối đầu 14 ván trị giá 2,5 triệu USD tiếp tục với lợi thế nghiêng về Sindarov"),
        ],
    },

    # 20 (Nữ — RUGBY NATIONS CHAMPIONSHIP: PHÁP THẮNG NAM PHI 40-34)
    {
        "id": 20,
        "art_id": "art_20",
        "group": "RUGBY • NATIONS CHAMPIONSHIP",
        "title": "Pháp ghi điểm ở giây bù giờ cuối cùng, thắng nghẹt thở Nam Phi 40-34 vô địch Nations Championship",
        "summary": (
            "Trận chung kết giải Nations Championship lần đầu tiên diễn ra trên sân Twickenham trở thành một trong những màn so tài kinh điển nhất của làng bóng bầu dục thế giới. "
            "Tuyển Pháp sớm dẫn trước 20-3 trong hiệp một nhưng để nhà đương kim vô địch thế giới Nam Phi vùng lên mạnh mẽ trong hiệp hai, thậm chí dẫn lại 34-33 ở phút 79 nhờ cú đá phạt của Manie Libbok. "
            "Trong thế chỉ còn 13 người trên sân ở pha lên bóng cuối cùng khi đồng hồ đã sang phút bù giờ thứ năm, Antoine Dupont cùng Kalvin Gourgues phối hợp mở đường cho Théo Attissogbe ghi try quyết định ấn định chiến thắng 40-34. "
            "Chiến tích kịch tính ngay tại London không chỉ đưa Pháp lên ngôi vô địch mà còn chính thức đẩy đội tuyển này vươn lên vị trí số một thế giới."
        ),
        "source": "BBC Sport / Sky Sports / The Guardian",
        "news_source": "SKY SPORTS / THE GUARDIAN",
        "credit": "SKY SPORTS",
        "stat_badges": {
            "1": {"label": "CHUNG KẾT TWICKENHAM", "value": "PHÁP 40-34 NAM PHI", "sub": "Màn rượt đuổi nghẹt thở tại London"},
            "3": {"label": "KHOẢNH KHẮC PHÚT 80+5", "value": "TRY QUYẾT ĐỊNH CỦA ATTISSOGBE", "sub": "Pháp ghi điểm khi chỉ còn 13 người trên sân"},
            "4": {"label": "BẢNG XẾP HẠNG THẾ GIỚI", "value": "PHÁP LÊN SỐ 1 THẾ GIỚI", "sub": "Đoạt danh hiệu Nations Championship đầu tiên"},
        },
        "slots": [
            _slot("title", 0, [_url(SKY_RUGBY_1)], "SKY SPORTS", "Tuyển Pháp vỡ òa cảm xúc sau chiến thắng kinh điển trước Nam Phi tại Twickenham"),
            _slot("title", 0, [_url(SKY_RUGBY_2)], "SKY SPORTS", "Théo Attissogbe lập cú đúp try bao gồm pha ấn định tỷ số ở giây cuối cùng"),
            _slot("sentence", 1, [_url(SKY_RUGBY_3)], "SKY SPORTS", "Đội trưởng Antoine Dupont dẫn dắt Les Bleus trong trận chung kết lịch sử"),
            _slot("sentence", 2, [_url(SKY_RUGBY_4)], "SKY SPORTS", "Manie Libbok và Nam Phi vùng lên suýt tạo cuộc ngược dòng ngoạn mục"),
            _slot("sentence", 3, [_url(SKY_RUGBY_2)], "SKY SPORTS", "Pha ghi điểm ở phút 80+5 giúp Pháp thắng 40-34 trong thế thiếu người"),
            _slot("sentence", 4, [_url(SKY_RUGBY_1)], "SKY SPORTS", "Pháp chính thức vươn lên ngôi số một thế giới sau chức vô địch Nations Championship"),
        ],
    },

    # 21 (Nam — QUYỀN ANH HẠNG NẶNG: CHỐT TRẬN TYSON FURY - ANTHONY JOSHUA 200 TRIỆU USD)
    {
        "id": 21,
        "art_id": "art_21",
        "group": "QUYỀN ANH HẠNG NẶNG",
        "title": "Chính thức chốt siêu đại chiến Tyson Fury gặp Anthony Joshua trị giá 200 triệu USD tại Cardiff",
        "summary": (
            "Sau sáu năm chờ đợi với hàng loạt lần lỡ hẹn và tranh cãi gay gắt về địa điểm tổ chức, hai ngôi sao quyền anh hạng nặng hàng đầu nước Anh Tyson Fury và Anthony Joshua đã chính thức chốt lịch thượng đài vào ngày 11 tháng 12. "
            "Ban đầu đơn vị phát sóng Netflix và nhà tài trợ muốn đưa trận đấu tới New York, nhưng sự kiên quyết đòi thi đấu tại Vương quốc Anh của Joshua buộc các bên phải chuyển hướng về sân vận động có mái che Principality ở Cardiff. "
            "Để phục vụ khung giờ vàng truyền hình tại Mỹ, cuộc so găng dự kiến bắt đầu vào khoảng một đến hai giờ sáng theo giờ địa phương ở Xứ Wales. "
            "Theo truyền thông Anh, hai võ sĩ sẽ chia nhau tổng mức thù lao kỷ lục lên tới khoảng 200 triệu USD cho trận đấu không kèm điều khoản tái đấu này."
        ),
        "source": "VnExpress",
        "news_source": "VNEXPRESS / THE ATHLETIC",
        "credit": "VNEXPRESS / PA",
        "stat_badges": {
            "1": {"label": "NGÀY & ĐỊA ĐIỂM", "value": "11/12 TẠI CARDIFF", "sub": "Sân mái che Principality; phát sóng trên Netflix"},
            "4": {"label": "QUỸ THÙ LAO KỶ LỤC", "value": "200 TRIỆU USD", "sub": "Mức thu nhập cao nhất sự nghiệp của cả hai võ sĩ"},
        },
        "slots": [
            _slot("title", 0, [_url(VNE_FURY)], "VNEXPRESS / PA", "Tyson Fury sẵn sàng cho màn thượng đài được chờ đợi suốt sáu năm"),
            _slot("title", 0, [_url(VNE_JOSHUA)], "VNEXPRESS / PA", "Anthony Joshua kiên quyết giữ điều khoản thi đấu tại Vương quốc Anh"),
            _slot("sentence", 1, [_url(VNE_FURY)], "VNEXPRESS / PA", "Hai võ sĩ hạng nặng đình đám của nước Anh sẽ so tài vào ngày 11 tháng 12"),
            _slot("sentence", 2, [_ddgs("Principality Stadium Cardiff Wales")], "BING SEARCH", "Sân Principality tại Cardiff giải quyết trọn vẹn bài toán thời tiết và giờ phát sóng"),
            _slot("sentence", 3, [_url(VNE_JOSHUA)], "VNEXPRESS / PA", "Giờ thượng đài rạng sáng giúp trận đấu khớp khung giờ vàng tại thị trường Mỹ"),
            _slot("sentence", 4, [_ddgs("Tyson Fury Anthony Joshua boxing")], "BING SEARCH", "Fury và Joshua chia nhau tổng khoản tiền thưởng lên tới khoảng 200 triệu USD"),
        ],
    },

    # 22 (100% Giọng Nữ — MỤC TIN VẮN CUỐI VIDEO: CÁC TIN THỂ THAO KHÁC)
    {
        "id": 22,
        "art_id": "art_22",
        "group": "CÁC TIN THỂ THAO KHÁC",
        "title": "Điểm nhanh các tin thể thao đáng chú ý khác",
        "voice_preset": "secondary",
        "summary": (
            "Tại Liên đoàn Bóng đá Việt Nam, VFF vừa gửi văn bản đề nghị câu lạc bộ Ninh Bình tạo điều kiện để Giám đốc điều hành Phạm Quang Việt, người từng có 14 năm làm biên tập viên thể thao tại VTV, sang đảm nhiệm chức Phó tổng thư ký VFF toàn thời gian. "
            "Ở giải vô địch quốc gia Thái Lan ngày 29 tháng 11, thủ môn tuyển Thái Lan Patiwat Khammai khiến người hâm mộ thót tim khi bất ngờ choáng và gục xuống sân cuối hiệp một trận gặp Sukhothai, buộc huấn luyện viên phải rút anh ra nghỉ ngay đầu hiệp hai để đảm bảo an toàn. "
            "Trên sàn đấu billiards, cơ thủ Nguyễn Nhất Hòa của Gia Lai lội ngược dòng thắng Trần Thanh Lực 40-34 để vào chung kết carom ba băng Đại hội gặp Đoàn Minh Kiệt hôm nay 30 tháng 11, trong khi thần đồng Hàn Quốc 19 tuổi Kim Young-won đánh bại Shin Jung-ju 4-0 để giành danh hiệu PBA thứ năm trong sự nghiệp. "
            "Tại môn bóng bàn, đội tuyển Trung Quốc gây chú ý khi loại hàng loạt tên tuổi lớn như Phàn Chấn Đông, Lương Tĩnh Côn và Vương Nghệ Địch khỏi danh sách dự World Cup đồng đội hỗn hợp 2026 tại Thành Đô nhằm trẻ hóa lực lượng hướng tới Olympic 2028. "
            "Ở đấu trường vật tự do RAF 15 tại Chicago, nhà vô địch Olympic Henry Cejudo chỉ mất ba phút 25 giây để đánh bại ngôi sao võ thuật Trung Quốc Tống Á Đông với tỷ số cách biệt 11-0, qua đó đòi lại món nợ từng thua tại UFC đầu năm 2025. "
            "Trong lễ trao giải World Athletics tại Monaco, kỷ lục chạy marathon dưới hai giờ tại London của Sabastian Sawe được vinh danh là Khoảnh khắc của năm, còn ở môn snooker huyền thoại Ronnie O'Sullivan vượt qua Jack Lisowski 6-4 tại vòng một UK Championship. "
            "Trên sân cỏ Thụy Điển, câu lạc bộ Sirius lần đầu tiên vô địch giải quốc gia Allsvenskan trong lịch sử 119 năm tồn tại, cùng lúc cơ thủ Đức Martin Schindler lội ngược dòng từ 0-4 thắng Kevin Doets 11-8 để giành danh hiệu Darts lớn đầu tiên tại Players Championship Finals. "
            "Khép lại bản tin, việc Inter Miami của Lionel Messi sớm bị loại ngay vòng đầu play-off MLS khiến siêu sao người Argentina bước vào kỳ nghỉ gần ba tháng, mở ra cơ hội lớn để Cristiano Ronaldo đang có 987 bàn thắng bứt phá tiến tới cột mốc 1000 bàn trong 14 trận đấu dày đặc sắp tới cùng Al Nassr."
        ),
        "source": "Thanh Niên / Tuổi Trẻ / BBC Sport / The Guardian",
        "news_source": "ĐIỂM ĐỌC TỔNG HỢP",
        "credit": "TUỔI TRẺ / BBC SPORT",
        "stat_badges": {
            "1": {"label": "NHÂN SỰ VFF", "value": "ĐỀ XUẤT PHẠM QUANG VIỆT", "sub": "Dự kiến đảm nhiệm Phó tổng thư ký VFF"},
            "3": {"label": "BILLIARDS ĐỈNH CAO", "value": "NHẤT HÒA 40-34 • KIM YOUNG-WON", "sub": "Cơ thủ Hàn Quốc đoạt cúp PBA thứ 5 ở tuổi 19"},
            "5": {"label": "VẬT TỰ DO RAF 15", "value": "CEJUDO THẮNG 11-0 TỐNG Á ĐÔNG", "sub": "Kết thúc chóng vánh chỉ sau 3 phút 25 giây"},
            "8": {"label": "CUỘC ĐUA 1000 BÀN", "value": "RONALDO (987) BỨT TỐC", "sub": "Messi nghỉ gần 3 tháng sau khi Inter Miami bị loại"},
        },
        "slots": [
            _slot("title", 0, [_url(TN_QUANGVIET)], "THANH NIÊN / VFF", "Ông Phạm Quang Việt được đề xuất làm Phó tổng thư ký VFF toàn thời gian"),
            _slot("title", 0, [_url("https://img-s-msn-com.akamaized.net/tenant/amp/entityid/AA1YKWK1.img?w=3282&h=1846&m=4&q=76")], "THANH NIÊN / PBA", "Cơ thủ 19 tuổi Kim Young-won giành danh hiệu PBA thứ năm trong sự nghiệp"),
            _slot("title", 0, [_url(TT_CR7)], "TUỔI TRẺ / AL NASSR", "Cristiano Ronaldo có cơ hội tiến sát mốc 1000 bàn khi Messi nghỉ dài ngày"),
            # Câu 1: VFF Quang Việt
            _slot("sentence", 1, [_url(TN_QUANGVIET)], "THANH NIÊN / VFF", "Cựu biên tập viên VTV Phạm Quang Việt đang giữ chức GĐĐH CLB Ninh Bình"),
            # Câu 2: Patiwat Khammai
            _slot("sentence", 2, [_url(TT_KHAMMAI)], "TUỔI TRẺ / AIS", "Thủ thành tuyển Thái Lan Patiwat Khammai choáng ngất trên sân ở Thai League"),
            # Câu 3: Billiards Nhất Hòa & Kim Young-won
            _slot("sentence", 3, [_url(TN_NHATHOA)], "THANH NIÊN / GIA LAI", "Nguyễn Nhất Hòa ngược dòng thắng Trần Thanh Lực 40-34 vào chung kết Đại hội"),
            _slot("sentence", 3, [_url("https://b-cdn.kozoom.com/uploads/2024_02/88aabfbf5fa9c9c24894587a0efe4256.jpeg")], "KOZOOM / PBA", "Thần đồng 19 tuổi Kim Young-won thắng áp đảo 4-0 ở chặng sáu PBA Tour"),
            # Câu 4: Bóng bàn Trung Quốc
            _slot("sentence", 4, [_url(TT_FAN), _url(TT_LIANG)], "TUỔI TRẺ / TÂN HOA XÃ", "Phàn Chấn Đông và Lương Tĩnh Côn vắng mặt ở World Cup đồng đội hỗn hợp 2026"),
            # Câu 5: Henry Cejudo vs Tống Á Đông
            _slot("sentence", 5, [_url(TT_CEJUDO_1), _url(TT_CEJUDO_2)], "TUỔI TRẺ / SBN", "Henry Cejudo hạ áp đảo Tống Á Đông 11-0 ở sự kiện vật tự do RAF 15"),
            # Câu 6: Sawe & O'Sullivan
            _slot("sentence", 6, [_ddgs("Sabastian Sawe London Marathon athletics")], "BING SEARCH", "Sabastian Sawe nhận giải Khoảnh khắc của năm với kỷ lục London Marathon"),
            _slot("sentence", 6, [_ddgs("Ronnie O'Sullivan snooker UK Championship")], "BING SEARCH", "Ronnie O'Sullivan thắng Jack Lisowski 6-4 ở vòng mở màn UK Championship"),
            # Câu 7: Sirius & Martin Schindler
            _slot("sentence", 7, [_url("https://www.am850.com/wp-content/uploads/2026/11/Another-unprecedented-champion-in-the-Swedish-league.jpeg")], "BBC SPORT / ALLSVENSKAN", "CLB Sirius lần đầu đăng quang ngôi vô địch Thụy Điển sau 119 năm"),
            _slot("sentence", 7, [_url(BBC_DARTS)], "BBC SPORT", "Martin Schindler vô địch Players Championship Finals sau màn lội ngược dòng 11-8"),
            # Câu 8: Ronaldo & Messi
            _slot("sentence", 8, [_url(TT_CR7)], "TUỔI TRẺ / AL NASSR", "Cristiano Ronaldo có tới 14 trận phía trước để hướng tới cột mốc 1000 bàn"),
            _slot("sentence", 8, [_ddgs("Lionel Messi Inter Miami MLS")], "BING SEARCH", "Lionel Messi bước vào kỳ nghỉ gần ba tháng sau khi Inter Miami dừng bước sớm"),
        ],
    },
]
