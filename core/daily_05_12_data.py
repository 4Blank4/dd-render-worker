# -*- coding: utf-8 -*-
"""
daily_05_12_data.py — Dữ liệu kịch bản & kế hoạch hình ảnh bản tin 16:9 ngày 05.12.2026
Tuân thủ quy chuẩn:
  - Mở đầu (00): Đường Hầm Thẻ 3D Coverflow (intro_mode='coverflow_3d', ngày lẻ)
    & Thoại Open-Loop Hook (22–28s, Zero-Spoiler, post_pause_sec=0.75)
  - 26 bản tin chính độc lập (01–26): Thế giới & Tin nóng trước (01–17) -> Việt Nam & Khu vực sau (18–26),
    1 sự kiện / 1 vấn đề = 1 tin (Anti-Bundling), luân phiên Nam/Nữ
  - Mục 27 (CÁC TIN THỂ THAO KHÁC): 100% Giọng Nữ Ngọc Huyền điểm nhanh 14 tin bên lề
  - Nâng cấp thị giác v2.5: gắn `sentence_charts` (match_scoreboard, stat_bars, editorial_quote,
    split_contrast, hud_kpi_card) theo ngữ cảnh từng tin
  - Chuẩn ngắt nhịp TTS (max 28 từ/vế, max 48 từ/câu) & chống trùng lặp ảnh liên tiếp 100%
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


# ── URL ảnh báo chí sạch HD 04.12 – 05.12.2026 (Việt Nam & Thế giới) ──

# Tin 01: Man City nguy cơ bị trừ 60 điểm
TT_MC_1 = "https://cdn2.tuoitre.vn/471584752817336320/2026/9/26/man-city-17904212706741339401895.jpg"
TT_MC_MUBARAK = "https://cdn2.tuoitre.vn/471584752817336320/2026/11/17/mubarak-man-city-1-17948863130121533208229.jpg"
TT_MC_COVER = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/4/man-city-17904212706741339401895-28-148-446-947-crop-1796380596184141567583.jpg"

# Tin 02: Enzo Maresca đòi băng ghi âm VAR
GUA_MARESCA = "https://i.guim.co.uk/img/media/298a889771eb19dcee56932914b177571c33b57c/306_261_1569_1254/master/1569.jpg?width=1200&dpr=1&s=none&crop=none"

# Tin 03: Cha con Cristiano Ronaldo
TN_CR7_1 = "https://images2.thanhnien.vn/528068263637045248/2026/12/4/ronaldo--179642853875650573388.jpg"
VNE_CR7_2 = "https://i1-thethao.vnecdn.net/2026/12/05/ronaldo-jpeg-1796412255-8866-1796412261.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=Ru9XBwv_B0kD7K0uTJa8kQ"
TT_CR7_4 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/4/ronaldo-21112026-17952214854191231442276.jpeg"

# Tin 04: U17 World Cup tứ kết
TN_U17_JPN = "https://images2.thanhnien.vn/528068263637045248/2026/12/4/93226687420434992263385522867736654715146449n-17964069182441003211141.jpeg"
TT_U17_MALI = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/4/u17-mali-bi-1-17963928555781864203614.jpg"

# Tin 05 & 06: Man Utd & Pochettino & Beckham
TN_MU_POCH = "https://images2.thanhnien.vn/528068263637045248/2026/12/4/21b-17963979335571448525999.jpg"
GUA_MU_POCH_2 = "https://i.guim.co.uk/img/media/0d69d8cd5af8a7ced73896b6e813f03b12065b6d/0_0_3120_2208/master/3120.jpg?width=1200&dpr=1&s=none&crop=none"
VNE_BECKHAM = "https://i1-thethao.vnecdn.net/2026/12/04/2026-07-14T190341Z-1613635019-9871-3969-1796388709.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=RWj0cjRh6wsPBY3zUYY5cg"
VNE_SHERINGHAM = "https://i1-thethao.vnecdn.net/2026/12/04/sheringham-1796388533-1879-1796388709.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=QZV14bcQF8X7hvQpgS6h7w"

# Tin 07 & 08: Bologna-Roma & Bayern-Paderborn
GUA_BOLOGNA = "https://i.guim.co.uk/img/media/bdf9cea138b5dd290d2d67309978f3764f5a0efa/0_151_3072_1723/master/3072.jpg?width=1200&dpr=1&s=none&crop=none"
GUA_ULREICH = "https://i.guim.co.uk/img/media/4ea7b1cc433e03ed9d8b33d8b67dcc44bb0f874f/223_0_1778_1422/master/1778.jpg?width=1200&dpr=1&s=none&crop=none"

# Tin 09: Arda Guler Real Madrid
VNE_GULER_1 = "https://i1-thethao.vnecdn.net/2026/12/04/guler-1796366248-9834-1796366877.jpg?w=1200&h=675&q=100&dpr=1&fit=crop&s=oqGWiqa3Lah2TSr_P5V5aw"
VNE_GULER_FK = "https://iv1.vnecdn.net/thethao/images/web/2026/12/04/cu-da-phat-thanh-ban-thang-cua-guler-vao-luoi-sociedad-1796366851.jpg?w=0&h=0&q=100&dpr=1&fit=crop&s=pViosw6PTUO3TNZeDjlj0A"

# Tin 10 & 11: Cờ vua Thế giới & Timur Turlov
GUA_CHESS_1 = "https://i.guim.co.uk/img/media/de3ee50077f6e9d44668f8b9d566687c6809e818/0_0_8256_5504/master/8256.jpg?width=1200&dpr=1&s=none&crop=none"
GUA_CHESS_GUKESH = "https://i.guim.co.uk/img/media/cb225deeddb8570cee33dccfb45219577b12398e/0_0_5730_3812/master/5730.jpg?width=1200&dpr=1&s=none&crop=none"
GUA_CHESS_SINDAROV = "https://i.guim.co.uk/img/media/832ba796ac6205af6b2c92e9d22f75489e26d280/0_0_5684_3789/master/5684.jpg?width=1200&dpr=1&s=none&crop=none"
GUA_TURLOV_1 = "https://i.guim.co.uk/img/media/3902f3e06150ae5228e0aafa29fa2cc12e935787/104_0_4155_3324/master/4155.jpg?width=1200&dpr=1&s=none&crop=none"
GUA_TURLOV_2 = "https://i.guim.co.uk/img/media/fd532ff80ade2aa2cd80197aef4c87e1f7f32084/0_0_9984_6656/master/9984.jpg?width=1200&dpr=1&s=none&crop=none"

# Tin 12: Bơi ngắn Bắc Kinh - Lani Pallister
GUA_PALLISTER_1 = "https://i.guim.co.uk/img/media/ee0220b764c4133683cca524ec11f295a0ed1fa1/514_0_3023_2419/master/3023.jpg?width=1200&dpr=1&s=none&crop=none"
GUA_PALLISTER_2 = "https://i.guim.co.uk/img/media/c78fd239c16d72b846093397f502f9eba9185bcf/399_0_4325_3460/master/4325.jpg?width=1200&dpr=1&s=none&crop=none"

# Tin 13: Snooker UK Championship
GUA_TRUMP_1 = "https://i.guim.co.uk/img/media/32d6d88af3255876465270e8b6fc5a319955f001/0_0_2949_1966/master/2949.jpg?width=1200&dpr=1&s=none&crop=none"
GUA_CHANG = "https://i.guim.co.uk/img/media/04536801e1a3c3befdb8ee2dad70510fb3da2628/0_0_4470_2980/master/4470.jpg?width=1200&dpr=1&s=none&crop=none"
GUA_ZHANG = "https://i.guim.co.uk/img/media/5f4c1556eeb98ab443b63af94cad3a060efe9e9b/274_0_2751_2201/master/2751.jpg?width=1200&dpr=1&s=none&crop=none"

# Tin 14: F1 Abu Dhabi
BBC_NORRIS = "https://ichef.bbci.co.uk/ace/standard/3840/cpsprodpb/1928/live/a85f0020-efea-11f1-94e8-f5fc2bd6120d.jpg"
GUA_VERSTAPPEN = "https://i.guim.co.uk/img/media/99c724a0fa420e556d2eff95e7129054e138f5a5/0_0_8256_5504/master/8256.jpg?width=1200&dpr=1&s=none&crop=none"
SKY_RUSSELL = "https://e0.365dm.com/26/12/1600x900/skysports-george-russell-mercedes_7424435.jpg?20261204174945&outputformat=webp"

# Tin 15: Zuffa Boxing 14
SKY_MARTIN_BITE = "https://e0.365dm.com/26/12/1600x900/skysports-charles-martin-zuffa-boxing_7424348.jpg?20261204155332&outputformat=webp"
SKY_MCKENNA = "https://e0.365dm.com/26/12/1600x900/skysports-aaron-mckenna-jevgenijs-aleksejevs_7424529.jpg?20261204195707&outputformat=webp"
SKY_SIRENKO = "https://e0.365dm.com/26/12/768x432/skysports-vladyslav-sirenko_7424336.jpg?20261204154529"
SKY_MASSEY = "https://e0.365dm.com/26/12/768x432/skysports-jack-massey-andrew-tabiti_7424496.jpg?20261204190225"

# Tin 16: Tiger Woods Hero World Challenge R2
BBC_TIGER_R2 = "https://ichef.bbci.co.uk/ace/standard/2048/cpsprodpb/07dc/live/348814c0-f01c-11f1-b5c0-67be8ccceb6a.jpg"
BBC_TIGER_2 = "https://ichef.bbci.co.uk/ace/standard/1536/cpsprodpb/ba76/live/bbc878b0-ef47-11f1-ac9e-c777e43aa98b.jpg"
SKY_TIGER_R2 = "https://e0.365dm.com/26/12/1600x900/skysports-tiger-woods_7424528.jpg?20261204195035&outputformat=webp"
GUA_TIGER_R2 = "https://i.guim.co.uk/img/media/0a8774249b13503c32fa946dea689b8f247f4873/514_0_5137_4109/master/5137.jpg?width=1200&dpr=1&s=none&crop=none"

# Tin 17: Senegal khiếu nại CAF
GUA_CAF_SEN = "https://i.guim.co.uk/img/media/dc66cba2c05c36aac89aaf4a3b2894e8b0fb2c31/356_0_3698_2960/master/3698.jpg?width=1200&dpr=1&s=none&crop=none"

# Tin 18: V-League Công an TP.HCM 1-1 Nam Định
TN_CA_1 = "https://images2.thanhnien.vn/528068263637045248/2026/12/4/17963878370904359204692146569787g4611172916459454650e8a6e3bc6f69e4bd25808d6fe0fe5c84-17963883474711908977020.jpg"
TN_CA_2 = "https://images2.thanhnien.vn/528068263637045248/2026/12/4/17963856098563576294910078915045g785497520087887266239e8d83401599f8ac1eac65267b110c-17963885433031857836819.jpg"
TN_CA_3 = "https://images2.thanhnien.vn/528068263637045248/2026/12/4/17963856099493576294910078915045g785497520087887266e9ee834da739aef269c51384cbb7f2ac-179638834740574219289.jpg"
DT_CA_4 = "https://cdnphoto.dantri.com.vn/sgJjmvN2JFA4UHTnzeMdcPSFAh0=/thumb_w/1020/2026/12/04/catp3da4-12-26-1796390940731.jpeg"
TT_CA_HLV = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/4/hlv-vu-hong-viet-17963925950811203887022.jpg"

# Tin 19: HAGL vs CLB Đồng Nai - Công Phượng
TN_CP_1 = "https://images2.thanhnien.vn/528068263637045248/2026/12/4/20a-1796397933495183151302.jpg"

# Tin 20: Bóng đá VN nguy cơ vắng ACLE 2 mùa
TT_ACLE_1 = "https://cdn2.tuoitre.vn/471584752817336320/2026/11/7/17940544938008973244394868833818g1403878125800189414fc16ce84870552738c739dae16262a41-1794054551952701573789.jpg"
TT_ACLE_2 = "https://cdn2.tuoitre.vn/471584752817336320/2026/11/18/1371794983253-cahn-jdt-to-face-off-in-heavyweight-shopee-cup-group-b-clash11zon-17950015724581773344494.jpg"
TT_ACLE_QV = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/4/quang-ving-edit-17963926323761104702639-59-0-1106-2000-crop-17963926774291859317593.jpg"

# Tin 21: Hợp đồng HLV Kim Sang Sik
DT_KIM_1 = "https://cdnphoto.dantri.com.vn/meujGTON14B3ojt8HojUoxSf0Hk=/thumb_w/1020/2026/12/04/kim-sang-sik-16-1786117629078-1796366337646.jpg"
DT_KIM_2 = "https://cdnphoto.dantri.com.vn/ZFgvpbhy-a2-UMb_mMtl3KbWLwo=/thumb_w/1020/2026/12/04/kimsangsik-1714644590480-1796366450889.jpg"
DT_KIM_3 = "https://cdnphoto.dantri.com.vn/FCKgMbT-qCpyk4cttzb-sQbHLos=/thumb_w/1020/2026/12/03/bao-indonesia-noi-loi-that-long-ve-hlv-kim-sang-sik-1753959028512-1796282393876.jpg"

# Tin 22: Bảng tổng sắp Đại hội TDTT 2026 (161 HCV TP.HCM)
TT_DH_1 = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/4/quan-doi-ha-noi-bong-chuyen-nu-dai-hoi-the-thao-toan-quoc-17961381549521769984039-105-0-1111-1921-crop-1796398373909935520597.jpg"
TT_DH_CHESS = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/4/1796226894729254397983130936341125439798313093634118eb7afbe53bd6f191adbce4e2c79000e-17963662523421860040288.jpg"

# Tin 23: Chung kết bóng đá nam U21 CAND vs U21 Quân Đội
TT_U21_QD = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/4/cong-phuong-an-mung-17963956135331695458241.jpeg"
TT_U21_CAND = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/4/u21-cand-an-mung-17963957680252066351343.jpeg"

# Tin 24: Bóng chuyền nữ Tây Ninh 1-3 Hà Nội
TN_BC_1 = "https://images2.thanhnien.vn/528068263637045248/2026/12/4/1796373102133384643385250614494838464338525061449484dda150c51a8eee8b98cca6d2519f018-1796376686710764434614.jpg"
TN_BC_2 = "https://images2.thanhnien.vn/528068263637045248/2026/12/4/179637318216238464338525061449483846433852506144948c6df566ee4b24ad494ae9428bd77eb26-1796376686652466378595.jpg"
TN_BC_3 = "https://images2.thanhnien.vn/528068263637045248/2026/12/4/17963730975413846433852506144948384643385250614494860c5cd90166f8749d969ea6a5451fc4e-179637668679047793777.jpg"
TT_BC_4 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/4/bong-chuyen-tay-ninh-ha-noi-dai-hoi-the-thao-toan-quoc-2-1796379168905238652430.jpeg"

# Tin 25: Cua rơ Lào Cai 3 HCV
TN_CUARO_1 = "https://images2.thanhnien.vn/528068263637045248/2026/12/4/21a-1796397933530905246891.jpg"

# Tin 26: Pickleball Đại hội 2026
TT_PICKLE_1 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/4/53727291941508032951530808504421630353745188n-1796398773221459803115.jpg"

# Tin 27: Các tin thể thao khác
VNE_ROONEY = "https://i1-thethao.vnecdn.net/2026/12/04/Rooney-1796381717-4740-1796381887.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=PownfCK4MgnW6tUtEs6e-w"
VNE_ATLETICO = "https://i1-thethao.vnecdn.net/2026/12/04/AFP-20261202-D9BH7V4-v1-MidRes-8345-4129-1796366995.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=rCQLX5eh96ztc5Ftvxq90Q"
VNE_NEYMAR = "https://i1-thethao.vnecdn.net/2026/12/04/Screenshot-2026-12-04-135346-1-9921-7224-1796368446.png?w=0&h=0&q=100&dpr=1&fit=crop&s=Vx0LKZHrtkJ4nhvCdL0fsA"
GUA_MELB_CUP = "https://i.guim.co.uk/img/media/c941c2cc13ff93fcfeac31c5d66cdbe455b12b01/0_0_3000_2104/master/3000.jpg?width=1200&dpr=1&s=none&crop=none"
SKY_HURTS = "https://e0.365dm.com/26/12/1600x900/skysports-jalen-hurts_7424403.jpg?20261204172027&outputformat=webp"
GUA_TRUMP_MLB = "https://i.guim.co.uk/img/media/e50f0ec394f46f67e5751b0fef6414f552500e00/988_0_5208_4166/master/5208.jpg?width=1200&dpr=1&s=none&crop=none"
SKY_VASSEUR = "https://e0.365dm.com/26/12/1600x900/skysports-fred-vasseur-lewis_7424316.jpg?20261204152024&outputformat=webp"
BBC_KYRGIOS = "https://ichef.bbci.co.uk/ace/standard/969/cpsprodpb/1724/live/3f9db2c0-efb3-11f1-b8d8-69eda37c74e8.jpg"
TT_BRAZIL_G = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/4/reinaldomirassolxgremiobrasileirao-1-1796379230790107099569.jpg"
TN_BPV = "https://images2.thanhnien.vn/528068263637045248/2026/12/4/bpv-pl-17964107876911980668417.jpeg"
TT_LLH = "https://cdn2.tuoitre.vn/471584752817336320/2026/2/28/lai-ly-huynh-ngu-duong-boi-4-17722962509731438018274.png"
TT_BOI_SH = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/4/khanh-17963658522152100657554.jpg"
TN_BAPHU = "https://images2.thanhnien.vn/zoom/1200_630/528068263637045248/2026/12/4/9363962381822026362400994943315710382562472n-1796390686168620385612-119-0-722-1152-crop-17963907727971137870481.jpeg"
TT_PUBG_COVER = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/4/himass-tanvuu-3-17944866581661721679261-0-0-382-730-crop-17963932786611007511127.jpg"


# ── CẢNH MỞ ĐẦU (INTRO ID 00): COVERFLOW 3D (Ngày lẻ) + OPEN-LOOP HOOK ──
INTRO_DATA: Dict[str, Any] = {
    "id": 0,
    "group": "MỞ ĐẦU BẢN TIN • 05.12",
    "title": "Toàn cảnh thể thao 05/12",
    "intro_mode": "coverflow_3d",
    "open_loop": True,
    "hide_title": True,
    "post_pause_sec": 0.75,
    "summary": (
        "Bóng đá Anh vừa rúng động trước thông tin rò rỉ về một án phạt trừ điểm chưa từng có tiền lệ, đang đe dọa trực tiếp vị thế của nhà cựu vô địch Ngoại hạng Anh. "
        "Trong khi đó, hai cha con siêu sao Bồ Đào Nha bất ngờ cùng nhau tỏa sáng trong cùng một ngày, còn đấu trường U17 World Cup đã chính thức lộ diện đủ tám anh tài. "
        "Tại Việt Nam, vòng mười V-League chứng kiến bước ngoặt bất ngờ trên băng ghế chỉ đạo, giữa lúc cuộc đua huy chương Đại hội toàn quốc bước vào giai đoạn bứt phá. "
        "Mời quý vị cùng theo dõi chi tiết toàn bộ diễn biến đáng chú ý ngay sau đây."
    ),
    "voice_segments": [
        {
            "voice_preset": "primary",
            "text": "Bóng đá Anh vừa rúng động trước thông tin rò rỉ về một án phạt trừ điểm chưa từng có tiền lệ, đang đe dọa trực tiếp vị thế của nhà cựu vô địch Ngoại hạng Anh.",
        },
        {
            "voice_preset": "secondary",
            "text": "Trong khi đó, hai cha con siêu sao Bồ Đào Nha bất ngờ cùng nhau tỏa sáng trong cùng một ngày, còn đấu trường U17 World Cup đã chính thức lộ diện đủ tám anh tài.",
        },
        {
            "voice_preset": "primary",
            "text": "Tại Việt Nam, vòng mười V-League chứng kiến bước ngoặt bất ngờ trên băng ghế chỉ đạo, giữa lúc cuộc đua huy chương Đại hội toàn quốc bước vào giai đoạn bứt phá.",
        },
        {
            "voice_preset": "secondary",
            "is_bridge": True,
            "text": "Mời quý vị cùng theo dõi chi tiết toàn bộ diễn biến đáng chú ý ngay sau đây.",
        },
    ],
    "source": "Thanh Niên / VnExpress / BBC Sport",
    "news_source": "ĐIỂM ĐỌC THỂ THAO",
    "credit": "Reuters / FIFA / Tuổi Trẻ",
    "voice_preset": "mixed",
    "stat_badges": {
        "1": {"label": "NGOẠI HẠNG ANH", "value": "ÁN PHẠT RÒ RỈ GÂY SỐC"},
        "2": {"label": "SAUDI PRO LEAGUE & U17", "value": "HAI THẾ HỆ CÙNG TỎA SÁNG"},
        "3": {"label": "BÓNG ĐÁ & ĐẠI HỘI VN", "value": "CUỘC ĐUA TĂNG TỐC"},
        "4": {"label": "BẢN TIN 05.12", "value": "ĐIỂM ĐỌC THỂ THAO"},
    },
    "slots": [
        _slot(
            "sentence",
            1,
            [_url(TT_MC_1), _url(GUA_MARESCA)],
            "Reuters / PA",
            "Manchester City đối diện thông tin rò rỉ án phạt lịch sử",
        ),
        _slot(
            "sentence",
            2,
            [_url(TN_CR7_1), _url(TN_U17_JPN)],
            "Reuters / FIFA",
            "Cha con Cristiano Ronaldo cùng ghi bàn và U17 World Cup",
        ),
        _slot(
            "sentence",
            3,
            [_url(TN_CA_1), _url(TT_DH_1)],
            "Khả Hòa / Tuổi Trẻ",
            "V-League vòng 10 và Đại hội Thể thao toàn quốc 2026",
        ),
        _slot(
            "sentence",
            4,
            [_url(BBC_NORRIS), _url(GUA_TRUMP_1)],
            "BBC Sport / Shutterstock",
            "Chuyển tiếp vào toàn cảnh bản tin thể thao 05/12",
        ),
    ],
}


# ── 26 BẢN TIN CHÍNH ĐỘC LẬP + MỤC 27 CÁC TIN THỂ THAO KHÁC ──
NEWS_SPECS: List[Dict[str, Any]] = [
    # ═══════════════ CỤM 1: BÓNG ĐÁ & THỂ THAO THẾ GIỚI (01–17) ═══════════════
    {
        "id": 1,
        "group": "NGOẠI HẠNG ANH",
        "title": "Rò rỉ kịch bản Man City bị trừ tới 60 điểm trong vụ 115 cáo buộc tài chính Ngoại hạng Anh",
        "summary": (
            "Hồ sơ 115 cáo buộc vi phạm tài chính của Manchester City vừa nóng trở lại, sau những tiết lộ đáng chú ý từ truyền thông nước Anh. "
            "Tờ The Times cho biết nhiều quan chức cấp cao trong Chính phủ Anh nhận định đội chủ sân Etihad khó lật ngược được phán quyết, khi tiến hành kháng cáo kết luận của Ủy ban độc lập. "
            "Trong khi đó, bình luận viên Alan Brazil của đài talkSPORT tiết lộ từ hai nguồn tin riêng rằng, án phạt trừ tới 60 điểm đang được cân nhắc, mức phạt vượt xa kỷ lục trừ 10 điểm của Everton."
        ),
        "source": "The Times / talkSPORT / Tuổi Trẻ",
        "news_source": "THE TIMES / TUỔI TRẺ",
        "credit": "Reuters / Man City",
        "voice_preset": "primary",
        "sentence_charts": {
            "3": {
                "kind": "stat_bars",
                "kicker": "KỶ LỤC TRỪ ĐIỂM NGOẠI HẠNG ANH",
                "title": "So sánh mức phạt rò rỉ với các tiền lệ lịch sử",
                "unit": "Đơn vị: Điểm bị trừ",
                "items": [
                    {"label": "Man City (Rò rỉ)", "value": 60, "display": "60 điểm?", "highlight": True},
                    {"label": "Everton (11/2023)", "value": 10, "display": "10 điểm (giảm còn 6)", "color": "linear-gradient(90deg, #F59E0B, #FBBF24)"},
                    {"label": "Portsmouth (2009–10)", "value": 9, "display": "9 điểm", "color": "linear-gradient(90deg, #38BDF8, #06B6D4)"},
                    {"label": "Nottingham Forest (2024)", "value": 4, "display": "4 điểm", "color": "linear-gradient(90deg, #64748B, #94A3B8)"},
                ],
            },
        },
        "slots": [
            _slot("title", 0, [_url(TT_MC_1), _url(TT_MC_MUBARAK)], "Reuters / Man City", "Man City đối mặt án phạt rò rỉ trừ 60 điểm"),
            _slot("sentence", 1, [_ddgs("Pep Guardiola Manchester City Etihad match 2026"), _ddgs("Manchester City Premier League players action")], "Getty Images", "Vụ 115 cáo buộc tài chính Ngoại hạng Anh nóng trở lại"),
            _slot("sentence", 2, [_url(TT_MC_MUBARAK), _ddgs("Manchester City club crest Etihad Stadium")], "Man City / Getty Images", "Chính phủ Anh lên kịch bản ứng phó kết quả kháng cáo"),
            _slot("sentence", 3, [_url(TT_MC_COVER), _ddgs("Manchester City team huddle Premier League")], "Reuters / Tuổi Trẻ", "Thông tin rò rỉ mức phạt lên tới 60 điểm"),
        ],
    },
    {
        "id": 2,
        "group": "NGOẠI HẠNG ANH",
        "title": "HLV Enzo Maresca yêu cầu PGMOL công khai băng ghi âm VAR đại chiến Arsenal gặp Man City",
        "summary": (
            "Ngay sau khi Ban trọng tài Anh thừa nhận sai sót ở pha bóng chạm tay của Viktor Gyökeres, huấn luyện viên Enzo Maresca đã lên tiếng đòi hỏi sự minh bạch cho người hâm mộ. "
            "Thuyền trưởng Manchester City cho rằng đội bóng đã được mời nghe riêng, nhưng cổ động viên mới là những người xứng đáng được nghe trực tiếp toàn bộ băng ghi âm phòng VAR. "
            "Phát biểu cứng rắn được ông đưa ra ngay trước chuyến làm khách đầy thử thách tới sân của Brentford cuối tuần này, nhằm thu hẹp khoảng cách với đội đầu bảng Arsenal."
        ),
        "source": "The Guardian",
        "news_source": "THE GUARDIAN",
        "credit": "Martin Rickett / PA",
        "voice_preset": "secondary",
        "sentence_charts": {
            "2": {
                "kind": "editorial_quote",
                "kicker": "PHÁT BIỂU CỦA HLV ENZO MARESCA",
                "title": "Yêu cầu công khai băng ghi âm phòng VAR",
                "quote": "Họ thừa nhận có sai sót nhưng như thế là chưa đủ. Không chỉ câu lạc bộ hay huấn luyện viên, người hâm mộ cũng xứng đáng được nghe đoạn băng ghi âm đó.",
                "author": "Enzo Maresca",
                "role": "HLV trưởng Manchester City",
                "source_tag": "THE GUARDIAN",
                "is_portrait": False,
            },
        },
        "slots": [
            _slot("title", 0, [_url(GUA_MARESCA), _ddgs("Enzo Maresca Manchester City press conference")], "PA / Getty Images", "Enzo Maresca yêu cầu công khai băng ghi âm VAR"),
            _slot("sentence", 1, [_ddgs("Viktor Gyokeres Arsenal Manchester City match"), _url(GUA_MARESCA)], "Getty Images / PA", "PGMOL thừa nhận sai sót ở tình huống của Viktor Gyokeres"),
            _slot("sentence", 2, [_ddgs("Enzo Maresca Manchester City touchline"), _ddgs("Premier League VAR screen Stockley Park")], "Getty Images", "Maresca đòi minh bạch cho người hâm mộ"),
            _slot("sentence", 3, [_ddgs("Brentford Manchester City Premier League match"), _ddgs("Manchester City players training 2026")], "Getty Images", "Man City chuẩn bị làm khách trên sân Brentford"),
        ],
    },
    {
        "id": 3,
        "group": "SAUDI PRO LEAGUE",
        "title": "Cha con Cristiano Ronaldo cùng tỏa sáng trong một ngày, CR7 chạm mốc 988 bàn thắng",
        "summary": (
            "Rạng sáng 5 tháng 12, Cristiano Ronaldo tỏa sáng đúng lúc với pha đánh đầu dũng mãnh ở phút 61 từ quả phạt góc của João Félix, giúp Al Nassr đánh bại Al Qadsiah 1-0 tại vòng 14 Saudi Pro League. "
            "Chiến thắng này đưa Al Nassr vượt qua chính đối thủ để chiếm ngôi nhì bảng với 34 điểm, chỉ còn kém đội dẫn đầu Al Hilal hai điểm. "
            "Bàn thắng mới nhất nâng tổng thành tích sự nghiệp của siêu sao 41 tuổi lên 988 bàn, tức chỉ còn 12 pha lập công nữa là chạm cột mốc 1000 bàn lịch sử. "
            "Đáng chú ý, chỉ ít giờ trước đó, cậu con trai 16 tuổi Cristiano Jr cũng lập cú đúp giúp đội U17 Al Nassr hòa U17 Al Fateh 2-2, nâng tổng số bàn lên 13 bàn trong bảy trận gần nhất."
        ),
        "source": "Thanh Niên / Tuổi Trẻ / Gulf News",
        "news_source": "THANH NIÊN / GULF NEWS",
        "credit": "Reuters / Al Nassr",
        "voice_preset": "primary",
        "sentence_charts": {
            "3": {
                "kind": "hud_kpi_card",
                "badge": "HÀNH TRÌNH LỊCH SỬ CỦA CR7",
                "big_value": "988 BÀN",
                "label": "Cristiano Ronaldo chỉ còn cách mốc 1000 bàn đúng 12 pha lập công",
                "sub": "Đánh đầu ghi bàn phút 61 giúp Al Nassr thắng Al Qadsiah 1-0",
                "exit_fx": "zoom_dissolve",
            },
            "4": {
                "kind": "split_contrast",
                "kicker": "NGÀY RỰC SÁNG CỦA HAI CHA CON NHÀ RONALDO",
                "title": "Cùng lập công cho Al Nassr trong vòng vài giờ",
                "subtitle": "Ngày 04–05/12/2026",
                "center_tag": "3 BÀN",
                "left": {
                    "badge": "ĐỘI 1 AL NASSR",
                    "title": "Cristiano Ronaldo",
                    "value": "988 BÀN",
                    "note": "Ghi bàn duy nhất phút 61 hạ Al Qadsiah 1-0, leo lên nhì bảng (34 điểm).",
                },
                "right": {
                    "badge": "U17 AL NASSR",
                    "title": "Cristiano Jr",
                    "value": "CÚ ĐÚP",
                    "note": "Ghi 2 bàn trận hòa Al Fateh 2-2, đạt 13 bàn qua 7 trận gần nhất.",
                },
            },
        },
        "slots": [
            _slot("title", 0, [_url(TN_CR7_1), _url(VNE_CR7_2)], "Reuters / Al Nassr", "Cha con Ronaldo cùng ghi bàn trong một ngày"),
            _slot("sentence", 1, [_url(VNE_CR7_2), _url(TT_CR7_4)], "Al Nassr / Reuters", "Ronaldo đánh đầu ghi bàn phút 61 hạ Al Qadsiah 1-0"),
            _slot("sentence", 2, [_url(TT_CR7_4), _ddgs("Al Nassr team celebration Saudi Pro League 2026")], "Reuters", "Al Nassr chiếm ngôi nhì bảng với 34 điểm"),
            _slot("sentence", 3, [_url(TN_CR7_1), _ddgs("Cristiano Ronaldo celebration Al Awwal Park")], "Reuters", "CR7 cán mốc 988 bàn thắng sự nghiệp"),
            _slot("sentence", 4, [_ddgs("Cristiano Ronaldo Jr Al Nassr football goal"), _ddgs("Cristiano Ronaldo training Al Nassr")], "Al Nassr / Getty Images", "Cristiano Jr lập cú đúp cho U17 Al Nassr"),
        ],
    },
    {
        "id": 4,
        "group": "U17 WORLD CUP 2026",
        "title": "Xác định đủ 8 đội vào tứ kết U17 World Cup 2026: U17 Nhật Bản phục thù Colombia, U17 Mali toàn thắng",
        "summary": (
            "Vòng một tám U17 World Cup 2026 vừa chính thức khép lại với bốn tấm vé cuối cùng, đưa đủ tám đội mạnh nhất từ bốn châu lục vào tranh tài ở tứ kết. "
            "Đại diện châu Á là U17 Nhật Bản đã trả món nợ vòng bảng ngoạn mục khi thắng ngược U17 Colombia 2-1, nhờ hai pha lập công sắc bén của Maki Kitahara và Kazato Kimura ngay trong hiệp một. "
            "Ở các cặp đấu còn lại, U17 Mali dù chơi thiếu người từ phút 64 vẫn thắng U17 Venezuela 2-0 để nối dài mạch năm trận toàn thắng, trong khi U17 Senegal hạ U17 Hy Lạp 1-0 còn U17 Pháp vượt qua U17 Serbia ở phút bù giờ. "
            "Bốn cặp tứ kết diễn ra ngày 7 tháng 12 tại Doha hứa hẹn bùng nổ giữa Ý gặp Brazil, Mali đụng độ Senegal, Tây Ban Nha chạm trán Argentina và Nhật Bản so tài cùng Pháp."
        ),
        "source": "Thanh Niên / Tuổi Trẻ",
        "news_source": "THANH NIÊN / TUỔI TRẺ",
        "credit": "FIFA",
        "voice_preset": "secondary",
        "sentence_charts": {
            "4": {
                "kind": "split_contrast",
                "kicker": "4 CẶP TỨ KẾT U17 WORLD CUP 2026 (07/12 • DOHA)",
                "title": "8 anh tài từ 4 châu lục bước vào vòng đấu loại trực tiếp",
                "subtitle": "Aspire Zone, Qatar",
                "center_tag": "TỨ KẾT",
                "left": {
                    "badge": "NHÁNH ĐẤU 1",
                    "title": "Ý vs Brazil • Tây Ban Nha vs Argentina",
                    "value": "KINH ĐIỂN",
                    "note": "Hai màn đại chiến giữa các cường quốc bóng đá châu Âu và Nam Mỹ.",
                },
                "right": {
                    "badge": "NHÁNH ĐẤU 2",
                    "title": "Mali vs Senegal • Nhật Bản vs Pháp",
                    "value": "BÙNG NỔ",
                    "note": "Mali toàn thắng 5 trận, còn Nhật Bản là niềm tự hào duy nhất của châu Á.",
                },
            },
        },
        "slots": [
            _slot("title", 0, [_url(TT_U17_MALI), _ddgs("Japan U17 football match action FIFA")], "FIFA", "Đủ 8 đội vào tứ kết U17 World Cup 2026"),
            _slot("sentence", 1, [_ddgs("FIFA U17 World Cup match action football"), _ddgs("U17 World Cup football players pitch")], "FIFA", "4 châu lục góp mặt tại tứ kết U17 World Cup"),
            _slot("sentence", 2, [_ddgs("Samurai Blue Japan football match action"), _ddgs("Japan football players celebration goal")], "FIFA / Getty", "U17 Nhật Bản phục thù U17 Colombia với tỷ số 2-1"),
            _slot("sentence", 3, [_url(TT_U17_MALI), _ddgs("Senegal U17 football team match celebration")], "FIFA", "U17 Mali toàn thắng 5 trận, Senegal và Pháp đi tiếp"),
            _slot("sentence", 4, [_ddgs("France U17 football celebration World Cup"), _url(TT_U17_MALI)], "FIFA", "Bốn cặp tứ kết diễn ra ngày 7/12 tại Doha"),
        ],
    },
    {
        "id": 5,
        "group": "NGOẠI HẠNG ANH",
        "title": "Áp lực bủa vây Man Utd trước trận gặp Coventry: Pochettino thừa nhận CĐV mất niềm tin và nhắc nhở Bruno",
        "summary": (
            "Trước vòng 14 Ngoại hạng Anh gặp tân binh Coventry City hôm nay 5 tháng 12, huấn luyện viên Mauricio Pochettino thừa nhận nhiều cổ động viên Manchester United đang mất niềm tin vào ông. "
            "Chiến lược gia người Argentina vừa trở thành huấn luyện viên đầu tiên sau 105 năm, thua cả ba trận mở màn giải vô địch quốc gia cùng Quỷ đỏ, và khẳng định niềm tin chỉ trở lại khi đội nhà biết thắng. "
            "Song song đó, ông công khai nhắc nhở đội trưởng Bruno Fernandes cần giữ bình tĩnh và chuẩn mực hơn với các trọng tài. "
            "Cùng thời điểm, siêu máy tính Opta đã nâng dự báo nguy cơ rớt hạng của Manchester United lên mức 41 phần trăm."
        ),
        "source": "BBC Sport / Thanh Niên",
        "news_source": "BBC SPORT / THANH NIÊN",
        "credit": "Reuters / PA",
        "voice_preset": "primary",
        "sentence_charts": {
            "2": {
                "kind": "hud_kpi_card",
                "badge": "THỐNG KÊ ĐÁNG BÁO ĐỘNG CỦA MAN UTD",
                "big_value": "41% RỚT HẠNG",
                "label": "Dự báo mới nhất của siêu máy tính Opta trước vòng 14",
                "sub": "MU là đội duy nhất trong 72 CLB chuyên nghiệp Anh chưa thắng đủ 2 trận",
                "exit_fx": "slide_left_blur",
            },
        },
        "slots": [
            _slot("title", 0, [_url(TN_MU_POCH), _url(GUA_MU_POCH_2)], "Reuters / PA", "Pochettino và áp lực bủa vây tại Man Utd"),
            _slot("sentence", 1, [_url(GUA_MU_POCH_2), _ddgs("Old Trafford stadium Manchester United Premier League")], "PA / Getty Images", "Pochettino thừa nhận CĐV mất niềm tin"),
            _slot("sentence", 2, [_url(TN_MU_POCH), _ddgs("Coventry City football stadium match")], "Reuters", "Áp lực trước trận gặp Coventry ở vòng 14"),
            _slot("sentence", 3, [_ddgs("Bruno Fernandes Manchester United referee arguing"), _url(GUA_MU_POCH_2)], "Getty Images / PA", "Nhắc nhở Bruno Fernandes giữ bình tĩnh với trọng tài"),
        ],
    },
    {
        "id": 6,
        "group": "NGOẠI HẠNG ANH",
        "title": "Teddy Sheringham tiến cử David Beckham huy động vốn mua lại Man Utd",
        "summary": (
            "Giữa cơn khủng hoảng chưa thấy lối thoát tại sân Old Trafford, cựu tiền đạo Teddy Sheringham bất ngờ đưa ra lời kêu gọi hướng về đồng đội cũ David Beckham. "
            "Ông cho rằng Beckham sẽ trở thành người hùng vĩ đại nhất lịch sử Manchester United, nếu có thể huy động đủ nguồn lực tài chính để mua lại câu lạc bộ từ gia đình Glazer và tỷ phú Jim Ratcliffe. "
            "Sheringham tin rằng tình yêu sâu sắc từ thế hệ vàng năm 1999, cộng thêm kinh nghiệm đồng sáng lập và điều hành Inter Miami, biến cựu danh thủ 51 tuổi thành ứng viên lý tưởng cho một cuộc chuyển giao."
        ),
        "source": "VnExpress / BOYLE Sports",
        "news_source": "VNEXPRESS / BOYLE SPORTS",
        "credit": "Reuters / VnExpress",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(VNE_BECKHAM), _url(VNE_SHERINGHAM)], "Reuters / VnExpress", "David Beckham được ủng hộ mua lại Man Utd"),
            _slot("sentence", 1, [_url(VNE_SHERINGHAM), _ddgs("Teddy Sheringham Manchester United legend")], "VnExpress / Getty Images", "Teddy Sheringham gợi ý chuyển giao quyền sở hữu"),
            _slot("sentence", 2, [_url(VNE_BECKHAM), _ddgs("Glazer family Sir Jim Ratcliffe Manchester United")], "Reuters / Getty Images", "Mua lại cổ phần từ gia đình Glazer và Jim Ratcliffe"),
            _slot("sentence", 3, [_ddgs("David Beckham Inter Miami stadium owner"), _url(VNE_BECKHAM)], "Getty Images / Reuters", "Kinh nghiệm điều hành Inter Miami từ năm 2018"),
        ],
    },
    {
        "id": 7,
        "group": "SERIE A",
        "title": "Serie A: Bologna quật ngã AS Roma 1-0 nhờ thủ môn cản phạt đền, Roma đứt mạch bất bại",
        "summary": (
            "Chuỗi trận bất bại từ đầu mùa của AS Roma tại Serie A, vừa chính thức dừng lại sau thất bại tối thiểu 0-1 trên sân của Bologna vào rạng sáng 5 tháng 12. "
            "Tiền vệ Tommaso Pobega ghi bàn thắng duy nhất ở cuối hiệp một bằng cú sút chìm hiểm hóc từ ngoài vòng cấm. "
            "Bước sang hiệp hai, tiền đạo vào thay người Donyell Malen mang về quả phạt đền ở phút 52, nhưng thủ môn Lukasz Skorupski đã xuất sắc cản phá thành công. "
            "Người gác đền của Bologna còn liên tiếp từ chối các cơ hội muộn của đội khách, khiến Roma giậm chân ở vị trí nhì bảng với 33 điểm."
        ),
        "source": "The Guardian",
        "news_source": "THE GUARDIAN",
        "credit": "Serena Campanini / EPA",
        "voice_preset": "primary",
        "sentence_charts": {
            "1": {
                "kind": "match_scoreboard",
                "league": "SERIE A • VÒNG ĐẤU SỚM",
                "title": "Bologna chấm dứt mạch bất bại của AS Roma",
                "venue": "STADIO RENATO DALL'ARA",
                "status": "KẾT THÚC",
                "home": {"name": "Bologna", "score": 1, "color": "#EF4444", "note": "Hạng 7 (22 điểm)"},
                "away": {"name": "AS Roma", "score": 0, "color": "#F59E0B", "note": "Thua trận đầu mùa"},
                "events": [
                    {"minute": "44'", "player": "Tommaso Pobega", "team": "Bologna"},
                    {"minute": "52'", "player": "Donyell Malen (Hỏng Pen)", "team": "AS Roma"},
                    {"minute": "77'", "player": "Skorupski cản phá xuất thần", "team": "Bologna"},
                ],
            },
        },
        "slots": [
            _slot("title", 0, [_url(GUA_BOLOGNA), _ddgs("Bologna AS Roma Serie A match")], "EPA / Getty Images", "Bologna đánh bại AS Roma 1-0"),
            _slot("sentence", 1, [_ddgs("AS Roma players Serie A disappointment"), _url(GUA_BOLOGNA)], "Getty Images / EPA", "AS Roma nhận trận thua đầu tiên tại Serie A"),
            _slot("sentence", 2, [_url(GUA_BOLOGNA), _ddgs("Tommaso Pobega Bologna celebration goal")], "EPA / Getty Images", "Tommaso Pobega ghi bàn duy nhất cuối hiệp một"),
            _slot("sentence", 3, [_ddgs("Lukasz Skorupski Bologna goalkeeper save"), _ddgs("Donyell Malen AS Roma match")], "Getty Images", "Skorupski cản phạt đền của Donyell Malen"),
        ],
    },
    {
        "id": 8,
        "group": "BUNDESLIGA",
        "title": "Bundesliga: Bayern Munich thắng nhọc Paderborn 1-0, thủ môn số ba Sven Ulreich hóa người hùng",
        "summary": (
            "Trên sân nhà Allianz Arena, Bayern Munich trải qua 90 phút vất vả mới vượt qua tân binh Paderborn với tỷ số 1-0, qua đó đòi lại ngôi đầu bảng Bundesliga với 26 điểm. "
            "Ngôi sao Michael Olise sớm mở tỷ số ở phút thứ 11 sau đường kiến tạo của tài năng trẻ Lennart Karl, nhưng hàng thủ đội chủ nhà liên tục chao đảo trước sức ép của đội khách. "
            "Trong lần hiếm hoi bắt chính do khủng hoảng chấn thương, thủ môn dự bị số ba Sven Ulreich ở tuổi 38, đã thực hiện hàng loạt pha cứu thua xuất thần cuối trận để bảo toàn ba điểm."
        ),
        "source": "The Guardian",
        "news_source": "THE GUARDIAN",
        "credit": "Anna Szilágyi / EPA",
        "voice_preset": "secondary",
        "sentence_charts": {
            "1": {
                "kind": "match_scoreboard",
                "league": "BUNDESLIGA • VÒNG ĐẤU SỚM",
                "title": "Bayern Munich trở lại ngôi đầu bảng",
                "venue": "ALLIANZ ARENA",
                "status": "KẾT THÚC",
                "home": {"name": "Bayern Munich", "score": 1, "color": "#EF4444", "note": "Đầu bảng (26 điểm)"},
                "away": {"name": "Paderborn", "score": 0, "color": "#38BDF8", "note": "Bỏ lỡ nhiều cơ hội"},
                "events": [
                    {"minute": "11'", "player": "Michael Olise", "team": "Bayern Munich"},
                    {"minute": "13'", "player": "Tom Baack (Xà ngang)", "team": "Paderborn"},
                    {"minute": "85'", "player": "Sven Ulreich (Cứu thua kép)", "team": "Bayern Munich"},
                ],
            },
        },
        "slots": [
            _slot("title", 0, [_url(GUA_ULREICH), _ddgs("Bayern Munich Allianz Arena Bundesliga match")], "EPA / Getty Images", "Bayern Munich thắng nhọc Paderborn 1-0"),
            _slot("sentence", 1, [_ddgs("Michael Olise Bayern Munich goal celebration"), _url(GUA_ULREICH)], "Getty Images / EPA", "Bayern trở lại ngôi đầu Bundesliga với 26 điểm"),
            _slot("sentence", 2, [_ddgs("Michael Olise Bayern Munich action"), _ddgs("Paderborn football players Bundesliga")], "Getty Images", "Michael Olise ghi bàn mở tỷ số phút 11"),
            _slot("sentence", 3, [_url(GUA_ULREICH), _ddgs("Sven Ulreich Bayern Munich goalkeeper")], "EPA / Getty Images", "Thủ môn 38 tuổi Sven Ulreich cứu thua xuất thần"),
        ],
    },
    {
        "id": 9,
        "group": "LA LIGA",
        "title": "Arda Güler bùng nổ với 4 bàn và 8 kiến tạo, thách thức vị thế Mbappé và Bellingham tại Real Madrid",
        "summary": (
            "Tiền vệ 21 tuổi Arda Güler đang tạo nên làn sóng tranh luận sôi nổi tại Real Madrid, khi đạt phong độ ấn tượng với bốn bàn thắng và tám đường kiến tạo chỉ trong 10 trận gần nhất. "
            "Chỉ trong vòng 11 phút ở trận thắng Real Sociedad mới đây, ngôi sao Thổ Nhĩ Kỳ đã đóng góp một siêu phẩm đá phạt cùng hai đường chuyền thành bàn. "
            "Phong độ rực sáng này đặt huấn luyện viên José Mourinho trước bài toán hóc búa về phân chia vai trò giữa Güler, Kylian Mbappé và Jude Bellingham, sau khi ông từng bị chỉ trích vì rút anh ra sân quá sớm ở trận gặp Alavés."
        ),
        "source": "VnExpress / Cadena SER",
        "news_source": "VNEXPRESS / CADENA SER",
        "credit": "Defensa Central",
        "voice_preset": "primary",
        "sentence_charts": {
            "1": {
                "kind": "hud_kpi_card",
                "badge": "NGÔI SAO ĐANG LÊN TẠI REAL MADRID",
                "big_value": "4 BÀN • 8 KIẾN TẠO",
                "label": "Thành tích của Arda Güler trong 10 trận gần nhất",
                "sub": "Ghi 1 bàn và 2 kiến tạo chỉ trong 11 phút trước Real Sociedad",
                "exit_fx": "clip_wipe_left",
            },
        },
        "slots": [
            _slot("title", 0, [_url(VNE_GULER_1), _ddgs("Arda Guler Real Madrid celebration match")], "Defensa Central", "Arda Guler thách thức vị thế tại Real Madrid"),
            _slot("sentence", 1, [_ddgs("Kylian Mbappe Jude Bellingham Real Madrid match 2026"), _ddgs("Arda Guler Real Madrid match action")], "Getty Images", "Guler đạt 4 bàn và 8 kiến tạo trong 10 trận"),
            _slot("sentence", 2, [_url(VNE_GULER_FK), _ddgs("Arda Guler free kick goal Real Madrid")], "Defensa Central", "1 bàn và 2 kiến tạo trong 11 phút trước Sociedad"),
            _slot("sentence", 3, [_ddgs("Jose Mourinho coach touchline football"), _url(VNE_GULER_1)], "Getty Images / Defensa Central", "Bài toán chiến thuật của HLV Jose Mourinho"),
        ],
    },
    {
        "id": 10,
        "group": "CỜ VUA THẾ GIỚI",
        "title": "Cờ vua Thế giới 2026: Javokhir Sindarov cầm hòa ván 9 nghẹt thở, tiến sát ngôi vương trước Gukesh",
        "summary": (
            "Ván đấu thứ chín trận chung kết Cờ vua Thế giới 2026 tại Geneva vừa chứng kiến màn đấu trí căng thẳng nhất từ đầu giải, kéo dài hơn bốn giờ đồng hồ. "
            "Cầm quân trắng trước hệ thống phòng thủ hiện đại của nhà đương kim vô địch Gukesh Dommaraju, kỳ thủ người Uzbekistan Javokhir Sindarov đã vượt qua áp lực cạn giờ để chia điểm sau 41 nước đi. "
            "Kết quả hòa giúp Sindarov giữ vững lợi thế dẫn 5,5 - 3,5 và chỉ cần giành thêm hai điểm trong năm ván còn lại để trở thành nhà vô địch trẻ thứ hai lịch sử."
        ),
        "source": "The Guardian",
        "news_source": "THE GUARDIAN",
        "credit": "Michał Walusza / FIDE",
        "voice_preset": "secondary",
        "sentence_charts": {
            "3": {
                "kind": "split_contrast",
                "kicker": "CHUNG KẾT CỜ VUA THẾ GIỚI FIDE 2026 • SAU VÁN 9",
                "title": "Javokhir Sindarov chỉ còn cách ngôi vương 2 điểm",
                "subtitle": "Geneva, Thụy Sĩ (14 ván)",
                "center_tag": "5,5 – 3,5",
                "left": {
                    "badge": "KẺ THÁCH ĐẤU (UZBEKISTAN)",
                    "title": "Javokhir Sindarov",
                    "value": "5,5 ĐIỂM",
                    "note": "Cần thêm 2 điểm trong 5 ván cuối, đứng trước cơ hội đăng quang đúng sinh nhật 21 tuổi.",
                },
                "right": {
                    "badge": "ĐKVĐ (ẤN ĐỘ)",
                    "title": "Gukesh Dommaraju",
                    "value": "3,5 ĐIỂM",
                    "note": "Chơi phòng thủ chủ động nhưng chưa thể thu hẹp cách biệt 2 điểm.",
                },
            },
        },
        "slots": [
            _slot("title", 0, [_url(GUA_CHESS_1), _url(GUA_CHESS_SINDAROV)], "Michał Walusza / FIDE", "Sindarov cầm hòa Gukesh ở ván 9 tại Geneva"),
            _slot("sentence", 1, [_url(GUA_CHESS_GUKESH), _url(GUA_CHESS_1)], "Michał Walusza / FIDE", "Ván 9 kéo dài hơn 4 giờ đầy căng thẳng"),
            _slot("sentence", 2, [_url(GUA_CHESS_1), _url(GUA_CHESS_SINDAROV)], "FIDE", "Chia điểm sau 41 nước đi trong thế cạn giờ"),
            _slot("sentence", 3, [_url(GUA_CHESS_SINDAROV), _url(GUA_CHESS_GUKESH)], "YE Nisenbaum / FIDE", "Sindarov dẫn 5,5 - 3,5, chỉ cần thêm 2 điểm"),
        ],
    },
    {
        "id": 11,
        "group": "CỜ VUA THẾ GIỚI",
        "title": "Chấn động hậu trường: Chủ tịch FIDE Timur Turlov bị Mỹ kiện gian lận gần 4 tỷ USD giữa giải thế giới",
        "summary": (
            "Ngay giữa lúc ván 9 trận tranh ngôi vô địch cờ vua thế giới đang diễn ra, Chủ tịch Liên đoàn Cờ vua Thế giới FIDE Timur Turlov bất ngờ đối mặt cơn bão pháp lý tại Mỹ. "
            "Ủy ban Chứng khoán Mỹ SEC đã đệ đơn kiện dân sự tại New York đối với ông Turlov và tập đoàn Freedom Holding, nhà tài trợ chính cho trận chung kết trị giá 2,5 triệu USD. "
            "Cơ quan quản lý Mỹ cáo buộc doanh nghiệp này che giấu khoản nghĩa vụ gần 4 tỷ USD cổ phiếu nợ khách hàng, nhưng phía Freedom Holding bác bỏ hoàn toàn và khẳng định tài trợ cho giải đấu không bị ảnh hưởng."
        ),
        "source": "The Guardian",
        "news_source": "THE GUARDIAN",
        "credit": "Michał Walusza / FIDE",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(GUA_TURLOV_1), _url(GUA_TURLOV_2)], "FIDE", "Chủ tịch FIDE Timur Turlov bị SEC kiện gian lận"),
            _slot("sentence", 1, [_url(GUA_TURLOV_2), _url(GUA_TURLOV_1)], "YE Nisenbaum / FIDE", "Đơn kiện xuất hiện ngay giữa ván 9 tại Geneva"),
            _slot("sentence", 2, [_ddgs("US Securities and Exchange Commission building Washington"), _url(GUA_TURLOV_1)], "Getty Images / FIDE", "Cáo buộc liên quan khoản nghĩa vụ gần 4 tỷ USD"),
            _slot("sentence", 3, [_url(GUA_TURLOV_1), _url(GUA_TURLOV_2)], "FIDE", "Freedom Holding phủ nhận và cam kết duy trì tài trợ"),
        ],
    },
    {
        "id": 12,
        "group": "BƠI LỘI THẾ GIỚI",
        "title": "Bơi ngắn Thế giới Bắc Kinh ngày 4: Lani Pallister lập hat-trick HCV tự do nhưng lỡ kỷ lục thế giới",
        "summary": (
            "Ngày thi đấu thứ tư giải Bơi ngắn Thế giới 2026 tại Bắc Kinh, chứng kiến màn độc diễn ấn tượng của kình ngư Australia Lani Pallister trên đường đua 1500 mét tự do nữ. "
            "Cô cán đích đầu tiên với thành tích 15 phút 09 giây 27, lập kỷ lục mới của giải đấu và châu Đại Dương, đồng thời bỏ xa người giành huy chương bạc Simona Quadarella gần 10 giây. "
            "Kết quả này giúp Pallister hoàn tất cú hat-trick vàng các cự ly 400 mét, 800 mét và 1500 mét tự do, dù vẫn tiếc nuối vì chỉ kém kỷ lục thế giới của Katie Ledecky hơn một giây. "
            "Ở nội dung chung kết đáng chú ý khác, ngôi sao người Mỹ Kate Douglass giành huy chương vàng 200 mét ếch nữ với thông số 2 phút 13 giây 32."
        ),
        "source": "The Guardian / World Aquatics",
        "news_source": "THE GUARDIAN / WORLD AQUATICS",
        "credit": "Wang Zhao / AFP / Getty",
        "voice_preset": "secondary",
        "sentence_charts": {
            "2": {
                "kind": "hud_kpi_card",
                "badge": "HAT-TRICK VÀNG TẠI THỦY LẬP PHƯƠNG",
                "big_value": "15:09.27",
                "label": "Lani Pallister lập kỷ lục giải đấu 1500m tự do nữ",
                "sub": "Trọn bộ 3 HCV (400m • 800m • 1500m), chỉ kém KLTG của Ledecky 1,03 giây",
                "exit_fx": "fold_vertical",
            },
        },
        "slots": [
            _slot("title", 0, [_url(GUA_PALLISTER_1), _url(GUA_PALLISTER_2)], "Wang Zhao / AFP", "Lani Pallister lập hat-trick HCV bơi tự do tại Bắc Kinh"),
            _slot("sentence", 1, [_ddgs("Water Cube Beijing swimming pool competition"), _ddgs("swimming championships pool lanes")], "AFP / Getty", "Lani Pallister thi đấu chung kết 1500m tự do nữ"),
            _slot("sentence", 2, [_ddgs("Simona Quadarella swimming Italy freestyle"), _url(GUA_PALLISTER_1)], "Getty Images / AFP", "Thông số 15:09.27 bỏ xa đối thủ gần 10 giây"),
            _slot("sentence", 3, [_url(GUA_PALLISTER_2), _ddgs("Katie Ledecky swimming freestyle")], "AFP / Getty", "Tiếc nuối vì lỡ kỷ lục thế giới của Ledecky hơn 1 giây"),
            _slot("sentence", 4, [_ddgs("Kate Douglass USA swimming breaststroke"), _url(GUA_PALLISTER_1)], "Getty Images / AFP", "Kate Douglass giành HCV 200m ếch nữ"),
        ],
    },
    {
        "id": 13,
        "group": "SNOOKER THẾ GIỚI",
        "title": "Snooker UK Championship: Judd Trump loại Ronnie O'Sullivan 6-4, ba cơ thủ Trung Quốc vào bán kết",
        "summary": (
            "Loạt trận tứ kết giải Snooker UK Championship 2026 tại York vừa khép lại với nhiều diễn biến giàu cảm xúc, tâm điểm là thắng lợi 6-4 của Judd Trump trước huyền thoại Ronnie O'Sullivan. "
            "Dù tay cơ sắp bước sang tuổi 51 ghi được một cơ 125 điểm, Trump vẫn giữ sự lạnh lùng trong ván đấu thứ 10 căng thẳng để hẹn gặp Chang Bingyu, người vừa thắng trắng Mark Williams 6-0. "
            "Ở nhánh đấu còn lại, Wu Yize thắng Shaun Murphy 6-2 trong trận đấu mà Murphy ghi điểm đẹp vì tự nhận lỗi, còn Zhang Anda đánh bại Mark Allen 6-4. "
            "Kết quả này tạo nên cột mốc lịch sử lần đầu tiên có ba cơ thủ Trung Quốc góp mặt ở bán kết một giải Triple Crown."
        ),
        "source": "BBC Sport / Sky Sports / The Guardian",
        "news_source": "BBC SPORT / THE GUARDIAN",
        "credit": "Richard Walker / Shutterstock",
        "voice_preset": "primary",
        "sentence_charts": {
            "2": {
                "kind": "split_contrast",
                "kicker": "BÁN KẾT SNOOKER UK CHAMPIONSHIP 2026",
                "title": "Dấu ấn lịch sử với 3 cơ thủ Trung Quốc góp mặt",
                "subtitle": "York Barbican, Anh",
                "center_tag": "LỊCH SỬ",
                "left": {
                    "badge": "BÁN KẾT 1",
                    "title": "Judd Trump vs Chang Bingyu",
                    "value": "6–4 / 6–0",
                    "note": "Trump hạ O'Sullivan 6-4, còn Chang Bingyu thắng trắng Mark Williams 6-0.",
                },
                "right": {
                    "badge": "BÁN KẾT 2 (NỘI CHIẾN TQ)",
                    "title": "Wu Yize vs Zhang Anda",
                    "value": "6–2 / 6–4",
                    "note": "Wu Yize thắng Shaun Murphy, Zhang Anda vượt qua Mark Allen.",
                },
            },
        },
        "slots": [
            _slot("title", 0, [_url(GUA_TRUMP_1), _url(GUA_CHANG)], "Richard Walker / ProSports", "Judd Trump loại O'Sullivan và cột mốc của cơ thủ Trung Quốc"),
            _slot("sentence", 1, [_ddgs("Ronnie O'Sullivan snooker match action"), _ddgs("Ronnie O'Sullivan UK Championship snooker")], "Getty Images", "Judd Trump thắng Ronnie O'Sullivan 6-4"),
            _slot("sentence", 2, [_url(GUA_CHANG), _url(GUA_TRUMP_1)], "ProSports", "Chang Bingyu thắng trắng Mark Williams 6-0"),
            _slot("sentence", 3, [_url(GUA_ZHANG), _ddgs("Shaun Murphy Wu Yize snooker UK Championship")], "ProSports / Getty", "Lần đầu tiên có 3 cơ thủ Trung Quốc vào bán kết Triple Crown"),
        ],
    },
    {
        "id": 14,
        "group": "CÔNG THỨC 1",
        "title": "F1 GP Abu Dhabi: Lando Norris dẫn đầu buổi tập thứ Sáu trước Max Verstappen, Mercedes hụt hơi",
        "summary": (
            "Cuộc đua khép lại mùa giải Công thức 1 năm 2026 tại chặng Abu Dhabi Grand Prix khởi đầu đầy sôi động, khi tay đua Lando Norris của McLaren đạt thành tích nhanh nhất trong ngày chạy thử thứ Sáu. "
            "Norris thiết lập vòng chạy nhanh hơn đối thủ Max Verstappen của Red Bull đúng 0,141 giây, khẳng định sức nóng trong cuộc cạnh tranh trực tiếp vị trí thứ ba bảng đội đua trị giá khoảng 10 triệu USD. "
            "Trái ngược sự áp đảo một tuần trước tại Qatar, tay đua George Russell thừa nhận đội Mercedes đang kém nhóm dẫn đầu tới 0,592 giây và rất khó chen chân vào cuộc đua giành pole."
        ),
        "source": "BBC Sport / Sky Sports",
        "news_source": "BBC SPORT / SKY SPORTS",
        "credit": "BBC / AFP / Sky Sports",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(BBC_NORRIS), _url(GUA_VERSTAPPEN)], "BBC Sport / AFP", "Lando Norris nhanh hơn Max Verstappen tại Abu Dhabi"),
            _slot("sentence", 1, [_ddgs("Yas Marina Circuit Abu Dhabi Formula 1 night track"), _ddgs("McLaren Formula 1 garage Abu Dhabi")], "Getty Images", "Lando Norris dẫn đầu buổi tập thứ Sáu"),
            _slot("sentence", 2, [_url(GUA_VERSTAPPEN), _url(BBC_NORRIS)], "AFP / BBC Sport", "Cuộc chiến McLaren và Red Bull tranh hạng 3 đội đua"),
            _slot("sentence", 3, [_url(SKY_RUSSELL), _ddgs("Mercedes F1 car Abu Dhabi practice 2026")], "Sky Sports", "George Russell lo ngại Mercedes hụt hơi"),
        ],
    },
    {
        "id": 15,
        "group": "QUYỀN ANH THẾ GIỚI",
        "title": "Bê bối cắn đối thủ tại Zuffa Boxing 14: Cựu vương Charles Martin cắn ngực Sirenko giữa trận thua ở Riyadh",
        "summary": (
            "Sự kiện quyền anh Zuffa Boxing 14 diễn ra tại Riyadh tối 4 tháng 12, vừa chứng kiến hình ảnh phản cảm gây rúng động làng võ thuật thế giới. "
            "Trong trận đấu hạng nặng kéo dài 10 hiệp, cựu vô địch thế giới Charles Martin ở tuổi 40 đã có hành vi cắn vào ngực đối thủ người Ukraine Vladyslav Sirenko, dường như để trả đũa sau một pha húc đầu. "
            "Dù may mắn thoát án truất quyền thi đấu trực tiếp, Martin vẫn bị đánh ngã ở hiệp năm và thua điểm đồng thuận, trong khi ở trận tâm điểm, Aaron McKenna thắng tuyệt đối 120-108 để bảo vệ đai IBF hạng trung."
        ),
        "source": "BBC Sport / Sky Sports",
        "news_source": "BBC SPORT / SKY SPORTS",
        "credit": "Sky Sports / Zuffa Boxing",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(SKY_MARTIN_BITE), _url(SKY_MCKENNA)], "Sky Sports", "Bê bối cắn đối thủ tại Zuffa Boxing 14 ở Riyadh"),
            _slot("sentence", 1, [_ddgs("boxing ring arena Saudi Arabia lights"), _url(SKY_MASSEY)], "Sky Sports / Getty", "Sự cố tại sự kiện quyền anh ở Riyadh"),
            _slot("sentence", 2, [_url(SKY_SIRENKO), _url(SKY_MARTIN_BITE)], "Sky Sports", "Charles Martin cắn ngực Vladyslav Sirenko"),
            _slot("sentence", 3, [_url(SKY_MCKENNA), _ddgs("Aaron McKenna boxer IBF middleweight belt")], "Sky Sports", "Aaron McKenna bảo vệ đai IBF hạng trung với tỷ số 120-108"),
        ],
    },
    {
        "id": 16,
        "group": "GOLF THẾ GIỚI",
        "title": "Golf Hero World Challenge vòng 2: Tiger Woods cải thiện lên 75 gậy nhưng vẫn đứng cuối bảng",
        "summary": (
            "Khép lại vòng đấu thứ hai giải golf Hero World Challenge tại Bahamas rạng sáng 5 tháng 12, huyền thoại Tiger Woods ghi nhận bước tiến nhẹ với thành tích dương ba gậy, tức 75 gậy. "
            "Tuy đã cải thiện hai gậy so với vòng mở màn sau hơn hai năm vắng bóng, chủ nhân 15 danh hiệu major vẫn giậm chân ở vị trí cuối bảng trong nhóm 20 tay golf với tổng điểm dương tám. "
            "Trong khi Woods thừa nhận gặp khó ở những cú gạt bóng giữa gió lớn, tay golf số một thế giới Scottie Scheffler đã bứt lên độc chiếm ngôi đầu với tổng âm 10 gậy."
        ),
        "source": "BBC Sport / Sky Sports / The Guardian",
        "news_source": "BBC SPORT / SKY SPORTS",
        "credit": "BBC / Sky Sports / AP",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(BBC_TIGER_R2), _url(SKY_TIGER_R2)], "BBC / Sky Sports", "Tiger Woods cải thiện vòng 2 Hero World Challenge"),
            _slot("sentence", 1, [_url(BBC_TIGER_2), _ddgs("Tiger Woods golf swing tournament Bahamas")], "BBC / Getty", "Woods đánh 75 gậy ở vòng 2 tại Bahamas"),
            _slot("sentence", 2, [_url(SKY_TIGER_R2), _url(GUA_TIGER_R2)], "Sky Sports / AP", "Tổng điểm +8 vẫn xếp cuối nhóm 20 tay golf"),
            _slot("sentence", 3, [_ddgs("Scottie Scheffler Hero World Challenge Bahamas golf"), _url(BBC_TIGER_R2)], "Getty Images / BBC", "Scottie Scheffler dẫn đầu với -10 gậy"),
        ],
    },
    {
        "id": 17,
        "group": "BÓNG ĐÁ CHÂU PHI",
        "title": "Bóng đá châu Phi dậy sóng: Senegal gửi đơn khiếu nại chính thức sau khi Maroc thâu tóm giải thưởng CAF",
        "summary": (
            "Liên đoàn Bóng đá Senegal vừa gửi văn bản khiếu nại chính thức tới Liên đoàn Bóng đá châu Phi CAF, bày tỏ sự phẫn nộ về kết quả lễ trao giải thường niên diễn ra trong tuần này. "
            "Bất chấp việc Senegal vừa thắng kiện tại Tòa án Trọng tài Thể thao CAS và giữ danh hiệu vô địch AFCON đầu năm, Maroc lại thâu tóm toàn bộ các giải thưởng nam lớn nhất từ đội bóng đến cầu thủ và huấn luyện viên xuất sắc. "
            "Phía Senegal yêu cầu CAF giải trình minh bạch và kiểm toán toàn bộ quy trình bỏ phiếu, phản đối việc chốt hạn bình chọn vào ngày 20 tháng 11 ngay trước khi có phán quyết pháp lý."
        ),
        "source": "The Guardian",
        "news_source": "THE GUARDIAN",
        "credit": "Sodiq Adelakun / Reuters",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(GUA_CAF_SEN), _ddgs("Sadio Mane Senegal national football team AFCON")], "Reuters / Getty", "Senegal khiếu nại kết quả giải thưởng CAF"),
            _slot("sentence", 1, [_ddgs("Senegal national football team AFCON trophy"), _ddgs("Africa Cup of Nations football stadium")], "Getty Images", "Tranh cãi sau lễ trao giải Liên đoàn bóng đá châu Phi"),
            _slot("sentence", 2, [_ddgs("Achraf Hakimi Morocco football celebration"), _url(GUA_CAF_SEN)], "Getty Images / Reuters", "Maroc thâu tóm danh hiệu nam dù Senegal vô địch AFCON"),
            _slot("sentence", 3, [_url(GUA_CAF_SEN), _ddgs("Senegal national football team celebration AFCON")], "Reuters / Getty", "Senegal yêu cầu kiểm toán quy trình bỏ phiếu"),
        ],
    },

    # ═══════════════ CỤM 2: THỂ THAO VIỆT NAM & KHU VỰC (18–26) ═══════════════
    {
        "id": 18,
        "group": "V-LEAGUE 2026–2027",
        "title": "Vòng 10 V-League: Công an TP.HCM cầm hòa Thép Xanh Nam Định 1-1 ngày ra mắt HLV Phùng Thanh Phương",
        "summary": (
            "Tối 4 tháng 12 trên sân Bình Dương, câu lạc bộ Công an TP.HCM có màn trình diễn đầy khởi sắc trong ngày ra mắt huấn luyện viên tạm quyền Phùng Thanh Phương, khi cầm hòa đội đầu bảng Thép Xanh Nam Định 1-1. "
            "Ngay phút thứ hai, tiền vệ Nguyễn Phi Hoàng bứt tốc dứt điểm chéo góc đánh bại thủ môn Trần Nguyên Mạnh, đưa đội chủ nhà vươn lên dẫn trước. "
            "Chỉ 10 phút sau, hậu vệ Việt kiều Tyler James Thai băng vào đệm bóng cận thành gỡ hòa cho Nam Định từ đường căng ngang của Lâm Ti Phông. "
            "Chia điểm trận thứ hai liên tiếp, Nam Định giữ ngôi đầu với 21 điểm, nhưng chỉ còn hơn Sông Lam Nghệ An bốn điểm. "
            "Sau trận đấu, huấn luyện viên Vũ Hồng Việt nhận định Đình Bắc có nhiều cơ hội đoạt Quả bóng vàng Việt Nam 2026 hơn Nguyễn Xuân Son."
        ),
        "source": "Thanh Niên / Tuổi Trẻ / Dân Trí",
        "news_source": "THANH NIÊN / TUỔI TRẺ",
        "credit": "Khả Hòa / Anh Khoa",
        "voice_preset": "secondary",
        "sentence_charts": {
            "1": {
                "kind": "match_scoreboard",
                "league": "V-LEAGUE 2026–2027 • VÒNG 10",
                "title": "Công an TP.HCM chia điểm với đội đầu bảng Nam Định",
                "venue": "SÂN BÌNH DƯƠNG",
                "status": "HẾT GIỜ",
                "home": {"name": "Công an TP.HCM", "score": 1, "color": "#00E5FF", "note": "HLV Phùng Thanh Phương"},
                "away": {"name": "Thép Xanh Nam Định", "score": 1, "color": "#F8FAFC", "note": "Đầu bảng (21 điểm)"},
                "events": [
                    {"minute": "2'", "player": "Nguyễn Phi Hoàng", "team": "Công an TP.HCM"},
                    {"minute": "12'", "player": "Tyler James Thai", "team": "Nam Định"},
                    {"minute": "54'", "player": "Caputa Aldair (Xà ngang)", "team": "Công an TP.HCM"},
                ],
            },
        },
        "slots": [
            _slot("title", 0, [_url(TN_CA_1), _url(TN_CA_3)], "Khả Hòa", "Công an TP.HCM hòa Thép Xanh Nam Định 1-1"),
            _slot("sentence", 1, [_url(TN_CA_3), _url(DT_CA_4)], "Khả Hòa / Dân Trí", "HLV Phùng Thanh Phương ra mắt Công an TP.HCM"),
            _slot("sentence", 2, [_url(TN_CA_1), _url(DT_CA_4)], "Khả Hòa / Dân Trí", "Phi Hoàng mở tỷ số ngay phút thứ 2"),
            _slot("sentence", 3, [_url(TN_CA_2), _url(TN_CA_1)], "Khả Hòa", "Tyler James Thai gỡ hòa 1-1 cho Nam Định"),
            _slot("sentence", 4, [_url(TT_CA_HLV), _url(TN_CA_3)], "Anh Khoa / Khả Hòa", "Nam Định dẫn đầu 21 điểm, HLV Vũ Hồng Việt nói về QBV"),
        ],
    },
    {
        "id": 19,
        "group": "V-LEAGUE 2026–2027",
        "title": "HAGL tiếp câu lạc bộ Đồng Nai chiều nay 05/12: Ngày Công Phượng trở lại phố núi Pleiku",
        "summary": (
            "Lúc 17 giờ chiều nay 5 tháng 12, sân vận động Pleiku trở thành tâm điểm chú ý của vòng 10 V-League, khi Hoàng Anh Gia Lai tiếp đón đội cuối bảng Đồng Nai đang có bốn điểm. "
            "Mọi ánh nhìn đều hướng về tiền đạo Nguyễn Công Phượng trong ngày anh trở lại mái nhà xưa, nơi từng gắn liền với thế hệ vàng khóa một và biết bao kỷ niệm của người hâm mộ phố núi. "
            "Dẫu nhận được tình cảm nồng hậu ngày tái ngộ, chân sút xứ Nghệ vẫn đối mặt thực tế khắc nghiệt ở tuổi ngoài 30, khi phong độ thi đấu bị gián đoạn kéo dài sau chấn thương dây chằng chéo trước."
        ),
        "source": "Thanh Niên",
        "news_source": "THANH NIÊN",
        "credit": "CLB TP / Minh Trần",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(TN_CP_1), _ddgs("Nguyễn Công Phượng V-League Pleiku HAGL")], "CLB TP / Tuổi Trẻ", "Công Phượng trở lại sân Pleiku cùng CLB Đồng Nai"),
            _slot("sentence", 1, [_ddgs("Sân vận động Pleiku HAGL V-League"), _url(TN_CP_1)], "VPF / CLB TP", "HAGL tiếp đón đội cuối bảng Đồng Nai lúc 17h hôm nay"),
            _slot("sentence", 2, [_url(TN_CP_1), _ddgs("Nguyễn Công Phượng HAGL khóa 1")], "CLB TP / VnExpress", "Ngày hội ngộ giàu cảm xúc tại mái nhà xưa Pleiku"),
            _slot("sentence", 3, [_ddgs("Công Phượng thi đấu bóng đá Việt Nam 2026"), _url(TN_CP_1)], "Thanh Niên / CLB TP", "Nỗ lực tìm lại phong độ sau chấn thương dây chằng"),
        ],
    },
    {
        "id": 20,
        "group": "BÓNG ĐÁ VIỆT NAM",
        "title": "Báo động bóng đá Việt Nam: Nguy cơ vắng mặt ở AFC Champions League Elite 2 mùa liên tiếp",
        "summary": (
            "Bóng đá cấp câu lạc bộ Việt Nam đang đối diện hồi chuông báo động đỏ trên bảng xếp hạng của Liên đoàn Bóng đá châu Á AFC. "
            "Với tổng điểm 39,075 và đứng hạng 15 châu Á, xếp ngay sau Singapore có 39,088 điểm, V-League đã chắc chắn mất suất dự AFC Champions League Elite ở mùa giải 2027-2028. "
            "Do Thể Công Viettel đã dừng bước tại Cúp C2 châu Á, toàn bộ hy vọng giành lại tấm vé cho mùa 2028-2029 đang dồn cả lên vai câu lạc bộ Công an Hà Nội. "
            "Đại diện thủ đô buộc phải toàn thắng cả hai lượt cuối vòng bảng, khởi đầu bằng trận gặp đối thủ Trung Quốc Bắc Kinh."
        ),
        "source": "Tuổi Trẻ / Thanh Niên",
        "news_source": "TUỔI TRẺ / THANH NIÊN",
        "credit": "Minh Đỗ",
        "voice_preset": "secondary",
        "sentence_charts": {
            "2": {
                "kind": "split_contrast",
                "kicker": "BẢNG XẾP HẠNG CẤP CLB CHÂU Á (AFC)",
                "title": "Việt Nam tạm xếp sau Singapore trên cuộc đua suất ACLE",
                "subtitle": "Cập nhật đầu tháng 12/2026",
                "center_tag": "0,013 Đ",
                "left": {
                    "badge": "HẠNG 14 CHÂU Á",
                    "title": "Singapore",
                    "value": "39,088 ĐIỂM",
                    "note": "Đang nắm giữ suất dự AFC Champions League Elite mùa 2027–2028.",
                },
                "right": {
                    "badge": "HẠNG 15 CHÂU Á",
                    "title": "Việt Nam",
                    "value": "39,075 ĐIỂM",
                    "note": "CAHN cần thắng cả 2 lượt cuối để nuôi hy vọng cho mùa 2028–2029.",
                },
            },
        },
        "slots": [
            _slot("title", 0, [_url(TT_ACLE_1), _url(TT_ACLE_2)], "Minh Đỗ", "Bóng đá Việt Nam nguy cơ vắng ACLE 2 mùa liên tiếp"),
            _slot("sentence", 1, [_url(TT_ACLE_QV), _ddgs("AFC Champions League Elite football match")], "Minh Đỗ / AFC", "Cảnh báo thứ hạng cấp câu lạc bộ trên bảng AFC"),
            _slot("sentence", 2, [_url(TT_ACLE_2), _url(TT_ACLE_1)], "Minh Đỗ", "Việt Nam tạm xếp sau Singapore với khoảng cách sít sao"),
            _slot("sentence", 3, [_ddgs("CLB Công an Hà Nội Quang Hải thi đấu"), _url(TT_ACLE_QV)], "CAHN / Minh Đỗ", "Trọng trách đè nặng lên CLB Công an Hà Nội ở 2 trận cuối"),
        ],
    },
    {
        "id": 21,
        "group": "ĐỘI TUYỂN VIỆT NAM",
        "title": "Báo Hàn Quốc tiết lộ bước ngoặt hợp đồng của HLV Kim Sang Sik tại đội tuyển Việt Nam",
        "summary": (
            "Truyền thông Hàn Quốc vừa hé lộ những thông tin đáng chú ý, xung quanh tương lai của huấn luyện viên Kim Sang Sik trước thời điểm hợp đồng đáo hạn vào tháng 2 năm 2027. "
            "Theo tờ Aju News, Liên đoàn Bóng đá Việt Nam và chiến lược gia sinh năm 1976 vẫn chưa chốt được thỏa thuận mới, do tác động từ việc Asian Cup 2027 dời lịch gần một năm và mục tiêu hướng tới World Cup 2030. "
            "Đáng chú ý, bên cạnh phương án gia hạn thêm một năm đến hết Asian Cup 2027, xuất hiện đề xuất để ông Kim thôi kiêm nhiệm đội U23 Việt Nam để tập trung toàn lực cho đội tuyển quốc gia."
        ),
        "source": "Dân Trí / Aju News",
        "news_source": "DÂN TRÍ / AJU NEWS",
        "credit": "VFF",
        "voice_preset": "primary",
        "sentence_charts": {
            "3": {
                "kind": "hud_kpi_card",
                "badge": "ĐỊNH HƯỚNG HỢP ĐỒNG HLV KIM SANG SIK",
                "big_value": "THÁNG 2/2027",
                "label": "Thời điểm đáo hạn hợp đồng hiện tại với VFF",
                "sub": "Đề xuất gia hạn 1 năm tới hết Asian Cup 2027 & tách riêng vai trò U23",
                "exit_fx": "collapse_down",
            },
        },
        "slots": [
            _slot("title", 0, [_url(DT_KIM_1), _url(DT_KIM_2)], "VFF", "Truyền thông Hàn Quốc tiết lộ tương lai HLV Kim Sang Sik"),
            _slot("sentence", 1, [_url(DT_KIM_3), _ddgs("HLV Kim Sang Sik đội tuyển Việt Nam VFF")], "VFF", "Hợp đồng của HLV Kim Sang Sik hết hạn tháng 2/2027"),
            _slot("sentence", 2, [_url(DT_KIM_2), _url(DT_KIM_1)], "VFF", "Ảnh hưởng từ lịch Asian Cup 2027 và mục tiêu World Cup 2030"),
            _slot("sentence", 3, [_ddgs("Đội tuyển Việt Nam tập luyện sân Mỹ Đình VFF"), _url(DT_KIM_3)], "VFF", "Cân nhắc phương án thôi kiêm nhiệm đội U23 Việt Nam"),
        ],
    },
    {
        "id": 22,
        "group": "ĐẠI HỘI TOÀN QUỐC 2026",
        "title": "Đại hội Thể thao toàn quốc 2026: Đoàn TP.HCM chạm mốc 161 HCV, bỏ xa Hà Nội tới 32 HCV",
        "summary": (
            "Cuộc đua huy chương tại Đại hội Thể thao toàn quốc lần thứ 10 năm 2026, đang chứng kiến sự bứt phá mạnh mẽ của đoàn chủ nhà TP.HCM trên bảng tổng sắp. "
            "Tính đến 21 giờ ngày 4 tháng 12, đoàn TP.HCM vững vàng dẫn đầu với 161 huy chương vàng, 121 huy chương bạc và 165 huy chương đồng, nâng tổng số lên 447 huy chương. "
            "Đứng thứ hai là đoàn Hà Nội với 129 huy chương vàng, kém ngôi đầu 32 tấm vàng, trong khi Quân Đội xếp thứ ba với 65 huy chương vàng còn Công an Nhân dân và Hải Phòng cùng đạt 46 huy chương vàng."
        ),
        "source": "Tuổi Trẻ",
        "news_source": "TUỔI TRẺ",
        "credit": "Tuổi Trẻ",
        "voice_preset": "secondary",
        "sentence_charts": {
            "2": {
                "kind": "stat_bars",
                "kicker": "BẢNG TỔNG SẮP HUY CHƯƠNG (21H NGÀY 04/12)",
                "title": "Top 5 đoàn dẫn đầu Đại hội Thể thao toàn quốc 2026",
                "unit": "Đơn vị: Huy chương Vàng (HCV)",
                "items": [
                    {"label": "1. TP.HCM", "value": 161, "display": "161 HCV (447 HC)", "highlight": True},
                    {"label": "2. Hà Nội", "value": 129, "display": "129 HCV (339 HC)", "color": "linear-gradient(90deg, #F59E0B, #FBBF24)"},
                    {"label": "3. Quân Đội", "value": 65, "display": "65 HCV (225 HC)", "color": "linear-gradient(90deg, #38BDF8, #06B6D4)"},
                    {"label": "4. Công an Nhân dân", "value": 46, "display": "46 HCV", "color": "linear-gradient(90deg, #22C55E, #16A34A)"},
                    {"label": "5. Hải Phòng", "value": 46, "display": "46 HCV", "color": "linear-gradient(90deg, #64748B, #94A3B8)"},
                ],
            },
        },
        "slots": [
            _slot("title", 0, [_url(TT_DH_1), _url(TT_DH_CHESS)], "Tuổi Trẻ / Tuấn Long", "Bảng tổng sắp Đại hội Thể thao toàn quốc ngày 4/12"),
            _slot("sentence", 1, [_url(TT_DH_CHESS), _url(TT_DH_1)], "Tuấn Long / Tuổi Trẻ", "Đoàn TP.HCM tăng tốc trên bảng tổng sắp huy chương"),
            _slot("sentence", 2, [_url(TT_DH_1), _ddgs("Đại hội Thể thao toàn quốc 2026 TP HCM")], "Tuổi Trẻ", "TP.HCM chạm mốc 161 HCV và 447 huy chương"),
            _slot("sentence", 3, [_url(TT_DH_CHESS), _ddgs("Vận động viên Hà Nội thi đấu Đại hội Thể thao toàn quốc")], "Tuấn Long / Tuổi Trẻ", "Hà Nội xếp nhì 129 HCV, Quân Đội đạt 65 HCV"),
        ],
    },
    {
        "id": 23,
        "group": "BÓNG ĐÁ ĐẠI HỘI 2026",
        "title": "Bóng đá nam Đại hội 2026: U21 Công an Nhân dân đối đầu U21 Quân Đội ở chung kết",
        "summary": (
            "Hai lượt trận bán kết môn bóng đá nam Đại hội Thể thao toàn quốc 2026 tối 4 tháng 12, đã khép lại với chiến thắng thuyết phục của U21 Công an Nhân dân và U21 Quân Đội. "
            "Dù thiếu vắng huấn luyện viên Phùng Thanh Phương do bận cầm quân ở V-League, đội bóng ngành công an vẫn bùng nổ trong hiệp hai để thắng đậm U21 Hà Nội 3-0 nhờ các bàn thắng của Mạnh Hùng, Hoàng Sơn và Văn Tú. "
            "Ở trận bán kết còn lại, U21 Quân Đội đánh bại đương kim vô địch Nghệ An 2-1, bằng hai pha lập công chớp nhoáng trong 18 phút đầu của Nguyễn Minh Kỳ và tuyển thủ U23 Nguyễn Công Phương, tạo nên màn chung kết trong mơ."
        ),
        "source": "Tuổi Trẻ",
        "news_source": "TUỔI TRẺ",
        "credit": "TCVT / CAHCMFC",
        "voice_preset": "primary",
        "sentence_charts": {
            "2": {
                "kind": "split_contrast",
                "kicker": "BÁN KẾT BÓNG ĐÁ NAM ĐẠI HỘI TOÀN QUỐC 2026",
                "title": "Xác định hai đội vào chung kết tranh huy chương vàng",
                "subtitle": "Thi đấu tối 04/12/2026",
                "center_tag": "CHUNG KẾT",
                "left": {
                    "badge": "BÁN KẾT 1",
                    "title": "U21 Công an Nhân dân 3–0 U21 Hà Nội",
                    "value": "HIỆP 2 BÙNG NỔ",
                    "note": "Nguyễn Sỹ Mạnh Hùng (65'), Bùi Hoàng Sơn và Phùng Văn Tú lập công.",
                },
                "right": {
                    "badge": "BÁN KẾT 2",
                    "title": "U21 Quân Đội 2–1 U21 Nghệ An",
                    "value": "THẮNG ĐKVĐ",
                    "note": "Nguyễn Minh Kỳ và tuyển thủ U23 Nguyễn Công Phương ghi bàn trong 18 phút đầu.",
                },
            },
        },
        "slots": [
            _slot("title", 0, [_url(TT_U21_CAND), _url(TT_U21_QD)], "CAHCMFC / TCVT", "U21 Công an Nhân dân gặp U21 Quân Đội ở chung kết"),
            _slot("sentence", 1, [_ddgs("Nguyễn Công Phương Thể Công Viettel U21 Quân Đội"), _url(TT_U21_QD)], "TCVT", "Hai trận bán kết bóng đá nam Đại hội 2026"),
            _slot("sentence", 2, [_url(TT_U21_CAND), _ddgs("Đinh Quang Kiệt U23 Việt Nam bóng đá")], "CAHCMFC", "U21 Công an Nhân dân thắng U21 Hà Nội 3-0"),
            _slot("sentence", 3, [_url(TT_U21_QD), _ddgs("Nguyễn Công Phương U23 Việt Nam")], "TCVT", "U21 Quân Đội hạ đương kim vô địch Nghệ An 2-1"),
        ],
    },
    {
        "id": 24,
        "group": "BÓNG CHUYỀN ĐẠI HỘI 2026",
        "title": "Bóng chuyền nữ Đại hội 2026: Thanh Thúy tỏa sáng nhưng Tây Ninh thua ngược Hà Nội 1-3",
        "summary": (
            "Nhà thi đấu Rạch Miễu chiều 4 tháng 12, chứng kiến trận cầu tâm điểm bảng D môn bóng chuyền nữ Đại hội Thể thao toàn quốc 2026 giữa Tây Ninh và Hà Nội. "
            "Ngôi sao Trần Thị Thanh Thúy thi đấu bùng nổ, giúp Tây Ninh thắng áp đảo 25-17 trong ván đầu tiên trước sự cổ vũ cuồng nhiệt của khán giả. "
            "Tuy nhiên, sự điều chỉnh kịp thời của huấn luyện viên Nguyễn Tuấn Kiệt giúp các cô gái Hà Nội như Bùi Hồng Nhung, Ánh Thảo và Yến Nhi chơi thăng hoa. "
            "Đội bóng thủ đô lội ngược dòng thắng liền ba ván 25-23, 25-18 và 27-25, qua đó vươn lên chiếm ngôi nhất bảng với bảy điểm."
        ),
        "source": "Thanh Niên / Tuổi Trẻ / Dân Trí",
        "news_source": "THANH NIÊN / TUỔI TRẺ",
        "credit": "Hà Phương / Đức Khuê",
        "voice_preset": "secondary",
        "sentence_charts": {
            "3": {
                "kind": "match_scoreboard",
                "league": "BÓNG CHUYỀN NỮ • ĐẠI HỘI TOÀN QUỐC 2026",
                "title": "Hà Nội ngược dòng đánh bại Tây Ninh của Thanh Thúy",
                "venue": "NHÀ THI ĐẤU RẠCH MIỄU",
                "status": "HÀ NỘI NHẤT BẢNG D",
                "home": {"name": "Nữ Tây Ninh", "score": 1, "color": "#F59E0B", "note": "5 điểm (Hạng nhì)"},
                "away": {"name": "Nữ Hà Nội", "score": 3, "color": "#00E5FF", "note": "7 điểm (Nhất bảng)"},
                "events": [
                    {"minute": "Set 1", "player": "25–17", "team": "Thanh Thúy dẫn dắt Tây Ninh"},
                    {"minute": "Set 2–3", "player": "23–25 và 18–25", "team": "Hà Nội đảo chiều"},
                    {"minute": "Set 4", "player": "25–27", "team": "Hà Nội thắng chung cuộc"},
                ],
            },
        },
        "slots": [
            _slot("title", 0, [_url(TN_BC_1), _url(TN_BC_3)], "Hà Phương", "Thanh Thúy và đội Tây Ninh thua ngược Hà Nội 1-3"),
            _slot("sentence", 1, [_url(TN_BC_2), _url(TT_BC_4)], "Hà Phương / Đức Khuê", "Trận cầu tâm điểm bảng D tại nhà thi đấu Rạch Miễu"),
            _slot("sentence", 2, [_url(TN_BC_1), _url(TN_BC_2)], "Hà Phương", "Thanh Thúy giúp Tây Ninh thắng 25-17 ở set 1"),
            _slot("sentence", 3, [_url(TN_BC_3), _url(TT_BC_4)], "Hà Phương / Đức Khuê", "HLV Nguyễn Tuấn Kiệt và nữ Hà Nội ngược dòng thắng 3-1"),
        ],
    },
    {
        "id": 25,
        "group": "XE ĐẠP ĐẠI HỘI 2026",
        "title": "Kỳ tích vùng cao tại Đại hội: Hai cua rơ 20 tuổi người Lào Cai giành 3 HCV xe đạp địa hình",
        "summary": (
            "Đường đua xe đạp địa hình tại xã Dầu Tiếng, TP.HCM trong ngày 4 tháng 12 vừa ghi dấu câu chuyện truyền cảm hứng mạnh mẽ từ hai vận động viên trẻ tuổi 20 của đoàn Lào Cai. "
            "Cô gái người Dao Bàn Thị Vang xuất sắc lập cú đúp huy chương vàng, ở hai nội dung băng đồng Olympic cá nhân và băng đồng tính giờ cá nhân nữ, vượt qua nhiều đàn chị tên tuổi như Đinh Thị Như Quỳnh hay Cà Thị Thơm. "
            "Ở nội dung băng đồng Olympic nam, chàng trai người Hà Nhì Ly Đơ Xe cũng tạo bất ngờ lớn, khi đánh bại hàng loạt tay đua mạnh để mang về thêm một tấm huy chương vàng, giúp đoàn Lào Cai vươn lên hạng 27 toàn đoàn."
        ),
        "source": "Thanh Niên",
        "news_source": "THANH NIÊN",
        "credit": "VCF",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(TN_CUARO_1), _ddgs("xe đạp địa hình băng đồng Đại hội Thể thao toàn quốc")], "VCF", "Hai cua rơ 20 tuổi Lào Cai giành 3 HCV"),
            _slot("sentence", 1, [_ddgs("mountain bike cross country race forest competition"), _ddgs("UCI mountain bike XCO race action")], "VCF / Getty", "Đường đua xe đạp địa hình tại Dầu Tiếng"),
            _slot("sentence", 2, [_url(TN_CUARO_1), _ddgs("female mountain biker racing cross country")], "VCF", "Bàn Thị Vang lập cú đúp HCV xe đạp địa hình nữ"),
            _slot("sentence", 3, [_ddgs("male mountain biker cross country racing dirt trail"), _url(TN_CUARO_1)], "VCF", "Ly Đơ Xe đoạt HCV băng đồng Olympic nam"),
        ],
    },
    {
        "id": 26,
        "group": "PICKLEBALL ĐẠI HỘI 2026",
        "title": "Môn Pickleball lần đầu tiên chính thức khởi tranh tại Đại hội Thể thao toàn quốc 2026",
        "summary": (
            "Từ sáng nay 5 tháng 12 đến ngày 9 tháng 12, môn pickleball chính thức đi vào lịch sử khi lần đầu tiên tranh tài tại Đại hội Thể thao toàn quốc ở cụm sân The Global City, TP.HCM. "
            "Sự kiện quy tụ gần 100 tay vợt từ 11 đoàn, tranh năm bộ huy chương gồm đơn nam, đơn nữ, đôi nam, đôi nữ và đôi nam nữ dưới sự điều hành của 32 trọng tài quốc gia. "
            "Tâm điểm thu hút giới chuyên môn là màn tái hợp của Lý Hoàng Nam và Trịnh Linh Giang trong màu áo đoàn Công an Nhân dân, đối đầu dàn sao chủ nhà TP.HCM với mũi nhọn Phúc Huỳnh."
        ),
        "source": "Tuổi Trẻ",
        "news_source": "TUỔI TRẺ",
        "credit": "FBNV",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(TT_PICKLE_1), _ddgs("Lý Hoàng Nam Trịnh Linh Giang pickleball")], "FBNV", "Môn Pickleball lần đầu khởi tranh tại Đại hội toàn quốc"),
            _slot("sentence", 1, [_ddgs("pickleball tournament court players action"), _url(TT_PICKLE_1)], "FBNV", "Pickleball thi đấu tại cụm sân The Global City từ 5 đến 9/12"),
            _slot("sentence", 2, [_ddgs("pickleball doubles match paddle ball"), _url(TT_PICKLE_1)], "FBNV", "Gần 100 tay vợt của 11 đoàn tranh 5 bộ huy chương"),
            _slot("sentence", 3, [_url(TT_PICKLE_1), _ddgs("Lý Hoàng Nam pickleball Vietnam")], "FBNV", "Lý Hoàng Nam và Trịnh Linh Giang tái hợp trong màu áo CAND"),
        ],
    },

    # ═══════════════ MỤC 27: CÁC TIN THỂ THAO KHÁC (100% GIỌNG NỮ NGỌC HUYỀN) ═══════════════
    {
        "id": 27,
        "group": "CÁC TIN THỂ THAO KHÁC",
        "title": "Điểm nhanh các tin thể thao đáng chú ý khác",
        "summary": (
            "Tại giải vô địch quốc gia Pháp Ligue 1 rạng sáng nay, Paris Saint-Germain thắng nhẹ Toulouse 2-0 nhờ bàn thắng của Ferran Torres, nối dài mạch 10 trận thắng liên tiếp để vững ngôi đầu bảng. "
            "Còn tại La Liga, Deportivo Alavés thoát thua kịch tính trước Espanyol với tỷ số 2-2 nhờ quả phạt đền ở phút bù giờ của Toni Martínez. "
            "Ở hậu trường Ngoại hạng Anh, cựu danh thủ Wayne Rooney đang bị cách ly không điện thoại gần một tháng tại Australia để quay truyền hình thực tế, nên hoàn toàn chưa hay biết biến cố tại Old Trafford. "
            "Tại Tây Ban Nha, ban lãnh đạo Atlético Madrid tỏ ra bất bình khi huấn luyện viên Diego Simeone công khai ước có Lamine Yamal, trong khi Neymar lần đầu tiết lộ trên truyền hình về rạn nứt với Kylian Mbappé kể từ khi Lionel Messi đến PSG. "
            "Trên đường đua xe đạp quốc tế, nhà vô địch Olympic người Anh Elinor Barker thông báo giải nghệ ở tuổi 32 vì di chứng chấn thương sau tai nạn tập luyện. "
            "Tại Australia, cảnh sát nghi ngờ ba chiếc cúp Melbourne Cup trị giá ba triệu USD, của huyền thoại Makybe Diva đã bị nấu chảy thành thỏi vàng sau vụ trộm. "
            "Ở thể thao Mỹ, giải bóng bầu dục NFL và Hiệp hội Cầu thủ, vừa mở cuộc điều tra độc lập đối với đội Philadelphia Eagles về cách xử lý ca chẩn đoán cục máu đông của ngôi sao Jalen Hurts. "
            "Cùng lúc, Tổng thống Mỹ Donald Trump tuyên bố sẵn sàng can thiệp vào cuộc đình công của giải bóng chày nhà nghề MLB nếu cần thiết. "
            "Trên đường đua Công thức 1, lãnh đội Ferrari là Fred Vasseur khẳng định sẽ không sao chép nguyên văn đề xuất chiến thuật nội bộ của Lewis Hamilton. "
            "Ở môn quần vợt, tay vợt Nick Kyrgios ấn định ngày tái xuất sau án cấm doping tại Melbourne vào 12 tháng 12. "
            "Ngoài ra, truyền thông Thụy Điển đưa tin năm thanh niên sắp hầu tòa sau vụ ẩu đả chết người bắt nguồn từ tranh cãi Ronaldo hay Messi giỏi hơn. "
            "Còn báo chí Brazil nhắc lại bê bối Thái Lan gặp Indonesia tại Tiger Cup 1998, khi chỉ trích màn câu giờ của Gremio và Mirassol. "
            "Chuyển sang thể thao Việt Nam, bảy cơ thủ carom ba băng gồm Bao Phương Vinh, Chiêm Hồng Thái, Trần Thanh Lực và Trần Quyết Chiến đã sẵn sàng dự World Cup billiards tại Ai Cập từ ngày 6 đến 12 tháng 12. "
            "Kỳ thủ cờ tướng số một Việt Nam Lại Lý Huynh cũng đón tin vui khi siêu giải Cúp Xuân Khâu Đại Diệp với quỹ thưởng 4,6 tỷ đồng chuẩn bị tái khởi động trong tháng 12. "
            "Tại Hà Nội sáng 4 tháng 12, anh Nguyễn Ngọc Khánh 39 tuổi trở thành người Việt Nam đầu tiên hoàn thành thử thách bơi bướm liên tục 15,04 ki lô mét trên sông Hồng trong 4 giờ 21 phút 21 giây. "
            "Khép lại bản tin, bình luận viên Nguyễn Bá Phú chính thức nhậm chức Giám đốc điều hành câu lạc bộ Ninh Bình. "
            "Trong khi đó, giải thế giới PUBG PC tại Istanbul đang lép vế hoàn toàn trước PUBG Mobile về lượng người xem, sau làn sóng tẩy chay liên quan vụ Himass và Tanvuu."
        ),
        "source": "Thanh Niên / Tuổi Trẻ / VnExpress / The Guardian / Sky Sports",
        "news_source": "THANH NIÊN / TUỔI TRẺ / GUARDIAN",
        "credit": "AFP / Reuters / Sky Sports / Tuổi Trẻ",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(VNE_ROONEY), _url(TN_BPV)], "ITV1 / Thanh Niên", "Điểm nhanh tin thể thao đáng chú ý khác"),
            _slot("sentence", 1, [_ddgs("Ferran Torres PSG Toulouse Ligue 1 2026"), _ddgs("Paris Saint Germain football match celebration")], "Getty Images", "PSG thắng Toulouse 2-0 đạt 10 trận thắng liên tiếp"),
            _slot("sentence", 2, [_ddgs("Deportivo Alaves Espanyol match action football"), _ddgs("La Liga football stadium Spain")], "Getty Images", "Alaves hòa kịch tính Espanyol 2-2"),
            _slot("sentence", 3, [_url(VNE_ROONEY), _ddgs("Wayne Rooney I'm A Celebrity Australia")], "ITV1", "Wayne Rooney cách ly không hay biết biến cố tại Man Utd"),
            _slot("sentence", 4, [_url(VNE_ATLETICO), _url(VNE_NEYMAR)], "AFP / Reuters", "Simeone khen Yamal và Neymar tiết lộ mâu thuẫn Mbappe"),
            _slot("sentence", 5, [_ddgs("Elinor Barker Olympic cycling Great Britain gold medal"), _ddgs("Elinor Barker track cycling")], "Getty Images", "Elinor Barker giải nghệ ở tuổi 32 sau tai nạn"),
            _slot("sentence", 6, [_url(GUA_MELB_CUP), _ddgs("Makybe Diva Melbourne Cup horse racing")], "Getty Images", "Ba chiếc cúp Melbourne Cup bị nghi nấu chảy thành vàng"),
            _slot("sentence", 7, [_url(SKY_HURTS), _ddgs("Jalen Hurts Philadelphia Eagles NFL")], "Sky Sports", "NFL điều tra vụ xử lý chấn thương của Jalen Hurts"),
            _slot("sentence", 8, [_url(GUA_TRUMP_MLB), _ddgs("Major League Baseball stadium USA")], "Shutterstock / Getty", "Donald Trump sẵn sàng can thiệp vào tranh chấp MLB"),
            _slot("sentence", 9, [_url(SKY_VASSEUR), _ddgs("Lewis Hamilton Ferrari F1 2026")], "Sky Sports", "Fred Vasseur nói về đề xuất của Lewis Hamilton"),
            _slot("sentence", 10, [_url(BBC_KYRGIOS), _ddgs("Nick Kyrgios tennis player Melbourne")], "BBC Sport", "Nick Kyrgios ấn định ngày tái xuất sau án doping"),
            _slot("sentence", 11, [_ddgs("Cristiano Ronaldo Lionel Messi World Cup football"), _url(TT_BRAZIL_G)], "AP / Globo", "Án mạng tại Thụy Điển liên quan tranh cãi Ronaldo Messi"),
            _slot("sentence", 12, [_url(TT_BRAZIL_G), _ddgs("Gremio Mirassol Brazil football match")], "Globo", "Tranh cãi câu giờ tại Brazil nhắc lại Tiger Cup 1998"),
            _slot("sentence", 13, [_url(TN_BPV), _ddgs("Trần Quyết Chiến billiards carom 3 cushion")], "Thanh Niên", "7 cơ thủ Việt Nam dự World Cup billiards Ai Cập"),
            _slot("sentence", 14, [_url(TT_LLH), _ddgs("Lại Lý Huynh cờ tướng Việt Nam")], "YCWB / Tuổi Trẻ", "Lại Lý Huynh đón tin vui Cúp Xuân Khâu Đại Diệp 4,6 tỷ"),
            _slot("sentence", 15, [_url(TT_BOI_SH), _ddgs("bơi sông Hồng Hà Nội vận động viên")], "NVCC / Tuổi Trẻ", "Nguyễn Ngọc Khánh bơi bướm 15,04 km trên sông Hồng"),
            _slot("sentence", 16, [_url(TN_BAPHU), _ddgs("CLB Ninh Bình V-League bóng đá")], "CLB Ninh Bình", "BLV Bá Phú làm CEO CLB Ninh Bình"),
            _slot("sentence", 17, [_url(TT_PUBG_COVER), _ddgs("PUBG Mobile Global Championship esports Istanbul")], "Tuổi Trẻ", "PUBG lép vế trước PUBG Mobile sau vụ Himass Tanvuu"),
        ],
    },
]
