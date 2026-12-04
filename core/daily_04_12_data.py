# -*- coding: utf-8 -*-
"""
daily_04_12_data.py — Dữ liệu kịch bản & kế hoạch hình ảnh bản tin 16:9 ngày 04.12.2026
Tuân thủ quy chuẩn:
  - Mở đầu (00): Hiển thị Fast-Cut Drumroll & 4 Cột Màn Trập (intro_mode='shutter_trailer', ngày chẵn)
    & Thoại Open-Loop Hook (22–28s, Zero-Spoiler)
  - 24 bản tin chính độc lập (01–24): Thế giới & Tin nóng trước (01–16) -> Việt Nam & Khu vực sau (17–24),
    1 sự kiện / 1 vấn đề = 1 tin (Anti-Bundling), luân phiên Nam/Nữ
  - Mục 25 (CÁC TIN THỂ THAO KHÁC): 100% Giọng Nữ Ngọc Huyền điểm nhanh các tin bên lề đáng chú ý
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


# ── URL ảnh báo chí sạch HD 03.12 – 04.12.2026 (Việt Nam & Thế giới) ──

# Tin 02 & 03: Man Utd & Opta & Pochettino - Bruno Fernandes
DT_MU_OPTA_1 = "https://cdnphoto.dantri.com.vn/vtj-7fuM3EUTAsdRBIeey50MxnQ=/thumb_w/1020/2026/12/03/2026-27-match-manchester-united-1126113043-1796295321523.jpg"
DT_MU_OPTA_2 = "https://cdnphoto.dantri.com.vn/WPyYO5UMuc4XD9cDQ4r5bsMGyY0=/zoom/1200_630/2026/12/03/2026-27-match-manchester-united-1126113043-cropped-1796295340821.jpg"
DT_ARS_OPTA = "https://cdnphoto.dantri.com.vn/OJlv1BAPREnd8wjtA5t-NneHDsE=/thumb_w/1020/2026/12/03/martin-odegaard-arsenal-lifts-premier-1083679651a5d3e3-1796295668413.jpg"
TT_POCH_BRUNO = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/3/pochettino-bruno-fernandes-1-17962918918791547478233-47-0-583-1024-crop-17962919131291758782598.jpg"
TN_WILCOX = "https://images2.thanhnien.vn/528068263637045248/2026/12/3/21a1-1796310194802849941486.jpg"
VNE_MU_DEF = "https://i1-thethao.vnecdn.net/2026/12/03/Dalot-De-Ligt-1796295035-9292-1796295175.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=hwh1SsoJjVCHgKejPh5BfA"

# Tin 05: Tottenham 1-1 Fulham
SKY_SPURS_1 = "https://e0.365dm.com/26/12/1600x900/skysports-lucas-bergvall-tottenham_7423730.jpg?20261203212320&outputformat=webp"

# Tin 06: Trọng tài nhận sai Man City - Arsenal & Liverpool - Sunderland
VNE_VAR_GYOK_1 = "https://i1-thethao.vnecdn.net/2026/12/03/gyokeres-jpg-1796299457-8374-1796299603.jpg?w=1200&h=675&q=100&dpr=1&fit=crop&s=IL0Y-SHwvhvLTSgJqNpwWw"
VNE_VAR_GYOK_2 = "https://i1-thethao.vnecdn.net/2026/12/03/2026-11-29T183231Z-2074207788-8574-2733-1796299603.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=yC5ZJvR4cRZ8ixPtGJvLIA"
BBC_VAR_GYOK = "https://ichef.bbci.co.uk/ace/standard/1104/cpsprodpb/790e/live/0ede4b60-ed72-11f1-8443-479d3f72f90c.jpg"
SKY_VAR_WIRTZ = "https://e0.365dm.com/26/12/1600x900/skysports-liverpool-var-wirtz_7423305.png?20261203115536&outputformat=webp"

# Tin 07: U17 World Cup tứ kết & thần đồng Ebrima Tunkara
DT_U17_BRA = "https://cdnphoto.dantri.com.vn/3loWPdxjhxp1q2s94nWsbMyia4o=/thumb_w/1020/2026/12/04/u17brazil1fifa3-12-26-cropped-1796322995110.jpg"
DT_U17_ESP = "https://cdnphoto.dantri.com.vn/q-00LXIlxuaMJFm4Wqlx_KRd6vs=/thumb_w/1020/2026/12/04/u17tbn1fifa3-12-26-cropped-1796323018004.jpg"
TN_U17_ITA_BE = "https://images2.thanhnien.vn/528068263637045248/2026/12/3/93631536218471058598593931459636292764950887npng-1796309660181191641394.jpeg"
TN_U17_BRA_ITA = "https://images2.thanhnien.vn/528068263637045248/2026/12/3/93287461717262986521838806328340075982956553npng-17963204945221967272100.jpeg"
DT_TUNKARA_1 = "https://cdnphoto.dantri.com.vn/My2iUfzdsKwUZxkNy4il_SbCdNI=/thumb_w/1020/2026/12/03/images-13-1796301969531.jpg"
DT_TUNKARA_2 = "https://cdnphoto.dantri.com.vn/yAEiXl3lwgfdQ2kQ5HVjvn14iyw=/thumb_w/1020/2026/12/03/9359076872188657345108506783817261488779192n-edited-1796302057409.jpg"

# Tin 10: Cướp đột nhập nhà Roberto Soldado
VNE_SOLDADO_1 = "https://i1-thethao.vnecdn.net/2026/12/03/afp20220213322297mv1midresfble-1255-5479-1796293072.jpg?w=1200&h=675&q=100&dpr=1&fit=crop&s=XMNJlgrL9x5YHSZxm-lVlA"
VNE_SOLDADO_2 = "https://i1-thethao.vnecdn.net/2026/12/03/AFP-20220213-322297M-v1-MidRes-3062-3469-1796293072.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=XYIkipGc4JmM3IJBvTDc4Q"

# Tin 14: Tiger Woods Hero World Challenge
BBC_TIGER_1 = "https://ichef.bbci.co.uk/ace/standard/1536/cpsprodpb/ba76/live/bbc878b0-ef47-11f1-ac9e-c777e43aa98b.jpg"
BBC_TIGER_2 = "https://ichef.bbci.co.uk/ace/standard/2560/cpsprodpb/9cf8/live/07266080-ed9d-11f1-ab94-57f965707d21.jpg"
SKY_TIGER_1 = "https://e0.365dm.com/26/12/1600x900/skysports-hero-world-challenge-d1_7423753.jpg?20261203220713&outputformat=webp"

# Tin 15: Snooker UK Championship
BBC_ALLEN_1 = "https://ichef.bbci.co.uk/ace/standard/1056/cpsprodpb/ad44/live/8e7adc50-ef73-11f1-8f71-a7260e04b737.png"
BBC_ALLEN_2 = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/802a/live/aaf5bda0-ee97-11f1-84ef-d165e8353ef2.jpg"

# Tin 17: Phnom Penh Crown & 8 đội Cúp C2 châu Á (Full-res HD)
TT_PPC_1 = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/3/edit-edit-phnom-penh-crown-1-17963093895501907343400-42-110-647-1266-crop-1796339964599797409416.jpeg"
TT_PPC_FULL_2 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/3/phnom-penh-crown-3-17963096460741571975193.png"
TT_GANGWON = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/3/anh-chup-man-hinh-2026-12-03-luc-235508-17963169328851404826779-0-172-294-733-crop-1796337390192376204687.png"

# Tin 18: 2 cầu thủ U17 Việt Nam tốc độ 33,8 km/h (Full-res HD)
TT_NGUYENLUC = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/3/chu-ngoc-nguyen-luc-u17-179630865884561557817-14-167-421-945-crop-17963086834791638215418.jpg"
TT_MANHCUONG = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/3/nguyen-manh-cuong-u17-17963088851991779938060.jpg"
DT_SYBACH_U17 = "https://cdnphoto.dantri.com.vn/EWzJGBTGh5CWOhN5z5hTY0ovn8w=/thumb_w/1020/2026/12/02/le-sy-bach-u17-viet-nam-0728-1-edited-1796213351143.jpg"

# Tin 19: Hàn Quốc bổ nhiệm Roberto Moreno
DT_MORENO_1 = "https://cdnphoto.dantri.com.vn/B8wdPSnaA9fdLUPhF6GOB4swri4=/thumb_w/1020/2026/12/03/moreno1yonhap3-12-26-1796277126806.jpg"
DT_MORENO_2 = "https://cdnphoto.dantri.com.vn/zX_UgrsIv05tQ-2_0cPOqCtUi1Q=/thumb_w/1020/2026/10/08/hanquoc2yonhap8-10-26-1791432861483.jpg"

# Tin 20: Đại hội TDTT 2026 (ảnh điền kinh & bơi lội thực chất, tách hẳn ảnh MMA)
TT_DH_TRACK_1 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/2/le-tu-chinh-dien-kinh-dai-hoi-the-thao-toan-quoc-1-17961076838671758996413-103-0-1443-2560-crop-17962257642871582410881.jpg"
TT_DH_TRACK_2 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/1/dien-kinh-dai-hoi-the-thao-toan-quoc-2026-1796136635606144576972.jpeg"
TN_DH_SWIM = "https://images2.thanhnien.vn/528068263637045248/2026/12/1/20a-online-1796139487953690293955.jpg"

# Tin 21: Bóng chuyền nữ TP.HCM (Full-res HD)
TT_BC_NU_1 = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/3/bong-chuyen-nu-dai-hoi-the-thao-toan-quoc-tphcm-1-1796304900925759012955-0-0-709-1354-crop-1796304967941646140217.jpeg"
TT_BC_NU_2 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/3/bong-chuyen-nu-dai-hoi-the-thao-toan-quoc-tphcm-4-1796304900939801471422.jpeg"
TT_BC_NU_3 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/3/bong-chuyen-nu-dai-hoi-the-thao-toan-quoc-tphcm-2-1796304900934785768570.jpeg"
TT_BC_NAM_1 = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/3/bong-chuyen-tphcm-ha-noi-dai-hoi-the-thao-toan-quoc-1-1796302459338725542770-0-0-1108-2117-crop-17963027147272103218931.jpeg"

# Tin 22: Quách Thị Lan giải nghệ
VNE_QTL_1 = "https://i1-thethao.vnecdn.net/2026/12/03/AFP-20260924-C99N68N-v1-HighRe-5562-5600-1796291204.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=jIRdYJaD-weNbpWQZyVKBg"
VNE_QTL_2 = "https://i1-thethao.vnecdn.net/2026/12/03/qtl-1796290921-5823-1796291204.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=y2TTDAeTKmuPlcHu8Ky2Og"
VNE_QTL_COVER = "https://i1-thethao.vnecdn.net/2026/12/03/dong1862-jpg-1796290884-3803-1796291204.jpg?w=1200&h=675&q=100&dpr=1&fit=crop&s=_ekDASADxLOrypLjHnH5rw"

# Tin 23: MMA Việt Nam Đại hội 2026 (Full-res HD)
TT_MMA_1 = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/3/1796300893473206641814440293842762258538871957165923b34c3b6dea1f33f74924e32b8501fdc-1796301153930933028080-85-0-1425-2560-crop-17963013110051048113119.jpg"
TT_MMA_2 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/3/base64-1796301271214611287027.jpeg"
TT_MMA_3 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/3/base64-17963012712441292759455.jpeg"

# Tin 24: HLV Park Hang-seo gửi thư cho Madam Pang
TN_PARK = "https://images2.thanhnien.vn/528068263637045248/2023/2/2/hlv-park-hang-seo-1675307308271190280305.jpeg"
DT_MADAMPANG = "https://cdnphoto.dantri.com.vn/j-ei73liO9xDue2Bxf2rlvsXIf4=/thumb_w/1020/2026/11/08/madampang1fat8-11-26-1794120865730.jpg"
DT_PARK_THAI = "https://cdnphoto.dantri.com.vn/RVvfxeazjks-Qu4nzL0dB6tvE-4=/thumb_w/1020/2026/10/22/power6kanchanaburi22-10-26-1792685811012.png"

# Tin 25 (Các tin thể thao khác)
TN_XUANSON = "https://images2.thanhnien.vn/528068263637045248/2026/12/3/93254220647258621109782674008162079992084435npng-1796291098413981170131.jpeg"
DT_XUANSON_2 = "https://cdnphoto.dantri.com.vn/4ojMEilyVsEsKYkfuRvRXWmayaI=/thumb_w/1020/2026/12/03/z6191170557948b79f7deda75ea26a1886010541833ab5-edited-1735927512923-1738950715206-1796279833863.jpg"
TN_KTK_1 = "https://images2.thanhnien.vn/528068263637045248/2026/12/3/chuong-thi-kieu-thanh-tuan-1796296834798611265276.jpg"
TN_KTK_2 = "https://images2.thanhnien.vn/528068263637045248/2026/12/3/chuong-thi-kieu-thanh-tuan1-17962968350861331380323.jpg"
TN_NAMDINH_VLG = "https://images2.thanhnien.vn/528068263637045248/2026/12/3/anh-man-hinh-2026-12-03-luc-142734-17962829276961896849753.png"
TN_PICKLE_1 = "https://images2.thanhnien.vn/528068263637045248/2026/12/3/17962856888187147383959733831653714738395973383165318e7a6fc09814c9fab76ff387901f47c-17963000834361063414444.jpg"
TN_PICKLE_2 = "https://images2.thanhnien.vn/528068263637045248/2026/12/3/1796285688857714738395973383165371473839597338316533cc7654452003ba6a508150883f6e21f-17963000833131722936832.jpg"
DT_KIM = "https://cdnphoto.dantri.com.vn/FCKgMbT-qCpyk4cttzb-sQbHLos=/thumb_w/1020/2026/12/03/bao-indonesia-noi-loi-that-long-ve-hlv-kim-sang-sik-1753959028512-1796282393876.jpg"
BBC_HAMILTON = "https://ichef.bbci.co.uk/ace/standard/3840/cpsprodpb/29e3/live/abe23580-ef10-11f1-bd44-5519a705eaf5.jpg"
BBC_JOE_LOUIS = "https://ichef.bbci.co.uk/ace/standard/955/cpsprodpb/a821/live/6f79dbc0-eee3-11f1-bee9-df9e47157d3e.jpg"
VNE_SAWE = "https://i1-thethao.vnecdn.net/2026/12/03/sawe-jpeg-1796255186-2737-1796255331.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=er6f1mzcC_w9vkAohOgEsw"
VNE_PANCHAN = "https://i1-thethao.vnecdn.net/2026/12/03/rina1-1796302027-1586-1796302158.png?w=1020&h=0&q=100&dpr=1&fit=crop&s=RXstbcBx1puQWkEj3EBQhw"


# ── CẢNH MỞ ĐẦU (INTRO ID 00): SHUTTER TRAILER (Ngày chẵn) + OPEN-LOOP HOOK ──
INTRO_DATA: Dict[str, Any] = {
    "id": 0,
    "group": "MỞ ĐẦU BẢN TIN • 04.12",
    "title": "Toàn cảnh thể thao 04/12",
    "intro_mode": "shutter_trailer",
    "open_loop": True,
    "hide_title": True,
    "post_pause_sec": 0.75,
    "summary": (
        "Siêu máy tính Opta vừa phát đi cảnh báo rúng động về nguy cơ rớt hạng của Manchester United, giữa lúc nội bộ sân Old Trafford xuất hiện dấu hiệu căng thẳng. "
        "Tại Tây Ban Nha, Barcelona bất ngờ đón tin dữ về chấn thương dài hạn của ngôi sao tấn công chủ lực, ngay trước đại chiến Manchester City ở đấu trường châu Âu. "
        "Cùng lúc, đường đua xanh Bắc Kinh chứng kiến cơn mưa kỷ lục thế giới mới, còn hai tuyển thủ U17 Việt Nam gây sốt với thông số tốc độ ấn tượng từ FIFA. "
        "Mời quý vị cùng theo dõi chi tiết toàn bộ diễn biến đáng chú ý ngay sau đây."
    ),
    "voice_segments": [
        {
            "voice_preset": "primary",
            "text": "Siêu máy tính Opta vừa phát đi cảnh báo rúng động về nguy cơ rớt hạng của Manchester United, giữa lúc nội bộ sân Old Trafford xuất hiện dấu hiệu căng thẳng.",
        },
        {
            "voice_preset": "secondary",
            "text": "Tại Tây Ban Nha, Barcelona bất ngờ đón tin dữ về chấn thương dài hạn của ngôi sao tấn công chủ lực, ngay trước đại chiến Manchester City ở đấu trường châu Âu.",
        },
        {
            "voice_preset": "primary",
            "text": "Cùng lúc, đường đua xanh Bắc Kinh chứng kiến cơn mưa kỷ lục thế giới mới, còn hai tuyển thủ U17 Việt Nam gây sốt với thông số tốc độ ấn tượng từ FIFA.",
        },
        {
            "voice_preset": "secondary",
            "is_bridge": True,
            "text": "Mời quý vị cùng theo dõi chi tiết toàn bộ diễn biến đáng chú ý ngay sau đây.",
        },
    ],
    "source": "Thanh Niên / VnExpress / BBC Sport",
    "news_source": "ĐIỂM ĐỌC THỂ THAO",
    "credit": "Getty Images / FIFA / AFC",
    "voice_preset": "mixed",
    "stat_badges": {
        "1": {"label": "NGOẠI HẠNG ANH", "value": "CẢNH BÁO TỪ SIÊU MÁY TÍNH"},
        "2": {"label": "BARCELONA", "value": "TỔN THẤT LỚN TRƯỚC ĐẠI CHIẾN"},
        "3": {"label": "BƠI LỘI & U17 VN", "value": "CƠN MƯA KỶ LỤC MỚI"},
        "4": {"label": "BẢN TIN 04.12", "value": "ĐIỂM ĐỌC THỂ THAO"},
    },
    "slots": [
        _slot(
            "sentence",
            1,
            [_url(DT_MU_OPTA_1), _url(TT_POCH_BRUNO)],
            "Getty Images",
            "Man Utd cảnh báo rớt hạng và căng thẳng Pochettino Bruno",
        ),
        _slot(
            "sentence",
            2,
            [_ddgs("Lamine Yamal Barcelona match action December 2026"), _ddgs("Barcelona team huddle Champions League")],
            "Getty Images",
            "Barcelona mất Lamine Yamal trước trận gặp Man City",
        ),
        _slot(
            "sentence",
            3,
            [_ddgs("World Aquatics Swimming Championships Beijing Water Cube"), _url(TT_NGUYENLUC)],
            "FIFA / World Aquatics",
            "Bơi ngắn Bắc Kinh phá kỷ lục và U17 Việt Nam bứt tốc",
        ),
        _slot(
            "sentence",
            4,
            [_url(TT_PPC_1), _url(TT_DH_TRACK_1)],
            "AFC / Tuổi Trẻ",
            "Chuyển tiếp vào toàn cảnh bản tin thể thao 04/12",
        ),
    ],
}


# ── 24 BẢN TIN CHÍNH ĐỘC LẬP + MỤC 25 CÁC TIN THỂ THAO KHÁC ──
NEWS_SPECS: List[Dict[str, Any]] = [
    # ═══════════════ CỤM 1: BÓNG ĐÁ & THỂ THAO THẾ GIỚI (01–16) ═══════════════
    {
        "id": 1,
        "group": "CÚP QUỐC GIA ĐỨC",
        "title": "Eintracht Frankfurt thắng Borussia Dortmund 5-2, Younes Ebnoutalib lập hat-trick vào tứ kết",
        "summary": (
            "Eintracht Frankfurt vừa tạo nên cơn mưa bàn thắng ngoạn mục khi đè bẹp Borussia Dortmund 5-2, qua đó giành tấm vé vào vòng tứ kết Cúp Quốc gia Đức. "
            "Jonathan Burkardt mở tỷ số từ chấm phạt đền ở phút 16, trước khi Fábio Silva giúp Dortmund gỡ hòa 1-1 ngay đầu hiệp hai. "
            "Bước ngoặt bùng nổ thuộc về chân sút Younes Ebnoutalib, người ghi liền ba bàn thắng ở các phút 67, 81 và bù giờ 90 cộng 4, khép lại đêm thăng hoa cho đội chủ nhà."
        ),
        "source": "Bundesliga / beIN Sports",
        "news_source": "BUNDESLIGA / BEIN SPORTS",
        "credit": "Getty Images",
        "voice_preset": "primary",
        "sentence_charts": {
            "1": {
                "kind": "match_scoreboard",
                "league": "CÚP QUỐC GIA ĐỨC • VÒNG 1/8",
                "title": "Eintracht Frankfurt đè bẹp Borussia Dortmund",
                "venue": "DEUTSCHE BANK PARK",
                "status": "KẾT THÚC",
                "home": {"name": "E. Frankfurt", "score": 5, "color": "#EF4444", "note": "Vào tứ kết"},
                "away": {"name": "Dortmund", "score": 2, "color": "#FACC15", "note": "Bị loại"},
                "events": [
                    {"minute": "16'", "player": "J. Burkardt (Pen)", "team": "Frankfurt"},
                    {"minute": "52'", "player": "Fábio Silva", "team": "Dortmund"},
                    {"minute": "67', 81', 90+4'", "player": "Y. Ebnoutalib (Hat-trick)", "team": "Frankfurt"},
                    {"minute": "90+2'", "player": "Farès Chaïbi", "team": "Frankfurt"},
                ],
            },
            "3": {
                "kind": "hud_kpi_card",
                "badge": "NGÔI SAO TRẬN ĐẤU",
                "big_value": "HAT-TRICK",
                "label": "Younes Ebnoutalib bùng nổ hiệp hai",
                "sub": "Ghi 3 bàn trong 28 phút cuối (67', 81', 90+4')",
                "exit_fx": "slide_left_blur",
            },
        },
        "slots": [
            _slot("title", 0, [_ddgs("Eintracht Frankfurt Borussia Dortmund football match"), _ddgs("Jonathan Burkardt Eintracht Frankfurt celebration")], "Getty Images", "Frankfurt thắng Dortmund 5-2"),
            _slot("sentence", 1, [_ddgs("Borussia Dortmund players Bundesliga match"), _ddgs("Eintracht Frankfurt team celebration goal")], "Getty Images", "Frankfurt giành vé tứ kết Cúp Quốc gia Đức"),
            _slot("sentence", 2, [_ddgs("Jonathan Burkardt Eintracht Frankfurt penalty goal"), _ddgs("Fabio Silva Borussia Dortmund match")], "Getty Images", "Burkardt mở tỷ số và Fabio Silva gỡ hòa"),
            _slot("sentence", 3, [_ddgs("Younes Ebnoutalib Eintracht Frankfurt goal celebration"), _ddgs("Eintracht Frankfurt fans stadium atmosphere")], "Getty Images", "Ebnoutalib lập hat-trick phút 67, 81 và 90+4"),
        ],
    },
    {
        "id": 2,
        "group": "NGOẠI HẠNG ANH",
        "title": "Siêu máy tính Opta dự đoán Man Utd có 39,42% nguy cơ xuống hạng dù vẫn kịp thoát hiểm",
        "summary": (
            "Sau ba trận toàn thua liên tiếp dưới thời HLV Mauricio Pochettino và giậm chân ở vị trí thứ 19 với 8 điểm, Manchester United đang đối diện nỗi lo rớt hạng thực sự. "
            "Theo mô phỏng 10000 lần từ siêu máy tính Opta, Quỷ đỏ có tới 39,42% nguy cơ xuống chơi tại giải hạng Nhất, chỉ thấp hơn Crystal Palace, Sunderland và Ipswich Town. "
            "Dẫu vậy, thuật toán vẫn dự đoán Manchester United kịp tích lũy đủ điểm trong 25 vòng còn lại để cán đích ở vị trí thứ 17, vừa đủ trụ lại Ngoại hạng Anh."
        ),
        "source": "Dân Trí / Opta",
        "news_source": "DÂN TRÍ / OPTA",
        "credit": "Getty Images",
        "voice_preset": "secondary",
        "sentence_charts": {
            "2": {
                "kind": "stat_bars",
                "kicker": "MÔ PHỎNG OPTA (10.000 LẦN)",
                "title": "Tỷ lệ nguy cơ xuống hạng Ngoại hạng Anh",
                "unit": "Đơn vị: %",
                "items": [
                    {"label": "Crystal Palace", "value": 73.33, "display": "73,33%", "color": "linear-gradient(90deg, #EF4444, #F87171)"},
                    {"label": "Sunderland", "value": 54.49, "display": "54,49%", "color": "linear-gradient(90deg, #F59E0B, #FBBF24)"},
                    {"label": "Ipswich Town", "value": 46.69, "display": "46,69%", "color": "linear-gradient(90deg, #F59E0B, #FBBF24)"},
                    {"label": "Manchester United", "value": 39.42, "display": "39,42%", "highlight": True},
                ],
            },
            "3": {
                "kind": "hud_kpi_card",
                "badge": "KỊCH BẢN TRỤ HẠNG",
                "big_value": "HẠNG 17",
                "label": "Dự đoán thứ hạng chung cuộc của Man Utd",
                "sub": "Trụ hạng sát nút sau 25 vòng đấu còn lại",
                "exit_fx": "collapse_down",
            },
        },
        "slots": [
            _slot("title", 0, [_url(DT_MU_OPTA_1), _url(DT_MU_OPTA_2)], "Getty Images", "Man Utd tụt xuống thứ 19 Ngoại hạng Anh"),
            _slot("sentence", 1, [_url(DT_MU_OPTA_2), _ddgs("Mauricio Pochettino Manchester United touchline")], "Getty Images", "Pochettino và nỗi lo xuống hạng"),
            _slot("sentence", 2, [_url(DT_MU_OPTA_1), _ddgs("Premier League relegation battle Crystal Palace Sunderland")], "Getty Images", "Opta tính toán 39,42% nguy cơ xuống hạng"),
            _slot("sentence", 3, [_url(DT_ARS_OPTA), _ddgs("Old Trafford stadium Manchester United pitch")], "Getty Images", "Dự đoán trụ hạng vị trí 17 và Arsenal dẫn đầu vô địch"),
        ],
    },
    {
        "id": 3,
        "group": "NGOẠI HẠNG ANH",
        "title": "Nội bộ Man Utd rúng động vì căng thẳng giữa HLV Mauricio Pochettino và đội trưởng Bruno Fernandes",
        "summary": (
            "Khủng hoảng tại sân Old Trafford thêm phần trầm trọng, khi truyền thông Anh đồng loạt phanh phui dấu hiệu rạn nứt giữa HLV Mauricio Pochettino và đội trưởng Bruno Fernandes. "
            "Trong khoảng 15 phút cuối trận gặp Newcastle, chiến lược gia người Argentina đã phản ứng gay gắt ngoài đường biên sau tình huống chuyền hỏng thiếu chính xác của tiền vệ Bồ Đào Nha. "
            "Cùng thời điểm, tương lai của Marcus Rashford cũng bị đặt dấu hỏi lớn khi đội bóng sẵn sàng lắng nghe đề nghị khoảng 50 triệu euro vào tháng Một tới."
        ),
        "source": "Tuổi Trẻ / Daily Express",
        "news_source": "TUỔI TRẺ / DAILY EXPRESS",
        "credit": "McShane / Reuters",
        "voice_preset": "primary",
        "sentence_charts": {
            "1": {
                "kind": "split_contrast",
                "kicker": "PHÒNG THAY ĐỒ OLD TRAFFORD",
                "title": "Áp lực bủa vây HLV trưởng và đội trưởng",
                "subtitle": "Chuỗi 11 trận không thắng",
                "center_tag": "XUNG ĐỘT",
                "left": {
                    "badge": "HLV TRƯỞNG",
                    "title": "Mauricio Pochettino",
                    "value": "0 / 9 ĐIỂM",
                    "note": "Toàn thua 3 trận đầu, nổi giận ngoài đường biên vì cầu thủ chuyền hỏng.",
                },
                "right": {
                    "badge": "ĐỘI TRƯỞNG",
                    "title": "Bruno Fernandes",
                    "value": "ÁP LỰC ĐỈNH ĐIỂM",
                    "note": "Chịu chỉ trích trực diện trong 15 phút cuối trận thua Newcastle.",
                },
            },
            "3": {
                "kind": "editorial_quote",
                "kicker": "BẾN ĐỖ THÁNG 1/2027",
                "title": "Tương lai Marcus Rashford bỏ ngỏ",
                "quote": "Manchester United cân nhắc mức giá 50 triệu euro nếu nhận được đề nghị từ Paris Saint-Germain hoặc Bayern Munich.",
                "author": "Thị trường chuyển nhượng",
                "role": "Chưa ghi bàn sau 8 lần ra sân mùa này",
                "source_tag": "BÁO CHÍ ANH",
                "is_portrait": False,
            },
        },
        "slots": [
            _slot("title", 0, [_url(TN_WILCOX), _url(TT_POCH_BRUNO)], "Reuters", "Khủng hoảng thượng tầng và phòng thay đồ Man Utd"),
            _slot("sentence", 1, [_url(TT_POCH_BRUNO), _url(VNE_MU_DEF)], "McShane / VnExpress", "Xung đột giữa Pochettino và đội trưởng Bruno"),
            _slot("sentence", 2, [_url(VNE_MU_DEF), _ddgs("Bruno Fernandes Manchester United frustrated match")], "VnExpress / Getty Images", "Phản ứng dữ dội ngoài đường biên St James' Park"),
            _slot("sentence", 3, [_ddgs("Marcus Rashford Manchester United training 2026"), _ddgs("Marcus Rashford Old Trafford")], "Getty Images", "Rashford được định giá 50 triệu euro"),
        ],
    },
    {
        "id": 4,
        "group": "LA LIGA",
        "title": "Lamine Yamal chấn thương gân kheo, nghỉ hết năm 2026 và lỡ đại chiến Manchester City",
        "summary": (
            "Niềm vui chiến thắng trước Atlético Madrid của Barcelona nhanh chóng bị phủ bóng đen bởi chấn thương gân kheo phải mà thần đồng Lamine Yamal gặp phải. "
            "Đội ngũ y tế đội bóng xứ Catalan xác nhận chân sút 19 tuổi phải nghỉ thi đấu trọn phần còn lại của tháng 12, chắc chắn bỏ lỡ trận gặp Manchester City tại Cúp C1 châu Âu. "
            "Barcelona kỳ vọng Yamal sẽ kịp bình phục sau kỳ nghỉ Giáng sinh để trở lại ở trận derby gặp Espanyol vào đầu tháng Một năm 2027."
        ),
        "source": "BBC Sport / Sports Illustrated",
        "news_source": "BBC SPORT / SI",
        "credit": "Getty Images",
        "voice_preset": "secondary",
        "sentence_charts": {
            "2": {
                "kind": "hud_kpi_card",
                "badge": "TỔN THẤT CỦA BARCELONA",
                "big_value": "HẾT 2026",
                "label": "Lamine Yamal nghỉ toàn bộ tháng 12",
                "sub": "Lỡ trận đại chiến Man City ở Champions League & 3 trận La Liga",
                "exit_fx": "clip_wipe_left",
            },
        },
        "slots": [
            _slot("title", 0, [_ddgs("Lamine Yamal Barcelona injury match"), _ddgs("Lamine Yamal Barcelona 2026")], "Getty Images", "Lamine Yamal chấn thương nghỉ hết năm 2026"),
            _slot("sentence", 1, [_ddgs("Lamine Yamal Barcelona holding hamstring"), _ddgs("Barcelona Atletico Madrid December 2026")], "Getty Images", "Yamal chấn thương gân kheo sau trận gặp Atletico"),
            _slot("sentence", 2, [_ddgs("Lamine Yamal Champions League Barcelona"), _ddgs("Hansi Flick Barcelona coach touchline")], "Getty Images", "Yamal lỡ đại chiến Manchester City tại Cúp C1"),
            _slot("sentence", 3, [_ddgs("Barcelona training ground Ciutat Esportiva"), _ddgs("Lamine Yamal smiling Barcelona")], "Getty Images", "Dự kiến trở lại đầu tháng 1/2027"),
        ],
    },
    {
        "id": 5,
        "group": "NGOẠI HẠNG ANH",
        "title": "Tottenham hòa Fulham 1-1 nhờ pha dứt điểm đổi hướng của Lucas Bergvall",
        "summary": (
            "Trên sân nhà, Tottenham Hotspur trải qua 90 phút đầy nhọc nhằn và phải nhờ đến khoảnh khắc may mắn ở hiệp hai mới giữ lại được một điểm trước Fulham. "
            "Tiền đạo Rodrigo Muniz đưa đội khách vươn lên dẫn trước ở phút 25 sau pha căng ngang chuẩn xác của Antonee Robinson. "
            "Nhờ ba sự điều chỉnh nhân sự ngay đầu hiệp hai của HLV Roberto De Zerbi, tiền vệ Lucas Bergvall đã tung cú sút chạm người hậu vệ đổi hướng ở phút 60, ấn định tỷ số hòa 1-1."
        ),
        "source": "BBC Sport / Sky Sports / The Guardian",
        "news_source": "BBC SPORT / SKY SPORTS",
        "credit": "Sky Sports / Getty Images",
        "voice_preset": "primary",
        "sentence_charts": {
            "1": {
                "kind": "match_scoreboard",
                "league": "NGOẠI HẠNG ANH • VÒNG 14",
                "title": "Tottenham chia điểm kịch tính với Fulham",
                "venue": "TOTTENHAM HOTSPUR STADIUM",
                "status": "HẾT GIỜ",
                "home": {"name": "Tottenham", "score": 1, "color": "#38BDF8", "note": "HLV R. De Zerbi"},
                "away": {"name": "Fulham", "score": 1, "color": "#F8FAFC", "note": "HLV Á. Arbeloa"},
                "events": [
                    {"minute": "25'", "player": "Rodrigo Muniz", "team": "Fulham"},
                    {"minute": "46'", "player": "De Zerbi thay liền 3 người", "team": "Tottenham"},
                    {"minute": "60'", "player": "Lucas Bergvall", "team": "Tottenham"},
                ],
            },
        },
        "slots": [
            _slot("title", 0, [_url(SKY_SPURS_1), _ddgs("Tottenham Hotspur Stadium Premier League match")], "Sky Sports", "Lucas Bergvall gỡ hòa cho Tottenham"),
            _slot("sentence", 1, [_ddgs("Tottenham Hotspur Fulham match December 2026"), _ddgs("Tottenham Hotspur Stadium pitch")], "Getty Images", "Tottenham hòa nhọc nhằn 1-1 trước Fulham"),
            _slot("sentence", 2, [_ddgs("Rodrigo Muniz Fulham goal celebration"), _ddgs("Antonee Robinson Fulham football")], "Getty Images", "Rodrigo Muniz mở tỷ số cho Fulham"),
            _slot("sentence", 3, [_ddgs("Roberto De Zerbi Tottenham manager"), _url(SKY_SPURS_1)], "Getty Images / Sky Sports", "De Zerbi thay 3 người và Bergvall gỡ hòa phút 60"),
        ],
    },
    {
        "id": 6,
        "group": "NGOẠI HẠNG ANH",
        "title": "Ban trọng tài Anh thừa nhận hai sai sót lớn ở trận Arsenal gặp Man City và Liverpool thắng Sunderland",
        "summary": (
            "Làn sóng tranh cãi về công tác trọng tài tại Ngoại hạng Anh tiếp tục bùng phát, khi Ban trọng tài Anh công khai thừa nhận hai sai sót nghiêm trọng liên tiếp. "
            "Trưởng ban Howard Webb đã gửi thư cho Manchester City, xác nhận VAR lẽ ra phải yêu cầu xem lại pha bóng chạm tay Viktor Gyökeres ở phút bù giờ thứ sáu. "
            "Bên cạnh đó, cơ quan này cũng thừa nhận trọng tài biên đã bỏ sót tình huống bóng lăn hết biên, trước bàn mở tỷ số của Florian Wirtz vào lưới Sunderland."
        ),
        "source": "BBC Football / Sky Sports / VnExpress",
        "news_source": "BBC FOOTBALL / VNEXPRESS",
        "credit": "Reuters / Sky Sports",
        "voice_preset": "secondary",
        "sentence_charts": {
            "2": {
                "kind": "split_contrast",
                "kicker": "BAN TRỌNG TÀI ANH (PRO REF) THỪA NHẬN LỖI",
                "title": "Hai tình huống VAR gây chấn động Ngoại hạng Anh",
                "subtitle": "Howard Webb gửi thư giải trình",
                "center_tag": "2 LỖI",
                "left": {
                    "badge": "ARSENAL 2–2 MAN CITY",
                    "title": "Bóng chạm tay Gyökeres",
                    "value": "PHÚT 90+6",
                    "note": "VAR Darren England bỏ qua pha đánh đầu của Gvardiol trúng tay tiền đạo Arsenal.",
                },
                "right": {
                    "badge": "LIVERPOOL 2–1 SUNDERLAND",
                    "title": "Bóng lăn hết biên",
                    "value": "BÀN MỞ TỶ SỐ",
                    "note": "Trợ lý bỏ sót pha Szoboszlai đưa bóng ra ngoài trước khi Florian Wirtz ghi bàn.",
                },
            },
        },
        "slots": [
            _slot("title", 0, [_url(VNE_VAR_GYOK_1), _url(SKY_VAR_WIRTZ)], "Reuters / Sky Sports", "Hai sai sót trọng tài lớn ở Ngoại hạng Anh"),
            _slot("sentence", 1, [_url(BBC_VAR_GYOK), _ddgs("Howard Webb PGMOL referee chief")], "BBC / Reuters", "Howard Webb thừa nhận sai sót"),
            _slot("sentence", 2, [_url(VNE_VAR_GYOK_1), _url(VNE_VAR_GYOK_2)], "Reuters", "Pha chạm tay Gyokeres phút 90+6"),
            _slot("sentence", 3, [_url(SKY_VAR_WIRTZ), _ddgs("Florian Wirtz Liverpool Sunderland")], "Sky Sports", "Bóng hết biên trước bàn mở tỷ số của Wirtz"),
        ],
    },
    {
        "id": 7,
        "group": "U17 WORLD CUP 2026",
        "title": "Xác định bốn đội đầu tiên vào tứ kết U17 World Cup 2026: Argentina, Brazil, Ý và Tây Ban Nha đi tiếp",
        "summary": (
            "Loạt trận mở màn vòng một tám U17 World Cup 2026 đã khép lại với chiến thắng thuyết phục, thuộc về bốn nền bóng đá hàng đầu thế giới. "
            "U17 Argentina hạ Croatia 4-2 nhờ cú hat-trick của Facundo Salinas, U17 Tây Ban Nha vượt qua Cộng hòa Ireland 1-0, trong khi Brazil và Ý cùng thắng 2-0. "
            "Tâm điểm vòng tứ kết sẽ là hai trận đại chiến nảy lửa, giữa Brazil chạm trán Ý và Argentina đối đầu Tây Ban Nha cùng thần đồng Ebrima Tunkara."
        ),
        "source": "Thanh Niên / Dân Trí / Lao Động",
        "news_source": "THANH NIÊN / DÂN TRÍ",
        "credit": "FIFA",
        "voice_preset": "primary",
        "sentence_charts": {
            "2": {
                "kind": "match_scoreboard",
                "league": "FIFA U17 WORLD CUP • VÒNG 1/8",
                "title": "Bốn cặp đấu đầu tiên xác định vé tứ kết",
                "venue": "QATAR 2026",
                "status": "4 ĐỘI ĐI TIẾP",
                "home": {"name": "Argentina 4–2 Croatia", "score": 4, "color": "#38BDF8", "note": "Brazil 2–0 Morocco"},
                "away": {"name": "Ý 2–0 Bỉ", "score": 2, "color": "#00E5FF", "note": "Tây Ban Nha 1–0 CH Ireland"},
                "events": [
                    {"minute": "Tứ kết 1", "player": "U17 Brazil vs U17 Ý", "team": "Đại chiến"},
                    {"minute": "Tứ kết 2", "player": "U17 Argentina vs U17 Tây Ban Nha", "team": "Đại chiến"},
                    {"minute": "43 phút/bàn", "player": "Ebrima Tunkara (4 bàn, 1 kiến tạo)", "team": "Tây Ban Nha"},
                ],
            },
        },
        "slots": [
            _slot("title", 0, [_url(DT_U17_BRA), _url(TN_U17_ITA_BE)], "FIFA", "4 đội đầu tiên vào tứ kết U17 World Cup"),
            _slot("sentence", 1, [_url(TN_U17_ITA_BE), _url(DT_U17_ESP)], "FIFA", "Argentina, Brazil, Ý và Tây Ban Nha đi tiếp"),
            _slot("sentence", 2, [_ddgs("Argentina U17 World Cup celebration FIFA"), _url(DT_U17_BRA)], "FIFA", "Kết quả vòng 1/8 U17 World Cup"),
            _slot("sentence", 3, [_url(DT_TUNKARA_1), _url(DT_TUNKARA_2)], "FIFA / Getty Images", "Ebrima Tunkara và hai cặp tứ kết kinh điển"),
        ],
    },
    {
        "id": 8,
        "group": "CÚP QUỐC GIA Ý",
        "title": "Juventus thắng Sassuolo 2-1 để giành vé vào tứ kết Cúp Quốc gia Ý",
        "summary": (
            "Tại vòng một tám Cúp Quốc gia Ý, Juventus đã thể hiện bản lĩnh đúng lúc để vượt qua Sassuolo với tỷ số 2-1 ngay trong 90 phút thi đấu chính thức. "
            "Tiền vệ Douglas Luiz mở tỷ số cho đội bóng thành Turin ở phút 11, nhưng pha đá phản lưới nhà của Juan Cabal sau đó 10 phút khiến thế trận trở nên căng thẳng. "
            "Đến phút 44, tiền đạo Randal Kolo Muani thực hiện thành công quả phạt đền quyết định, bảo toàn chiến thắng chung cuộc đưa Juventus tiến vào vòng tứ kết."
        ),
        "source": "beIN Sports / LiveScores",
        "news_source": "BEIN SPORTS / LIVESCORES",
        "credit": "Getty Images",
        "voice_preset": "secondary",
        "sentence_charts": {
            "1": {
                "kind": "match_scoreboard",
                "league": "COPPA ITALIA • VÒNG 1/8",
                "title": "Juventus vượt ải Sassuolo giành vé tứ kết",
                "venue": "ALLIANZ STADIUM",
                "status": "KẾT THÚC",
                "home": {"name": "Juventus", "score": 2, "color": "#F8FAFC", "note": "Vào tứ kết"},
                "away": {"name": "Sassuolo", "score": 1, "color": "#22C55E", "note": "Bị loại"},
                "events": [
                    {"minute": "11'", "player": "Douglas Luiz", "team": "Juventus"},
                    {"minute": "21'", "player": "Juan Cabal (Phản lưới)", "team": "Sassuolo"},
                    {"minute": "44'", "player": "Randal Kolo Muani (Pen)", "team": "Juventus"},
                ],
            },
        },
        "slots": [
            _slot("title", 0, [_ddgs("Juventus Sassuolo Coppa Italia celebration"), _ddgs("Randal Kolo Muani Juventus")], "Getty Images", "Juventus thắng Sassuolo 2-1"),
            _slot("sentence", 1, [_ddgs("Juventus players celebrating goal Allianz Stadium"), _ddgs("Sassuolo football team match")], "Getty Images", "Juventus giành vé tứ kết Coppa Italia"),
            _slot("sentence", 2, [_ddgs("Douglas Luiz Juventus football match"), _ddgs("Juan Cabal Juventus defender")], "Getty Images", "Douglas Luiz mở tỷ số và Cabal phản lưới"),
            _slot("sentence", 3, [_ddgs("Randal Kolo Muani Juventus penalty goal"), _ddgs("Allianz Stadium Turin Juventus")], "Getty Images", "Kolo Muani ấn định chiến thắng phút 44"),
        ],
    },
    {
        "id": 9,
        "group": "LA LIGA",
        "title": "Barcelona hưởng lợi bản quyền tại Trung Quốc khi Real Madrid bị cắt sóng vì phát ngôn của Mbappé",
        "summary": (
            "Làn sóng tẩy chay Kylian Mbappé tại thị trường tỷ dân Trung Quốc, đang tạo ra những tác động thương mại trái ngược giữa hai gã khổng lồ Tây Ban Nha. "
            "Theo Tuổi Trẻ, nhiều nền tảng phát sóng trực tuyến lớn như Migu đã chủ động gỡ bỏ riêng các trận đấu của Real Madrid khỏi lịch chiếu. "
            "Ngược lại, các trận đấu của đại kình địch Barcelona tại La Liga vẫn được phát sóng bình thường, giúp đội bóng xứ Catalan gia tăng độ phủ sóng tại thị trường này."
        ),
        "source": "Tuổi Trẻ",
        "news_source": "TUỔI TRẺ",
        "credit": "Getty Images / AFP",
        "voice_preset": "primary",
        "sentence_charts": {
            "2": {
                "kind": "split_contrast",
                "kicker": "THỊ TRƯỜNG BẢN QUYỀN TRUNG QUỐC",
                "title": "Tác động trái ngược từ làn sóng tẩy chay Mbappé",
                "subtitle": "Nền tảng Migu điều chỉnh lịch phát sóng",
                "center_tag": "TRÁI NGƯỢC",
                "left": {
                    "badge": "BỊ ĐÌNH CHỈ PHÁT SÓNG",
                    "title": "Real Madrid & Mbappé",
                    "value": "CẮT SÓNG",
                    "note": "Bị gỡ hình ảnh thương mại và dừng phát trực tiếp nhiều trận đấu.",
                },
                "right": {
                    "badge": "HƯỞNG LỢI ĐỘ PHỦ",
                    "title": "Barcelona",
                    "value": "GIỮ NGUYÊN SÓNG",
                    "note": "Tiếp tục phát sóng ổn định trên Migu, thu hút lượng khán giả La Liga.",
                },
            },
        },
        "slots": [
            _slot("title", 0, [_ddgs("Kylian Mbappe Real Madrid match"), _ddgs("Barcelona La Liga players celebration")], "Getty Images", "Real Madrid bị cắt sóng, Barca hưởng lợi"),
            _slot("sentence", 1, [_ddgs("Kylian Mbappe Real Madrid China"), _ddgs("Real Madrid Bernabeu match")], "Getty Images", "Làn sóng tẩy chay Mbappe tại Trung Quốc"),
            _slot("sentence", 2, [_ddgs("Kylian Mbappe disappointed Real Madrid"), _ddgs("Real Madrid team line up 2026")], "AFP / Getty Images", "Nền tảng Migu loại bỏ các trận của Real Madrid"),
            _slot("sentence", 3, [_ddgs("Barcelona squad Camp Nou 2026"), _ddgs("Pedri Raphinha Barcelona celebration")], "Getty Images", "Barcelona vẫn được phát sóng tại Trung Quốc"),
        ],
    },
    {
        "id": 10,
        "group": "BÓNG ĐÁ TÂY BAN NHA",
        "title": "Cướp bịt mặt đột nhập biệt thự, hành hung cựu tiền đạo Real Madrid và Tottenham là Roberto Soldado",
        "summary": (
            "Cựu tiền đạo tuyển Tây Ban Nha Roberto Soldado vừa trải qua một đêm kinh hoàng, khi biệt thự riêng của gia đình anh tại ngoại ô Valencia bị cướp đột nhập. "
            "Nhóm bốn tên cướp bịt mặt đã khống chế, đe dọa bằng hung khí và hành hung chân sút 41 tuổi ngay trước mặt vợ cùng các con nhỏ. "
            "Sau khi lấy đi nhiều đồng hồ đắt tiền và tài sản giá trị, băng nhóm này đã tẩu thoát trong đêm, buộc cảnh sát Tây Ban Nha mở cuộc điều tra khẩn cấp."
        ),
        "source": "VnExpress",
        "news_source": "VNEXPRESS",
        "credit": "AFP",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(VNE_SOLDADO_1), _url(VNE_SOLDADO_2)], "AFP", "Cựu tiền đạo Roberto Soldado bị cướp tấn công"),
            _slot("sentence", 1, [_ddgs("Roberto Soldado Real Madrid Tottenham striker"), _url(VNE_SOLDADO_2)], "Getty Images / AFP", "Biệt thự của Soldado tại Valencia bị đột nhập"),
            _slot("sentence", 2, [_url(VNE_SOLDADO_2), _ddgs("Spanish police car night Valencia")], "AFP", "Bốn tên cướp bịt mặt khống chế trước mặt gia đình"),
            _slot("sentence", 3, [_ddgs("Valencia Spain residential villa"), _url(VNE_SOLDADO_1)], "AFP", "Cảnh sát Tây Ban Nha mở cuộc điều tra"),
        ],
    },
    {
        "id": 11,
        "group": "BÓNG ĐÁ THẾ GIỚI",
        "title": "Quan chức cấp cao FIFA từng phản đối khoản thanh toán thuế 4 triệu USD cho Chủ tịch Gianni Infantino",
        "summary": (
            "Tờ The Guardian vừa công bố tài liệu nội bộ gây chấn động, cho thấy nhân vật quyền lực thứ ba tại FIFA từng phản đối kịch liệt chế độ thuế ưu ái dành cho Chủ tịch Gianni Infantino. "
            "Theo email gửi đi trước thềm World Cup 2026, cựu Giám đốc vận hành Kevin Lamour bày tỏ sự bất bình, khi FIFA định chi trả trọn gói khoản thuế 4 triệu USD tại Mỹ cho ông Infantino. "
            "Vị quan chức này cảnh báo đề xuất đó đi ngược tinh thần công bằng dành cho toàn bộ nhân viên, và ông sau đó đã bị sa thải vào mùa hè."
        ),
        "source": "The Guardian Sport",
        "news_source": "THE GUARDIAN SPORT",
        "credit": "AFP / Getty Images",
        "voice_preset": "primary",
        "sentence_charts": {
            "2": {
                "kind": "editorial_quote",
                "kicker": "HỒ SƠ NỘI BỘ FIFA",
                "title": "Cảnh báo từ cựu Giám đốc vận hành Kevin Lamour",
                "quote": "Việc tổ chức chi trả trọn gói khoản thuế 4 triệu USD tại Mỹ khiến tôi cảm thấy bất an và đi ngược lại tinh thần chính sách nhân sự.",
                "author": "Kevin Lamour",
                "role": "Cựu Giám đốc vận hành (COO) FIFA",
                "source_tag": "THE GUARDIAN",
                "is_portrait": False,
            },
        },
        "slots": [
            _slot("title", 0, [_ddgs("Gianni Infantino FIFA president press conference"), _ddgs("FIFA headquarters Zurich")], "Getty Images", "Tranh cãi khoản thuế 4 triệu USD của Gianni Infantino"),
            _slot("sentence", 1, [_ddgs("Gianni Infantino FIFA World Cup 2026"), _ddgs("FIFA congress Zurich")], "Getty Images", "Tài liệu nội bộ FIFA bị phanh phui"),
            _slot("sentence", 2, [_ddgs("Gianni Infantino Miami USA"), _ddgs("FIFA logo building Switzerland")], "AFP / Getty Images", "Cựu COO Kevin Lamour phản đối khoản thuế 4 triệu USD"),
            _slot("sentence", 3, [_ddgs("Gianni Infantino serious expression"), _ddgs("FIFA headquarters Zurich exterior")], "Getty Images", "Kevin Lamour bị sa thải sau khi lên tiếng"),
        ],
    },
    {
        "id": 12,
        "group": "BƠI LỘI THẾ GIỚI",
        "title": "Giải Bơi ngắn Thế giới Bắc Kinh ngày thứ ba phá thêm 6 kỷ lục thế giới, nâng tổng số lên 19",
        "summary": (
            "Đêm thi đấu thứ ba Giải Bơi ngắn Thế giới 2026 tại Bắc Kinh chứng kiến cơn địa chấn thực sự, khi có tới sáu kỷ lục thế giới bị xô đổ chỉ trong một buổi tối. "
            "Kình ngư chủ nhà Zhang Zhanshuo giành huy chương vàng 400 mét tự do nam với thành tích 3 phút 31 giây 81, phá kỷ lục lâu đời nhất tồn tại từ năm 2012. "
            "Cùng tối đó, Léon Marchand phá kỷ lục 200 mét bướm nam, còn Kate Douglass, Claire Curzan và đội tiếp sức 4 nhân 200 mét tự do nữ Mỹ đồng loạt lập kỷ lục thế giới mới."
        ),
        "source": "The Guardian Sport / CBC",
        "news_source": "THE GUARDIAN / CBC",
        "credit": "EPA / World Aquatics",
        "voice_preset": "secondary",
        "sentence_charts": {
            "1": {
                "kind": "hud_kpi_card",
                "badge": "BỂ BƠI WATER CUBE BẮC KINH",
                "big_value": "19 KLTG",
                "label": "Sau 3 ngày tranh tài giải Bơi ngắn 25m",
                "sub": "Riêng đêm thi đấu thứ ba phá vỡ 6 kỷ lục thế giới",
                "exit_fx": "zoom_dissolve",
            },
            "3": {
                "kind": "stat_bars",
                "kicker": "LOẠT KỶ LỤC THẾ GIỚI NGÀY THỨ BA",
                "title": "Những cột mốc mới tại Giải Bơi ngắn Thế giới 2026",
                "unit": "Thành tích (giây)",
                "items": [
                    {"label": "Zhang Zhanshuo (400m tự do nam)", "value": 211.81, "display": "3:31.81 (Phá mốc 2012)", "highlight": True},
                    {"label": "Léon Marchand (200m bướm nam)", "value": 106.30, "display": "1:46.30", "color": "linear-gradient(90deg, #38BDF8, #0284C7)"},
                    {"label": "Kate Douglass (100m tự do nữ)", "value": 49.47, "display": "49.47", "color": "linear-gradient(90deg, #F59E0B, #D97706)"},
                    {"label": "Claire Curzan (50m ngửa nữ)", "value": 25.03, "display": "25.03", "color": "linear-gradient(90deg, #A855F7, #7E22CE)"},
                ],
            },
        },
        "slots": [
            _slot("title", 0, [_ddgs("Water Cube Beijing swimming pool World Aquatics 2026"), _ddgs("Leon Marchand swimming butterfly")], "EPA / World Aquatics", "6 kỷ lục thế giới bị phá trong một đêm ở Bắc Kinh"),
            _slot("sentence", 1, [_ddgs("World Aquatics Swimming Championships 25m pool"), _ddgs("Sam Short swimming Australia")], "EPA", "19 kỷ lục thế giới sau 3 ngày tại Bắc Kinh"),
            _slot("sentence", 2, [_ddgs("Zhang Zhanshuo swimmer China"), _ddgs("swimming pool scoreboard world record")], "EPA", "Zhang Zhanshuo phá kỷ lục 400m tự do từ năm 2012"),
            _slot("sentence", 3, [_ddgs("Leon Marchand France swimming"), _ddgs("Kate Douglass USA swimming")], "EPA / Getty Images", "Leon Marchand, Kate Douglass và tuyển Mỹ lập kỷ lục"),
        ],
    },
    {
        "id": 13,
        "group": "CỜ VUA THẾ GIỚI",
        "title": "Vô địch Cờ vua Thế giới 2026: D. Gukesh hòa ván thứ tám, Javokhir Sindarov tiến sát ngôi vương",
        "summary": (
            "Ván đấu thứ tám trận tranh ngôi Vô địch Cờ vua Thế giới 2026 tại Geneva, đã kết thúc bất phân thắng bại sau 41 nước đi kéo dài hai giờ rưỡi. "
            "Cầm quân trắng, đương kim vô địch D. Gukesh chủ động tung đòn khai cuộc lạ hòng tạo thế trận phức tạp, nhưng vẫn không thể xuyên thủng hệ thống phòng ngự chắc chắn của đối thủ. "
            "Kết quả hòa giúp kỳ thủ 20 tuổi người Uzbekistan Javokhir Sindarov duy trì cách biệt 5,0 đối đầu 3,0, chỉ cần thêm 2,5 điểm trong sáu ván cuối để lên ngôi."
        ),
        "source": "The Guardian Sport / FIDE",
        "news_source": "THE GUARDIAN / FIDE",
        "credit": "FIDE",
        "voice_preset": "primary",
        "sentence_charts": {
            "3": {
                "kind": "stat_bars",
                "kicker": "GIẢI VÔ ĐỊCH CỜ VUA THẾ GIỚI 2026",
                "title": "Cục diện sau 8 trên 14 ván cờ tiêu chuẩn",
                "unit": "Mục tiêu vô địch: 7,5 điểm",
                "items": [
                    {"label": "Javokhir Sindarov (Uzbekistan)", "value": 5.0, "display": "5,0 điểm (Cần thêm 2,5)", "highlight": True},
                    {"label": "D. Gukesh (Ấn Độ - ĐKVĐ)", "value": 3.0, "display": "3,0 điểm (Bị dẫn 2 điểm)", "color": "linear-gradient(90deg, #F59E0B, #B45309)"},
                ],
            },
        },
        "slots": [
            _slot("title", 0, [_ddgs("Javokhir Sindarov chess FIDE 2026"), _ddgs("Gukesh Dommaraju chess FIDE 2026")], "FIDE", "Gukesh hòa ván 8 trước Sindarov"),
            _slot("sentence", 1, [_ddgs("Gukesh Sindarov World Chess Championship Geneva"), _ddgs("chess board tournament classical")], "FIDE", "Ván 8 kết thúc hòa sau 41 nước"),
            _slot("sentence", 2, [_ddgs("Gukesh Dommaraju thinking chess board"), _ddgs("Javokhir Sindarov chess player")], "FIDE", "Gukesh thử khai cuộc mới nhưng bất thành"),
            _slot("sentence", 3, [_ddgs("Javokhir Sindarov Uzbekistan chess"), _ddgs("FIDE World Chess Championship 2026 stage")], "FIDE", "Sindarov dẫn 5,0 - 3,0 và chỉ cần thêm 2,5 điểm"),
        ],
    },
    {
        "id": 14,
        "group": "GOLF QUỐC TẾ",
        "title": "Tiger Woods đánh 77 gậy trong ngày tái xuất sau 867 ngày vắng bóng tại Hero World Challenge",
        "summary": (
            "Người hâm mộ golf toàn cầu vừa chứng kiến khoảnh khắc xúc động, khi huyền thoại Tiger Woods trở lại thi đấu tại Hero World Challenge sau đúng 867 ngày nghỉ dưỡng thương. "
            "Ở tuổi 50, Siêu hổ hoàn thành vòng mở màn với 77 gậy dương 5, tạm đứng cuối nhóm 20 tay golf và kém người dẫn đầu Matt Fitzpatrick tới 12 gậy. "
            "Dù còn thiếu cảm giác ở hố cuối, Tiger Woods vẫn cho thấy sức mạnh đáng nể với cú phát bóng xa nhất ngày đạt 361 yard và khẳng định thể trạng hoàn toàn ổn định."
        ),
        "source": "BBC Sport / Sky Sports / The Guardian",
        "news_source": "BBC SPORT / SKY SPORTS",
        "credit": "BBC Sport / Sky Sports",
        "voice_preset": "secondary",
        "sentence_charts": {
            "1": {
                "kind": "hud_kpi_card",
                "badge": "HERO WORLD CHALLENGE 2026",
                "big_value": "867 NGÀY",
                "label": "Tiger Woods trở lại thi đấu ở tuổi 50",
                "sub": "Đánh 77 gậy (+5) nhưng vẫn phát bóng xa nhất ngày: 361 yard",
                "exit_fx": "fold_vertical",
            },
            "3": {
                "kind": "editorial_quote",
                "kicker": "PHÁT BIỂU SAU VÒNG MỞ MÀN",
                "title": "Tiger Woods lạc quan hướng tới các vòng sau",
                "quote": "Tôi cảm thấy thể lực hoàn toàn ổn định. Càng thi đấu nhiều, cảm giác gậy của tôi sẽ càng sắc bén hơn qua từng vòng đấu.",
                "author": "Tiger Woods",
                "role": "Chủ nhân 15 danh hiệu Major",
                "source_tag": "BBC SPORT",
                "is_portrait": False,
            },
        },
        "slots": [
            _slot("title", 0, [_url(BBC_TIGER_1), _url(SKY_TIGER_1)], "BBC Sport / Sky Sports", "Tiger Woods tái xuất sau 867 ngày"),
            _slot("sentence", 1, [_url(BBC_TIGER_2), _url(SKY_TIGER_1)], "BBC Sport", "Tiger Woods trở lại tại Hero World Challenge"),
            _slot("sentence", 2, [_url(SKY_TIGER_1), _ddgs("Matt Fitzpatrick golf Hero World Challenge")], "Sky Sports", "Woods đánh 77 gậy (+5), xếp sau Fitzpatrick"),
            _slot("sentence", 3, [_url(BBC_TIGER_1), _url(BBC_TIGER_2)], "BBC Sport", "Cú phát bóng 361 yard và chia sẻ sau vòng 1"),
        ],
    },
    {
        "id": 15,
        "group": "SNOOKER QUỐC TẾ",
        "title": "Snooker UK Championship: Judd Trump thắng thuyết phục 6-2 để hẹn đại chiến Ronnie O'Sullivan",
        "summary": (
            "Giải vô địch Snooker Anh Quốc 2026 tại thành phố York đang tiến vào giai đoạn kịch tính nhất, khi hai tay cơ hàng đầu sớm thiết lập màn đại chiến tại vòng tứ kết. "
            "Cựu vô địch thế giới Judd Trump trình diễn phong độ đỉnh cao với những đường cơ chuẩn xác, qua đó đánh bại Joe O'Connor 6-2 ở vòng 16 tay cơ. "
            "Thử thách kế tiếp của Judd Trump sẽ là tượng đài Ronnie O'Sullivan, trong khi cựu vô địch Mark Allen cũng ghi tên vào tứ kết sau chiến thắng 6-4 trước John Higgins."
        ),
        "source": "BBC Sport / Sky Sports",
        "news_source": "BBC SPORT / SKY SPORTS",
        "credit": "BBC Sport / Sky Sports",
        "voice_preset": "primary",
        "sentence_charts": {
            "2": {
                "kind": "match_scoreboard",
                "league": "UK CHAMPIONSHIP 2026 • VÒNG 1/8",
                "title": "Kết quả ấn tượng đưa các ngôi sao vào tứ kết",
                "venue": "YORK BARBICAN",
                "status": "ĐÃ XÁC ĐỊNH TỨ KẾT",
                "home": {"name": "Judd Trump", "score": 6, "color": "#00E5FF", "note": "Thắng Joe O'Connor"},
                "away": {"name": "Joe O'Connor", "score": 2, "color": "#94A3B8", "note": "Gặp O'Sullivan ở tứ kết"},
                "events": [
                    {"minute": "Vòng 1/8", "player": "Mark Allen 6–4 John Higgins", "team": "Allen gặp Zhang Anda"},
                    {"minute": "Tứ kết tâm điểm", "player": "Judd Trump vs Ronnie O'Sullivan", "team": "Ngày 04/12"},
                ],
            },
        },
        "slots": [
            _slot("title", 0, [_ddgs("Judd Trump UK Championship snooker 2026"), _url(BBC_ALLEN_1)], "BBC Sport / Sky Sports", "Judd Trump thắng 6-2 hẹn gặp Ronnie O'Sullivan"),
            _slot("sentence", 1, [_ddgs("York Barbican UK Championship snooker arena"), _ddgs("Ronnie O'Sullivan snooker 2026")], "BBC Sport", "UK Championship bước vào vòng tứ kết"),
            _slot("sentence", 2, [_ddgs("Judd Trump snooker cue action"), _ddgs("Joe O'Connor snooker player")], "Sky Sports", "Judd Trump đánh bại Joe O'Connor 6-2"),
            _slot("sentence", 3, [_url(BBC_ALLEN_1), _url(BBC_ALLEN_2)], "BBC Sport", "Mark Allen thắng John Higgins 6-4"),
        ],
    },
    {
        "id": 16,
        "group": "BÓNG RỔ NBA",
        "title": "NBA rúng động: Sacramento Kings sa thải HLV Doug Christie sau khởi đầu 2 thắng - 19 thua",
        "summary": (
            "Giải bóng rổ nhà nghề Mỹ NBA vừa chứng kiến quyết định sa thải huấn luyện viên đầu tiên của mùa giải, sau chuỗi phong độ thảm họa tại Sacramento Kings. "
            "Ban lãnh đạo đội bóng quyết định chấm dứt hợp đồng với HLV Doug Christie ngay sau thất bại 101-116 trước Phoenix Suns. "
            "Thành tích 2 trận thắng và 19 trận thua hiện tại chính là màn khởi đầu tệ hại nhất trong lịch sử câu lạc bộ, buộc trợ lý kỳ cựu Mike Woodson phải lên nắm quyền tạm thời."
        ),
        "source": "ESPN",
        "news_source": "ESPN",
        "credit": "Getty Images",
        "voice_preset": "secondary",
        "sentence_charts": {
            "3": {
                "kind": "hud_kpi_card",
                "badge": "KHỞI ĐẦU TỆ NHẤT LỊCH SỬ CLB",
                "big_value": "2 – 19",
                "label": "Thành tích của Sacramento Kings mùa 2026–2027",
                "sub": "Đứng bét bảng NBA • Mike Woodson lên làm HLV tạm quyền",
                "exit_fx": "slide_left_blur",
            },
        },
        "slots": [
            _slot("title", 0, [_ddgs("Doug Christie Sacramento Kings coach"), _ddgs("Sacramento Kings NBA game 2026")], "Getty Images", "Sacramento Kings sa thải HLV Doug Christie"),
            _slot("sentence", 1, [_ddgs("Sacramento Kings bench NBA court"), _ddgs("Doug Christie NBA coach sideline")], "Getty Images", "Quyết định sa thải đầu tiên của NBA mùa giải"),
            _slot("sentence", 2, [_ddgs("Sacramento Kings vs Phoenix Suns NBA"), _ddgs("Golden 1 Center Sacramento Kings")], "Getty Images", "Thất bại 101-116 trước Phoenix Suns là giọt nước tràn ly"),
            _slot("sentence", 3, [_ddgs("Mike Woodson NBA basketball coach"), _ddgs("Sacramento Kings players huddle")], "Getty Images", "Trợ lý Mike Woodson tạm quyền sau chuỗi 2-19"),
        ],
    },

    # ═══════════════ CỤM 2: THỂ THAO VIỆT NAM & KHU VỰC (17–24) ═══════════════
    {
        "id": 17,
        "group": "BÓNG ĐÁ CHÂU Á",
        "title": "Campuchia làm nên lịch sử khi Phnom Penh Crown giành vé vào vòng 1/8 Cúp C2 châu Á",
        "summary": (
            "Bóng đá Campuchia vừa tạo nên cột mốc lịch sử chói lọi ở đấu trường châu lục, khi câu lạc bộ Phnom Penh Crown chính thức vượt qua vòng bảng Cúp C2 châu Á. "
            "Dù để thua Gangwon FC 0-2 trên sân nhà tối 3 tháng 12, đại diện Campuchia vẫn kết thúc với 9 điểm để giữ vững ngôi nhì bảng H nhờ kết quả có lợi ở cặp đấu cùng giờ. "
            "Tám đội khu vực phía Đông đi tiếp gồm bốn đại diện Đông Nam Á là Persib, Lion City Sailors, BG Pathum United và Phnom Penh Crown, còn Thể Công Viettel dừng bước ở đáy bảng E."
        ),
        "source": "Tuổi Trẻ",
        "news_source": "TUỔI TRẺ",
        "credit": "AFC",
        "voice_preset": "primary",
        "sentence_charts": {
            "3": {
                "kind": "stat_bars",
                "kicker": "AFC CHAMPIONS LEAGUE TWO • KHU VỰC ĐÔNG",
                "title": "4 đại diện Đông Nam Á góp mặt ở vòng 1/8",
                "unit": "Việt Nam: Thể Công Viettel bị loại",
                "items": [
                    {"label": "Phnom Penh Crown (Campuchia)", "value": 9, "display": "9 điểm — Lần đầu vào vòng 1/8", "highlight": True},
                    {"label": "Persib Bandung (Indonesia)", "value": 12, "display": "Đi tiếp (Nhất bảng Thể Công Viettel)", "color": "linear-gradient(90deg, #22C55E, #16A34A)"},
                    {"label": "BG Pathum United (Thái Lan)", "value": 11, "display": "Đi tiếp vào vòng 1/8", "color": "linear-gradient(90deg, #38BDF8, #0284C7)"},
                    {"label": "Lion City Sailors (Singapore)", "value": 10, "display": "Đi tiếp vào vòng 1/8", "color": "linear-gradient(90deg, #38BDF8, #0284C7)"},
                ],
            },
        },
        "slots": [
            _slot("title", 0, [_url(TT_PPC_1), _url(TT_PPC_FULL_2)], "AFC", "Phnom Penh Crown tạo kỳ tích lịch sử cho bóng đá Campuchia"),
            _slot("sentence", 1, [_url(TT_PPC_FULL_2), _ddgs("Morodok Techo Stadium Cambodia football")], "AFC", "Phnom Penh Crown lần đầu vào vòng 1/8 Cúp C2 châu Á"),
            _slot("sentence", 2, [_url(TT_GANGWON), _url(TT_PPC_1)], "AFC", "Thắng ba trận đầu và giữ ngôi nhì bảng H với 9 điểm"),
            _slot("sentence", 3, [_ddgs("AFC Champions League Two Persib Lion City Sailors"), _ddgs("Thể Công Viettel AFC Champions League Two")], "AFC", "Bốn đại diện Đông Nam Á đi tiếp, Thể Công Viettel bị loại"),
        ],
    },
    {
        "id": 18,
        "group": "BÓNG ĐÁ VIỆT NAM",
        "title": "FIFA công bố hai tuyển thủ U17 Việt Nam đạt tốc độ 33,8 km/h, tiệm cận nhóm nhanh nhất World Cup",
        "summary": (
            "Dữ liệu kỹ thuật chính thức do FIFA vừa công bố từ World Cup U17 năm 2026, mang đến tín hiệu rất đáng khích lệ về nền tảng tốc độ của cầu thủ trẻ Việt Nam. "
            "Hai gương mặt Chu Ngọc Nguyễn Lực và Nguyễn Mạnh Cường cùng đạt vận tốc tối đa 33,8 kilômét một giờ, ngang ngửa các đối thủ hàng đầu đến từ Mali, Bỉ và Nhật Bản. "
            "Đáng chú ý, thông số này đạt gần 90% tốc độ tối đa của Kylian Mbappé, bên cạnh dấu ấn 48 đường chuyền xuyên tuyến thành công của Mạnh Cường ở vòng bảng."
        ),
        "source": "Tuổi Trẻ",
        "news_source": "TUỔI TRẺ",
        "credit": "FIFA",
        "voice_preset": "secondary",
        "sentence_charts": {
            "2": {
                "kind": "stat_bars",
                "kicker": "BÁO CÁO KỸ THUẬT FIFA 2026",
                "title": "So sánh tốc độ bứt phá tối đa tại World Cup",
                "unit": "Đơn vị: km/h",
                "items": [
                    {"label": "Kylian Mbappé (World Cup ĐTQG)", "value": 37.6, "display": "37,6 km/h", "color": "linear-gradient(90deg, #F59E0B, #D97706)"},
                    {"label": "Preben Blondeel (U17 Bỉ)", "value": 34.2, "display": "34,2 km/h", "color": "linear-gradient(90deg, #64748B, #475569)"},
                    {"label": "Chu Ngọc Nguyễn Lực (U17 VN)", "value": 33.8, "display": "33,8 km/h (Nhanh nhất trận Mali)", "highlight": True},
                    {"label": "Nguyễn Mạnh Cường (U17 VN)", "value": 33.8, "display": "33,8 km/h (48 chuyền xuyên tuyến)", "highlight": True},
                ],
            },
        },
        "slots": [
            _slot("title", 0, [_url(TT_NGUYENLUC), _url(TT_MANHCUONG)], "FIFA", "Hai tuyển thủ U17 Việt Nam đạt tốc độ 33,8 km/h"),
            _slot("sentence", 1, [_url(TT_MANHCUONG), _url(DT_SYBACH_U17)], "FIFA / Dân Trí", "Báo cáo FIFA ghi nhận tốc độ của U17 Việt Nam"),
            _slot("sentence", 2, [_url(TT_NGUYENLUC), _ddgs("Vietnam U17 Belgium Mali match")], "FIFA", "Nguyễn Lực và Mạnh Cường đạt 33,8 km/h"),
            _slot("sentence", 3, [_url(DT_SYBACH_U17), _url(TT_MANHCUONG)], "Dân Trí / FIFA", "Tiệm cận tốc độ Mbappe và 48 đường chuyền xuyên tuyến"),
        ],
    },
    {
        "id": 19,
        "group": "BÓNG ĐÁ CHÂU Á",
        "title": "Hàn Quốc chính thức bổ nhiệm HLV Roberto Moreno chạm trán tuyển Việt Nam tại Asian Cup 2027",
        "summary": (
            "Liên đoàn Bóng đá Hàn Quốc vừa chính thức ký hợp đồng dài hạn với chiến lược gia Tây Ban Nha Roberto Moreno, bổ nhiệm ông làm huấn luyện viên trưởng đội tuyển quốc gia. "
            "Nhà cầm quân từng dẫn dắt tuyển Tây Ban Nha được giao nhiệm vụ quan trọng, nhằm giúp bóng đá xứ kim chi chinh phục chức vô địch Asian Cup 2027 tại Saudi Arabia. "
            "Theo kết quả bốc thăm, đội tuyển Hàn Quốc của tân HLV Roberto Moreno sẽ nằm chung bảng E và trực tiếp đối đầu đội tuyển Việt Nam của HLV Kim Sang Sik."
        ),
        "source": "Dân Trí",
        "news_source": "DÂN TRÍ",
        "credit": "Yonhap / VFF",
        "voice_preset": "primary",
        "sentence_charts": {
            "3": {
                "kind": "split_contrast",
                "kicker": "BẢNG E • ASIAN CUP 2027",
                "title": "Cuộc đấu trí trên băng ghế chỉ đạo Hàn Quốc – Việt Nam",
                "subtitle": "Chung bảng với UAE & Yemen",
                "center_tag": "ĐẤU TRÍ",
                "left": {
                    "badge": "TÂN HLV HÀN QUỐC",
                    "title": "Roberto Moreno",
                    "value": "ĐẾN HẾT 2027",
                    "note": "Cựu HLV tuyển Tây Ban Nha nhận chỉ tiêu vô địch Asian Cup 2027.",
                },
                "right": {
                    "badge": "HLV ĐT VIỆT NAM",
                    "title": "Kim Sang Sik",
                    "value": "ĐỐI ĐẦU QUÊ HƯƠNG",
                    "note": "Dẫn dắt tuyển Việt Nam tái ngộ đội bóng quê hương ở vòng bảng.",
                },
            },
        },
        "slots": [
            _slot("title", 0, [_url(DT_MORENO_1), _url(DT_MORENO_2)], "Yonhap", "Hàn Quốc bổ nhiệm HLV Roberto Moreno"),
            _slot("sentence", 1, [_url(DT_MORENO_2), _ddgs("Roberto Moreno coach Spain football")], "Yonhap / Getty Images", "KFA ký hợp đồng dài hạn với Roberto Moreno"),
            _slot("sentence", 2, [_url(DT_MORENO_1), _ddgs("South Korea national football team 2026")], "Yonhap", "Mục tiêu vô địch Asian Cup 2027"),
            _slot("sentence", 3, [_url(DT_KIM), _url(DT_MORENO_2)], "VFF / Yonhap", "Hàn Quốc chung bảng E với tuyển Việt Nam của HLV Kim Sang Sik"),
        ],
    },
    {
        "id": 20,
        "group": "ĐẠI HỘI THỂ THAO TOÀN QUỐC",
        "title": "Đại hội Thể thao toàn quốc 2026: Đoàn TP.HCM chạm mốc 154 huy chương vàng, nới rộng cách biệt",
        "summary": (
            "Cuộc đua trên bảng tổng sắp huy chương Đại hội Thể thao toàn quốc lần thứ 10, đang chứng kiến sự bứt phá mạnh mẽ của đoàn chủ nhà TP.HCM. "
            "Tính đến hết ngày 3 tháng 12, TP.HCM đã giành được 154 huy chương vàng trong tổng số 433 huy chương các loại, nới rộng khoảng cách lên 29 huy chương vàng so với đoàn Hà Nội. "
            "Đoàn Quân đội giữ chắc hạng ba với 65 huy chương vàng, xếp trên Công an nhân dân và Hải Phòng cùng đạt 45 huy chương vàng, trong khi bốn đoàn vẫn chưa có huy chương vàng nào."
        ),
        "source": "Tuổi Trẻ",
        "news_source": "TUỔI TRẺ",
        "credit": "Tuổi Trẻ / Thanh Niên",
        "voice_preset": "secondary",
        "sentence_charts": {
            "2": {
                "kind": "stat_bars",
                "kicker": "BẢNG TỔNG SẮP ĐẠI HỘI TDTT TOÀN QUỐC 2026",
                "title": "Top 5 đoàn dẫn đầu tính đến hết ngày 03/12",
                "unit": "Đơn vị: Huy chương Vàng",
                "items": [
                    {"label": "1. TP. Hồ Chí Minh (Tổng 433 HC)", "value": 154, "display": "154 HCV (+29)", "highlight": True},
                    {"label": "2. Hà Nội (Tổng 328 HC)", "value": 125, "display": "125 HCV", "color": "linear-gradient(90deg, #38BDF8, #0284C7)"},
                    {"label": "3. Quân đội", "value": 65, "display": "65 HCV", "color": "linear-gradient(90deg, #22C55E, #16A34A)"},
                    {"label": "4. Công an nhân dân (30 HCB)", "value": 45, "display": "45 HCV", "color": "linear-gradient(90deg, #F59E0B, #D97706)"},
                    {"label": "5. Hải Phòng (25 HCB)", "value": 45, "display": "45 HCV", "color": "linear-gradient(90deg, #64748B, #475569)"},
                ],
            },
        },
        "slots": [
            _slot("title", 0, [_url(TT_DH_TRACK_1), _url(TT_DH_TRACK_2)], "Tuổi Trẻ", "Bảng tổng sắp huy chương Đại hội Thể thao toàn quốc"),
            _slot("sentence", 1, [_url(TT_DH_TRACK_2), _url(TN_DH_SWIM)], "Tuổi Trẻ / Thanh Niên", "Đoàn TP.HCM bứt phá trên bảng tổng sắp"),
            _slot("sentence", 2, [_url(TN_DH_SWIM), _url(TT_DH_TRACK_1)], "Thanh Niên / Tuổi Trẻ", "TP.HCM đạt 154 HCV bỏ xa Hà Nội 29 HCV"),
            _slot("sentence", 3, [_url(TT_BC_NAM_1), _url(TT_DH_TRACK_2)], "Đức Khuê / Tuổi Trẻ", "Quân đội, CAND và Hải Phòng bám đuổi nhóm đầu"),
        ],
    },
    {
        "id": 21,
        "group": "BÓNG CHUYỀN VIỆT NAM",
        "title": "Bóng chuyền nữ TP.HCM tạo địa chấn thắng Ninh Bình 3-1 tại Đại hội Thể thao toàn quốc",
        "summary": (
            "Đội tuyển bóng chuyền nữ TP.HCM vừa tạo nên bất ngờ lớn nhất vòng bảng, tại môn bóng chuyền trong nhà ở Đại hội Thể thao toàn quốc năm 2026. "
            "Trước ứng viên vô địch được đánh giá cao hơn là Ninh Bình, các cô gái chủ nhà thi đấu quật cường để giành thắng lợi 3-1 với các tỷ số 25-22, 23-25, 25-14 và 25-17. "
            "Chiến thắng vang dội này giúp bóng chuyền nữ TP.HCM độc chiếm ngôi nhất bảng C với thành tích toàn thắng, tạo đà tâm lý cực tốt trước vòng đấu loại trực tiếp."
        ),
        "source": "Tuổi Trẻ / Thể Thao Văn Hóa",
        "news_source": "TUỔI TRẺ / THỂ THAO VĂN HÓA",
        "credit": "Đức Khuê",
        "voice_preset": "primary",
        "sentence_charts": {
            "2": {
                "kind": "match_scoreboard",
                "league": "BÓNG CHUYỀN NỮ • ĐẠI HỘI TOÀN QUỐC 2026",
                "title": "TP.HCM tạo địa chấn trước ứng viên Ninh Bình",
                "venue": "NHÀ THI ĐẤU RẠCH MIỄU",
                "status": "TOÀN THẮNG BẢNG C",
                "home": {"name": "Nữ TP.HCM", "score": 3, "color": "#00E5FF", "note": "Nhất bảng C"},
                "away": {"name": "Nữ Ninh Bình", "score": 1, "color": "#F59E0B", "note": "Thất bại bất ngờ"},
                "events": [
                    {"minute": "Set 1–2", "player": "25–22 và 23–25", "team": "Cân bằng 1–1"},
                    {"minute": "Set 3", "player": "25–14", "team": "TP.HCM bứt phá"},
                    {"minute": "Set 4", "player": "25–17", "team": "Khép lại địa chấn"},
                ],
            },
        },
        "slots": [
            _slot("title", 0, [_url(TT_BC_NU_1), _url(TT_BC_NU_2)], "Đức Khuê", "Bóng chuyền nữ TP.HCM thắng sốc Ninh Bình 3-1"),
            _slot("sentence", 1, [_url(TT_BC_NU_2), _url(TT_BC_NU_3)], "Đức Khuê", "Địa chấn tại nhà thi đấu Rạch Miễu"),
            _slot("sentence", 2, [_url(TT_BC_NU_3), _url(TT_BC_NU_1)], "Đức Khuê", "TP.HCM thắng 3-1 với hai set cuối 25-14 và 25-17"),
            _slot("sentence", 3, [_url(TT_BC_NAM_1), _url(TT_BC_NU_2)], "Đức Khuê", "Nữ TP.HCM toàn thắng 3 trận đứng nhất bảng C"),
        ],
    },
    {
        "id": 22,
        "group": "ĐIỀN KINH VIỆT NAM",
        "title": "Tượng đài điền kinh Quách Thị Lan chính thức giải nghệ sau 16 năm thi đấu đỉnh cao",
        "summary": (
            "Đường chạy điền kinh Việt Nam vừa chứng kiến giây phút chia tay đầy xúc động của chân chạy kỳ cựu Quách Thị Lan, sau khi cô hoàn thành nội dung thi đấu tại Đại hội toàn quốc. "
            "Khép lại hành trình 16 năm cống hiến, vận động viên sinh năm 1995 vẫn kịp ghi dấu ấn bằng tấm huy chương vàng 400 mét rào nữ, cùng huy chương bạc tiếp sức hỗn hợp trên sân Thống Nhất. "
            "Rời đường đua đỉnh cao, Quách Thị Lan sẽ chuyển sang công tác huấn luyện nhằm truyền lại kinh nghiệm cho thế hệ vận động viên kế cận của điền kinh Việt Nam."
        ),
        "source": "VnExpress",
        "news_source": "VNEXPRESS",
        "credit": "AFP / Đức Đồng",
        "voice_preset": "secondary",
        "sentence_charts": {
            "2": {
                "kind": "hud_kpi_card",
                "badge": "TƯỢNG ĐÀI ĐIỀN KINH VIỆT NAM",
                "big_value": "16 NĂM",
                "label": "Sự nghiệp đỉnh cao của Quách Thị Lan",
                "sub": "Chia tay đẹp bằng HCV 400m rào nữ tại Đại hội 2026",
                "exit_fx": "slide_left_blur",
            },
            "3": {
                "kind": "editorial_quote",
                "kicker": "CHƯƠNG MỚI SỰ NGHIỆP",
                "title": "Chuyển sang công tác huấn luyện",
                "quote": "Quách Thị Lan khép lại hành trình thi đấu chuyên nghiệp với bảng vàng châu Á, SEA Games và Đại hội toàn quốc để dìu dắt lứa trẻ.",
                "author": "Quách Thị Lan",
                "role": "HCV ASIAD & ĐKVĐ 400m rào Đại hội 2026",
                "source_tag": "VNEXPRESS",
                "is_portrait": False,
            },
        },
        "slots": [
            _slot("title", 0, [_url(VNE_QTL_2), _url(VNE_QTL_1)], "Đức Đồng / AFP", "Quách Thị Lan giải nghệ sau 16 năm"),
            _slot("sentence", 1, [_url(VNE_QTL_1), _url(VNE_QTL_COVER)], "AFP", "Quách Thị Lan chia tay đường chạy tại sân Thống Nhất"),
            _slot("sentence", 2, [_url(VNE_QTL_2), _url(VNE_QTL_1)], "Đức Đồng / AFP", "Đoạt HCV 400m rào nữ và HCB tiếp sức"),
            _slot("sentence", 3, [_url(VNE_QTL_COVER), _url(VNE_QTL_2)], "AFP / Đức Đồng", "Chuyển sang công tác huấn luyện truyền lửa cho thế hệ trẻ"),
        ],
    },
    {
        "id": 23,
        "group": "VÕ THUẬT VIỆT NAM",
        "title": "Dấu mốc lịch sử của MMA Việt Nam: 83 võ sĩ lần đầu tranh 10 bộ huy chương Đại hội toàn quốc",
        "summary": (
            "Ngày 3 tháng 12 đánh dấu bước ngoặt lịch sử cho phong trào võ thuật tổng hợp Việt Nam, khi môn MMA lần đầu tiên chính thức tranh huy chương tại Đại hội Thể thao toàn quốc. "
            "Tại Nhà thi đấu Quân khu 7, 83 võ sĩ xuất sắc trên cả nước bước vào cuộc đua giành 10 bộ huy chương ở cả hai nội dung hiện đại và truyền thống. "
            "Sự kiện quy tụ nhiều nhà vô địch khu vực như Quàng Văn Minh và Trần Ngọc Lượng, khẳng định vị thế mới của MMA sau sáu năm thành lập Liên đoàn."
        ),
        "source": "Tuổi Trẻ",
        "news_source": "TUỔI TRẺ",
        "credit": "Thanh Định",
        "voice_preset": "primary",
        "sentence_charts": {
            "2": {
                "kind": "hud_kpi_card",
                "badge": "DẤU MỐC LỊCH SỬ MMA VIỆT NAM",
                "big_value": "83 VÕ SĨ",
                "label": "Tranh 10 bộ huy chương chính thức đầu tiên",
                "sub": "Nhà thi đấu Quân khu 7 (TP.HCM) • MMA hiện đại & truyền thống",
                "exit_fx": "collapse_down",
            },
        },
        "slots": [
            _slot("title", 0, [_url(TT_MMA_1), _url(TT_MMA_2)], "Thanh Định", "MMA Việt Nam lần đầu vào Đại hội toàn quốc"),
            _slot("sentence", 1, [_url(TT_MMA_3), _url(TT_MMA_2)], "Thanh Định", "Nhà thi đấu Quân khu 7 tổ chức môn MMA"),
            _slot("sentence", 2, [_url(TT_MMA_2), _url(TT_MMA_1)], "Thanh Định", "83 võ sĩ tranh 10 bộ huy chương MMA"),
            _slot("sentence", 3, [_url(TT_MMA_1), _url(TT_MMA_3)], "Thanh Định", "6 năm phát triển từ LION Championship tới Đại hội"),
        ],
    },
    {
        "id": 24,
        "group": "BÓNG ĐÁ KHU VỰC",
        "title": "HLV Park Hang-seo gửi thư riêng tới Chủ tịch Madam Pang, thúc đẩy đưa VAR vào Thai League 2",
        "summary": (
            "HLV Park Hang-seo vừa tạo nên sức ảnh hưởng đặc biệt tại bóng đá Thái Lan, sau khi ông gửi một bức thư riêng tới Chủ tịch Liên đoàn Bóng đá Thái Lan Madam Pang. "
            "Với tư cách huấn luyện viên câu lạc bộ Kanchanaburi Power, chiến lược gia người Hàn Quốc đề xuất đưa công nghệ VAR trở lại giải hạng Nhì Thái Lan để đảm bảo công bằng. "
            "Chỉ ít ngày sau bức thư tâm huyết này, Madam Pang đã chính thức thông qua quyết định áp dụng VAR cho Thai League 2 ngay từ giai đoạn lượt về mùa giải 2026-2027."
        ),
        "source": "Thanh Niên / Dân Trí",
        "news_source": "THANH NIÊN / DÂN TRÍ",
        "credit": "Ngọc Linh / FAT",
        "voice_preset": "secondary",
        "sentence_charts": {
            "2": {
                "kind": "editorial_quote",
                "kicker": "THƯ ĐỀ XUẤT GỬI LIÊN ĐOÀN BÓNG ĐÁ THÁI LAN",
                "title": "Dấu ấn của HLV Park Hang-seo tại Thái Lan",
                "quote": "Giải hạng Nhì Thái Lan cần sớm áp dụng công nghệ VAR để bảo vệ tính công bằng và nâng tầm chất lượng chuyên môn cho các đội bóng.",
                "author": "HLV Park Hang-seo",
                "role": "Thuyền trưởng CLB Kanchanaburi Power",
                "source_tag": "THANH NIÊN",
                "is_portrait": False,
            },
        },
        "slots": [
            _slot("title", 0, [_url(TN_PARK), _url(DT_MADAMPANG)], "Ngọc Linh / FAT", "HLV Park Hang-seo gửi thư cho Madam Pang"),
            _slot("sentence", 1, [_url(DT_MADAMPANG), _url(DT_PARK_THAI)], "FAT / Kanchanaburi Power FC", "Ông Park viết thư riêng gửi Chủ tịch Madam Pang"),
            _slot("sentence", 2, [_url(DT_PARK_THAI), _url(TN_PARK)], "Kanchanaburi Power FC", "Đề xuất khôi phục VAR tại Thai League 2"),
            _slot("sentence", 3, [_url(TN_PARK), _url(DT_MADAMPANG)], "Ngọc Linh / FAT", "Madam Pang phê duyệt áp dụng VAR từ lượt về"),
        ],
    },

    # ═══════════════ MỤC 25: CÁC TIN THỂ THAO KHÁC (100% GIỌNG NỮ NGỌC HUYỀN) ═══════════════
    {
        "id": 25,
        "group": "CÁC TIN THỂ THAO KHÁC",
        "title": "Điểm nhanh các tin thể thao đáng chú ý khác",
        "summary": (
            "Đội tuyển Futsal Việt Nam đã chính thức hội quân 20 cầu thủ cùng HLV Diego Giustozzi tại TP.HCM, trước khi lên đường sang Croatia vào tối nay 4 tháng 12 để dự giải giao hữu quốc tế. "
            "Trước vòng 10 V-League lúc 18 giờ hôm nay giữa CLB Công an TP.HCM và Thép Xanh Nam Định, tiền đạo Nguyễn Xuân Son đã theo chân đội bóng vào Nam, mở ra cơ hội tái xuất sân cỏ sớm hơn dự kiến. "
            "Ở bóng đá nữ, trung vệ Chương Thị Kiều bình phục ấn tượng sau phẫu thuật đầu gối, góp công giúp câu lạc bộ nữ TP.HCM giành huy chương vàng Đại hội toàn quốc. "
            "Tại lễ trao giải V-League tháng 11, ngoại binh Luiz Guilherme của Sông Lam Nghệ An lập cú đúp Cầu thủ xuất sắc nhất và Bàn thắng đẹp nhất. "
            "Cùng lúc, Thép Xanh Nam Định và HLV Vũ Hồng Việt lần lượt nhận danh hiệu câu lạc bộ và huấn luyện viên xuất sắc nhất tháng. "
            "Từ ngày 10 đến 13 tháng 12, Giải Pickleball APP Asia Ho Chi Minh City Open 2026 sẽ khởi tranh với hơn 1500 vận động viên tranh tổng thưởng 50000 USD, quy tụ Lý Hoàng Nam và Trịnh Linh Giang. "
            "Trong khi đó, truyền thông Trung Quốc nhận định HLV Kim Sang Sik có cơ sở đề xuất đãi ngộ cao hơn, khi đàm phán gia hạn hợp đồng cùng VFF. "
            "Trên đường đua Công thức 1 trước chặng hạ màn Abu Dhabi, khi Red Bull và McLaren hòa nhau 456 điểm, Lewis Hamilton đề nghị Ferrari lập quy tắc nội bộ năm 2027 để tránh va chạm với Charles Leclerc. "
            "Tại Mỹ, Tổng thống Donald Trump vừa ký lệnh ân xá truy tặng cho cố huyền thoại quyền anh hạng nặng Joe Louis, khép lại tranh cãi thuế kéo dài nhiều thập kỷ. "
            "Ở điền kinh và võ thuật quốc tế, kỷ lục gia marathon dưới hai giờ Sabastian Sawe bị gãy xương chày cả hai chân do quá tải, còn nữ võ sĩ Nhật Bản Panchan Rina giải nghệ sau bê bối đánh bạn trai. "
            "Bên cạnh đó, ngôi sao bóng bầu dục Pháp Louis Bielle-Biarrey gãy chân nghỉ Six Nations, còn Cúp Nhà vua Tây Ban Nha chứng kiến Sevilla thắng 8-1 trong khi Getafe thua sốc Real Ávila 0-1."
        ),
        "source": "Nhân Dân / Thanh Niên / VnExpress / Dân Trí / BBC Sport",
        "news_source": "NHÂN DÂN / THANH NIÊN / BBC",
        "credit": "CLB Nam Định / Thanh Niên / AFP / BBC",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(TN_XUANSON), _url(TN_NAMDINH_VLG)], "CLB Nam Định", "Điểm nhanh tin thể thao đáng chú ý khác"),
            _slot("sentence", 1, [_ddgs("Đội tuyển Futsal Việt Nam Diego Giustozzi 2026"), _ddgs("futsal Vietnam national team training")], "VFF", "Tuyển Futsal Việt Nam hội quân lên đường sang Croatia"),
            _slot("sentence", 2, [_url(DT_XUANSON_2), _url(TN_XUANSON)], "Thành Đông / CLB Nam Định", "Nguyễn Xuân Son sẵn sàng tái xuất cùng Nam Định"),
            _slot("sentence", 3, [_url(TN_KTK_1), _url(TN_KTK_2)], "Thanh Niên", "Chương Thị Kiều trở lại ấn tượng cùng CLB nữ TP.HCM"),
            _slot("sentence", 4, [_url(TN_NAMDINH_VLG), _ddgs("Luiz Guilherme SLNA V-League 2026")], "CLB Nam Định / FPT Play", "Luiz Guilherme giành cú đúp giải V-League tháng 11"),
            _slot("sentence", 5, [_url("https://cdn2.tuoitre.vn/471584752817336320/2026/10/31/ngoc-son-2-17934598780731642696840.jpeg"), _ddgs("Thép Xanh Nam Định V-League 2026")], "TXNĐ", "Nam Định và HLV Vũ Hồng Việt xuất sắc nhất tháng 11"),
            _slot("sentence", 6, [_url(TN_PICKLE_1), _url(TN_PICKLE_2)], "BTC APP Asia", "Giải Pickleball APP Asia HCMC Open 2026 thưởng 50000 USD"),
            _slot("sentence", 7, [_url(DT_KIM), _ddgs("HLV Kim Sang Sik VFF 2026")], "VFF", "Truyền thông Trung Quốc bình luận về hợp đồng HLV Kim Sang Sik"),
            _slot("sentence", 8, [_url(BBC_HAMILTON), _ddgs("Charles Leclerc Lewis Hamilton Ferrari Abu Dhabi GP")], "BBC Sport", "Lewis Hamilton muốn Ferrari lập quy tắc đua năm 2027"),
            _slot("sentence", 9, [_url(BBC_JOE_LOUIS), _ddgs("Joe Louis heavyweight boxing champion archive")], "BBC Sport", "Ân xá truy tặng huyền thoại quyền anh Joe Louis"),
            _slot("sentence", 10, [_url(VNE_SAWE), _url(VNE_PANCHAN)], "Reuters / Jam Press", "Sabastian Sawe gãy hai xương chày và Panchan Rina giải nghệ"),
            _slot("sentence", 11, [_ddgs("Sevilla FC football match La Liga 2026"), _ddgs("Louis Bielle-Biarrey France rugby")], "Getty Images", "Bielle-Biarrey chấn thương và Cúp Nhà vua Tây Ban Nha"),
        ],
    },
]
