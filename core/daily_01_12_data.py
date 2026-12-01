# -*- coding: utf-8 -*-
"""
daily_01_12_data.py — Dữ liệu kịch bản & kế hoạch hình ảnh bản tin 16:9 ngày 01.12.2026
Tuân thủ quy chuẩn Anti-Bundling (1 sự kiện / 1 vấn đề = 1 tin, 3–5 câu súc tích):
  - Intro (00): Song giọng Nữ & Nam, hide_title=True, có câu dẫn chuyển tiếp & post_pause_sec=0.75
  - 22 bản tin chính độc lập (01–22): mỗi tin 1 vấn đề rõ ràng, luân phiên Nam/Nữ
  - Mục 23 (CÁC TIN THỂ THAO KHÁC): 100% Giọng Nữ điểm nhanh 8 tin bên lề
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


# ── URL ảnh báo chí sạch gốc 30.11 – 01.12.2026 (Việt Nam & Thế giới) ──

# 1. Công an Hà Nội vs Kashiwa Reysol (AFC Champions League Elite)
TN_CAHN_1 = "https://images2.thanhnien.vn/528068263637045248/2026/11/30/photo-1796056315153-17960563163711093137040.jpeg"
TN_CAHN_2 = "https://images2.thanhnien.vn/528068263637045248/2026/11/30/17955252898704565676173657170456g6314023621468146139dbf47bbf2a1625c7f06aee4f272907a6-17960330904111293256461.jpg"
TN_CAHN_POLKING = "https://images2.thanhnien.vn/528068263637045248/2026/11/30/img2116-17960157951832017271978.jpg"
TN_CAHN_ARTUR = "https://images2.thanhnien.vn/528068263637045248/2026/11/30/img2114-1796015795158696266361.jpg"
TT_CAHN_1 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/11/30/base64-17960472602721216426176.jpeg"
TT_CAHN_2 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/11/30/base64-17960472602811368833046.jpeg"

# 2. CLB Công an TP.HCM chia tay HLV Arthur Diles
TN_CATPHCM_1 = "https://images2.thanhnien.vn/528068263637045248/2026/11/30/tnw-dnkl1770-17960417796552120894609.jpg"
TT_CATPHCM_1 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/11/30/17958694862885802257697912860210g598216832735695173158b2e675e043df35f5cd65959ee85c3f-1796041384041947132493.jpg"
TT_CATPHCM_2 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/11/30/hlv-phung-thanh-phuong-cahcm-179604477033562711702.jpeg"

# 3-5. U17 Việt Nam & HLV Cristiano Roland
TN_SYBACH_1 = "https://images2.thanhnien.vn/528068263637045248/2026/11/26/u17-vn-0-2-u17-mali-vff3-17957072908081323550562.jpg"
VNE_SYBACH_1 = "https://i1-thethao.vnecdn.net/2026/11/30/IMG-6577-4336-1796022297.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=LpcHIlPLXAOszwv4CSZO4w"
VNE_LUC_1 = "https://i1-thethao.vnecdn.net/2026/11/30/img-1796022226-2744-1796022297.jpg?w=1200&h=675&q=100&dpr=1&fit=crop&s=d6IGBEkcV8XMHHena9lsWA"
DT_U17VN_1 = "https://cdnphoto.dantri.com.vn/OBV3DN6fu4o7-1XNGYsiNEEeCqY=/thumb_w/1020/2026/11/30/u17-viet-nam-00-0709-6b0d32d4b089e-edited-1796037854891.jpg"
TT_U17VN_1 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/11/28/u17-viet-nam-chu-ngoc-nguyen-luc-edit-1795507101401531471932-1795909529863515191252.jpg"
TN_ROLAND_1 = "https://images2.thanhnien.vn/528068263637045248/2026/11/25/roland-3-1795598495484839117064.jpeg"
TN_ROLAND_2 = "https://images2.thanhnien.vn/528068263637045248/2026/11/26/u17-vietnam-u17-mali-1-17957080512781509554269.jpeg"
DT_U17_DNA_1 = "https://cdnphoto.dantri.com.vn/vv1Z6KnGwtpm1XrBRe0yh9crzZs=/thumb_w/1020/2026/11/24/u17vn2vff24-11-26-cropped-1795506625576.jpg"
DT_U17_DNA_2 = "https://cdnphoto.dantri.com.vn/GQYw4-9FayAX2RrMaEfSQl5vRrU=/thumb_w/1020/2026/11/24/u17vn4vff24-11-26-1795506626163.jpg"

# 6-10. Đại hội Thể thao toàn quốc 2026 (Tổng sắp, Bóng rổ nữ, Bóng chuyền nữ, Billiards, Bắn cung)
TT_DAIHOI_1 = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/11/30/rin01441-17950887664871521456941-367-0-1707-2560-crop-1796054724158442236795.jpg"
TN_BASKET_1 = "https://images2.thanhnien.vn/528068263637045248/2026/11/30/tnw-1796044645555495148892215585366649514889221558536665b35acf77d15cf3e527bf0e4872be707-1796052647562972766967.jpg"
TN_BASKET_2 = "https://images2.thanhnien.vn/528068263637045248/2026/11/30/tnw-179604464554949514889221558536664951488922155853666d682a40af438b2712acd0abf6ad3aec2-17960526476901580277963.jpg"
TN_BASKET_3 = "https://images2.thanhnien.vn/528068263637045248/2026/11/30/tnw-1796044645648495148892215585366649514889221558536667fa57311e87d2b6ea30ecd1486e724c9-17960526484281010853316.jpg"
VNE_BASKET_1 = "https://i1-thethao.vnecdn.net/2026/11/30/1-JPG-1796047035-1796047353.jpg?w=1200&h=0&q=100&dpr=1&fit=crop&s=kVwFXAsQcvNcv7kCbyW2OA"
VNE_BASKET_2 = "https://i1-thethao.vnecdn.net/2026/11/30/5-JPG-1796047269-1796047354.jpg?w=1200&h=0&q=100&dpr=1&fit=crop&s=ghRg615C7eHzBYu2Frl0xQ"
VNE_BASKET_3 = "https://i1-thethao.vnecdn.net/2026/11/30/DONG8566-JPG-1796047605-1796047876.jpg?w=1200&h=0&q=100&dpr=1&fit=crop&s=8v7RKy4T_beHDhjt1bjOBA"

TN_VOLLEY_1 = "https://images2.thanhnien.vn/528068263637045248/2026/11/30/17960278015018057817051595925510805781705159592551009a6c3b5ca190653a694f71c7d3e1d38-17960281532511078348669.jpg"
TN_VOLLEY_2 = "https://images2.thanhnien.vn/528068263637045248/2026/11/30/1796027801711805781705159592551080578170515959255107dba52a8d2b24d076894ddb25fc0c197-17960281530641257604574.jpg"
TT_VOLLEY_1 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/11/30/tay-ninh-quan-doi-bong-chuyen-dai-hoi-the-thao-toan-quoc-1-17960378035941589368523.jpg"
TT_VOLLEY_2 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/11/30/tay-ninh-quan-doi-bong-chuyen-dai-hoi-the-thao-toan-quoc-2-1796037803589345268470.jpg"
TT_VOLLEY_3 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/11/30/tay-ninh-quan-doi-bong-chuyen-dai-hoi-the-thao-toan-quoc-3-1796037803596488699125.jpeg"

TN_BILL_1 = "https://images2.thanhnien.vn/528068263637045248/2026/11/30/doan-minh-kiet-1796028425139914768741.jpg"
TN_NHATHOA = "https://images2.thanhnien.vn/528068263637045248/2026/11/29/atoo8403-1795947230269453324031.jpg"
TN_ARCH_1 = "https://images2.thanhnien.vn/528068263637045248/2026/11/30/ltd-179603839132146404486.jpg"
TN_ARCH_2 = "https://images2.thanhnien.vn/528068263637045248/2026/11/30/edit-edit-176596429671222029185230215566659163047350161547522ab7a8ed2d00c0e481f0d62193ae5f556-17960391512171984013252.jpeg"

# 11-12. Doping Asiad 2026 & Esports Free Fire FFWS 2026
TT_DOP_1 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/11/28/runner-1795862333319298907859.jpg"
TT_DOP_2 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/11/28/khanh-linh-1-1795862803562642895730.jpg"
TT_DOP_3 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/5/14/pitchamon-12-1778761255911602568073.jpg"

TT_FF_1 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/11/30/edit-p-esports-2-1796009848804205515879.png"
TT_FF_2 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/11/30/flash-esports-1796019772120725012613.jpg"

# 13-22. Thể thao Quốc tế
TT_CHESS_6 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/11/30/179608130611420643990500541560918703295243869795669c57c256e3d7424a00c557e6da4973bd3-17960813592571674790647.jpg"
GUARD_CHESS_6 = "https://i.guim.co.uk/img/media/ca00b93c570dab11054242b9eb6766b5bf5f522f/0_0_8256_5504/master/8256.jpg?width=1200&dpr=1&s=none&crop=none"

DT_U17_CRO = "https://cdnphoto.dantri.com.vn/6TDmMSpOr4xth3qtE-_PzAfDmSI=/thumb_w/1020/2026/12/01/u17croatia1fifa30-11-26-cropped-1796061913671.jpg"
DT_U17_BRA = "https://cdnphoto.dantri.com.vn/DQZ0n_bP4xXbGFkFTm1fpguVLZU=/thumb_w/1020/2026/12/01/u17brazil1fifa30-11-26-cropped-1796061923499.jpg"
TN_U17_BRA = "https://images2.thanhnien.vn/528068263637045248/2026/11/30/fb39321c-3ab1-4853-880c-27bc3e4b840bpng-17960498549391885606046.jpg"
TN_U17_ITA = "https://images2.thanhnien.vn/528068263637045248/2026/11/30/5b5a6853-e262-408f-b069-0b5e47e8569epng-17960498603751957565466.jpg"

VNE_MU_1 = "https://i1-thethao.vnecdn.net/2026/11/30/pochettino-1796041621-5882-1796041635.webp?w=1200&h=675&q=100&dpr=1&fit=crop&s=Y_-e5d784c5SRAvQWb0vbA"
VNE_MU_2 = "https://i1-thethao.vnecdn.net/2026/11/30/AP26326620429647-3760-1796041635.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=Gc3oE4Z8SpR0THbABskPmw"
VNE_MU_3 = "https://i1-thethao.vnecdn.net/2026/11/30/Pochettino1-1796041602-2673-1796041635.webp?w=1020&h=0&q=100&dpr=1&fit=crop&s=__KwfVLtDP6KAZnbKqkwvQ"
VNE_MU_4 = "https://i1-thethao.vnecdn.net/2026/12/01/ap26332614378843-1796067530-4769-1796068264.jpg?w=1200&h=675&q=100&dpr=1&fit=crop&s=BxqZ-2In5AItYBquAy-OCQ"
BBC_MU_1 = "https://ichef.bbci.co.uk/ace/standard/944/cpsprodpb/efa9/live/22e8e820-ecde-11f1-a094-5fdc692f3e33.jpg"
BBC_MU_2 = "https://ichef.bbci.co.uk/ace/standard/868/cpsprodpb/d987/live/496c4da0-ece0-11f1-99a1-253766e7ad8b.jpg"
BBC_MU_3 = "https://ichef.bbci.co.uk/ace/standard/969/cpsprodpb/7dd0/live/cc834df0-ece1-11f1-99a1-253766e7ad8b.jpg"

VNE_MC_1 = "https://i1-thethao.vnecdn.net/2026/12/01/Anhmanhinh20261201luc035444-17-7674-7031-1796072271.png?w=1200&h=675&q=100&dpr=1&fit=crop&s=G5iZDoYV-TvzG79POQCEiQ"
VNE_MC_2 = "https://i1-thethao.vnecdn.net/2026/12/01/Gyokeres-1796072207-1175-1796072270.webp?w=1020&h=0&q=100&dpr=1&fit=crop&s=GKrYBcjI0rIbkpSluD6-kg"
VNE_MC_3 = "https://i1-thethao.vnecdn.net/2026/12/01/Haaland-1796072239-1493-1796072271.webp?w=1020&h=0&q=100&dpr=1&fit=crop&s=G42AshdMYOw2xLXpEmml8Q"
SKY_MC_1 = "https://e0.365dm.com/26/11/1600x900/skysports-manchester-city-maresca_7420848.jpg?20261130190038&outputformat=webp"

GUARD_MESSI = "https://i.guim.co.uk/img/media/720e7f06fb0acec857365b2e66106595b5f66c9d/918_0_4784_3829/master/4784.jpg?width=1200&dpr=1&s=none&crop=none"
GUARD_COLUMBUS = "https://i.guim.co.uk/img/media/150ed217dce762e3a5d807619d83410b02bb1a9a/0_0_7225_4817/master/7225.jpg?width=1200&dpr=1&s=none&crop=none"

VNE_CR7_1 = "https://i1-thethao.vnecdn.net/2026/11/30/ronaldo-junior-1796047560-7006-1796047821.jpg?w=1200&h=675&q=100&dpr=1&fit=crop&s=bhyFhtVo8-Mw5ILoX8ta7w"
VNE_CR7_2 = "https://i1-thethao.vnecdn.net/2026/11/30/ronaldo-junior-1796047522-9543-1796047821.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=k4y9o8qmoae69O4h8lHjoA"

GUARD_VUSKOVIC = "https://i.guim.co.uk/img/media/db59888957f5e1685125dec3d0de18ddf3c0d720/824_248_5661_4528/master/5661.jpg?width=1200&dpr=1&s=none&crop=none"

# 23. Các tin thể thao khác
TT_PARK_1 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/11/2/park-hang-seo-thai-lan-3-17935885604111727098897.jpeg"
TT_PARK_2 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/11/30/edit-kachanaburi-2-17960233500051848912176.jpeg"
VNE_MPD_1 = "https://i1-thethao.vnecdn.net/2026/11/30/Ma-nh-Pho-n-Due-1796024835-3181-1796025151.png?w=1020&h=0&q=100&dpr=1&fit=crop&s=gtv7CedzS9sRoj6UMA5w1w"
VNE_MPD_2 = "https://i1-thethao.vnecdn.net/2026/11/30/ma-nh-pho-n-due-jpeg-179602500-7334-9913-1796025151.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=49XTki49W4vwv4517ZWOoA"
TT_PUBG_1 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/11/12/himass-tanvuu-3-17944866581661721679261.jpg"
TT_ROLLER_1 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/11/30/roller-17960321798511709288583.jpg"
TT_ROLLER_2 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/11/30/roller-2-17960321798481267166079.jpg"
BBC_DARTS_1 = "https://ichef.bbci.co.uk/ace/standard/1024/cpsprodpb/ec2f/live/c1041f80-ecd8-11f1-9bde-a990e3a760d4.jpg"
BBC_SNOOKER_1 = "https://ichef.bbci.co.uk/ace/standard/3840/cpsprodpb/f1bc/live/77907da0-ece5-11f1-bea7-dbdff43ac2cf.jpg"
BBC_SNOOKER_2 = "https://ichef.bbci.co.uk/ace/standard/2048/cpsprodpb/b589/live/0faa1ba0-ec19-11f1-b11d-3991e70125bb.jpg"
BBC_SAWE_1 = "https://ichef.bbci.co.uk/ace/standard/2560/cpsprodpb/260b/live/4dcbbf80-dddf-11f1-b465-b9821c2582d4.jpg"
DT_GOLF_1 = "https://cdnphoto.dantri.com.vn/Px41f6yTT8hRq25ahjHGZgi3wsA=/thumb_w/1020/2026/11/30/nicolai1afp30-11-26-1796041302464.jpg"


# ── INTRO SONG GIỌNG (00) ──
INTRO_DATA: Dict[str, Any] = {
    "id": 0,
    "art_id": "intro_00",
    "group": "TÂM ĐIỂM THỂ THAO 01.12.2026",
    "title": "",
    "hide_title": True,
    "summary": (
        "Chào mừng quý vị đến với Điểm Đọc trong bản tin tổng hợp thể thao ngày 1 tháng 12 năm 2026, cập nhật những diễn biến nóng nhất của thể thao Việt Nam và thế giới. "
        "Ở đấu trường trong nước và khu vực, câu lạc bộ Công an Hà Nội sẵn sàng bước vào trận đại chiến gặp Kashiwa Reysol lúc 17 giờ chiều nay tại AFC Champions League Elite, Công an TP.HCM chia tay huấn luyện viên Arthur Diles, còn Đại hội Thể thao toàn quốc chứng kiến TP.HCM chạm mốc 133 huy chương vàng. "
        "Trên sân cỏ quốc tế, báo động đỏ bao trùm Manchester United khi huấn luyện viên Mauricio Pochettino cảnh báo nguy cơ xuống hạng, Manchester City khiếu nại năm tình huống trọng tài tới Pro Ref, trong khi Inter Miami của Lionel Messi sớm dừng bước ở vòng một play-off MLS. "
        "Ở các môn thể thao thế giới, Javokhir Sindarov đánh bại Gukesh Dommaraju chỉ sau 25 nước đi ở ván sáu giải Vua cờ 2026, còn Neymar vượt cột mốc 500 bàn thắng sự nghiệp trong màu áo Santos."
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
            "text": "Chào mừng quý vị đến với Điểm Đọc trong bản tin tổng hợp thể thao ngày 1 tháng 12 năm 2026, cập nhật những diễn biến nóng nhất của thể thao Việt Nam và thế giới.",
        },
        {
            "voice_preset": "primary",
            "text": "Ở đấu trường trong nước và khu vực, câu lạc bộ Công an Hà Nội sẵn sàng bước vào trận đại chiến gặp Kashiwa Reysol lúc 17 giờ chiều nay tại AFC Champions League Elite, Công an TP.HCM chia tay huấn luyện viên Arthur Diles, còn Đại hội Thể thao toàn quốc chứng kiến TP.HCM chạm mốc 133 huy chương vàng.",
        },
        {
            "voice_preset": "secondary",
            "text": "Trên sân cỏ quốc tế, báo động đỏ bao trùm Manchester United khi huấn luyện viên Mauricio Pochettino cảnh báo nguy cơ xuống hạng, Manchester City khiếu nại năm tình huống trọng tài tới Pro Ref, trong khi Inter Miami của Lionel Messi sớm dừng bước ở vòng một play-off MLS.",
        },
        {
            "voice_preset": "primary",
            "text": "Ở các môn thể thao thế giới, Javokhir Sindarov đánh bại Gukesh Dommaraju chỉ sau 25 nước đi ở ván sáu giải Vua cờ 2026, còn Neymar vượt cột mốc 500 bàn thắng sự nghiệp trong màu áo Santos.",
        },
    ],
    "stat_badges": {
        "1": {"label": "BẢN TIN NGÀY", "value": "01.12.2026", "sub": "Toàn cảnh Việt Nam & Thế giới"},
        "2": {"label": "VIỆT NAM & KHU VỰC", "value": "CAHN ĐẤU KASHIWA • TP.HCM 133 HCV", "sub": "Công an TP.HCM chia tay HLV Arthur Diles"},
        "3": {"label": "BÓNG ĐÁ QUỐC TẾ", "value": "MAN UTD BÁO ĐỘNG ĐỎ • MESSI BỊ LOẠI", "sub": "Man City khiếu nại Pro Ref 5 tình huống"},
        "4": {"label": "THỂ THAO THẾ GIỚI", "value": "SINDAROV 4-2 • NEYMAR 500 BÀN", "sub": "Vua cờ thắng sau 25 nước; Santos thắng 3-2"},
    },
    "slots": [
        # Câu 1 (4 ảnh)
        _slot("sentence", 1, [_url(TN_CAHN_1)], "THANH NIÊN / MINH TÚ", "Câu lạc bộ Công an Hà Nội bước vào lượt trận thứ sáu AFC Champions League Elite"),
        _slot("sentence", 1, [_url(VNE_MU_1)], "VNEXPRESS / REUTERS", "Huấn luyện viên Mauricio Pochettino đối mặt áp lực nặng nề tại Manchester United"),
        _slot("sentence", 1, [_url(TN_BASKET_1)], "THANH NIÊN / ĐỘC LẬP", "Không khí sôi động tại các trận chung kết Đại hội Thể thao toàn quốc 2026"),
        _slot("sentence", 1, [_url(TT_CHESS_6)], "TUỔI TRẺ / FIDE", "Cuộc đối đầu kịch tính giữa Javokhir Sindarov và Gukesh Dommaraju ở ván sáu"),
        # Câu 2 (4 ảnh)
        _slot("sentence", 2, [_url(TN_CAHN_POLKING)], "THANH NIÊN / CLB CAHN", "Huấn luyện viên Mano Polking quyết tâm giành kết quả tốt trên đất Nhật Bản"),
        _slot("sentence", 2, [_url(TN_CATPHCM_1)], "THANH NIÊN / ĐỒNG NGUYÊN KHANG", "Câu lạc bộ Công an TP.HCM chia tay huấn luyện viên Arthur Diles chiều 30 tháng 11"),
        _slot("sentence", 2, [_url(VNE_BASKET_1)], "VNEXPRESS", "Bóng rổ nữ TP.HCM bảo vệ thành công tấm huy chương vàng Đại hội 2026"),
        _slot("sentence", 2, [_url(TN_VOLLEY_1)], "THANH NIÊN / HUY VŨ", "Trần Thị Thanh Thúy tỏa sáng rực rỡ giúp Tây Ninh thắng ngược Quân Đội 3-2"),
        # Câu 3 (4 ảnh)
        _slot("sentence", 3, [_url(BBC_MU_1)], "BBC SPORT", "Manchester United rơi xuống vị trí thứ 19 sau hai trận thua 0-4 liên tiếp"),
        _slot("sentence", 3, [_url(VNE_MC_1)], "VNEXPRESS / REUTERS", "Manchester City khiếu nại năm tình huống trọng tài sau trận hòa Arsenal 2-2"),
        _slot("sentence", 3, [_url(GUARD_MESSI)], "THE GUARDIAN / GETTY", "Lionel Messi và Inter Miami sớm dừng bước ở vòng một MLS Cup Playoffs 2026"),
        _slot("sentence", 3, [_ddgs("Xabi Alonso football coach touchline")], "BING SEARCH", "Chelsea tiếp tục đặt niềm tin vào huấn luyện viên Xabi Alonso"),
        # Câu 4 (4 ảnh)
        _slot("sentence", 4, [_url(GUARD_CHESS_6)], "THE GUARDIAN / FIDE", "Javokhir Sindarov nới rộng cách biệt lên 4-2 trước đương kim vô địch Gukesh"),
        _slot("sentence", 4, [_ddgs("Neymar Santos 500 goals celebration 2026")], "BING SEARCH", "Neymar cán mốc 500 bàn thắng sự nghiệp trong chiến thắng 3-2 của Santos"),
        _slot("sentence", 4, [_url(DT_U17_BRA)], "DÂN TRÍ / FIFA", "U17 Brazil thắng đậm Mozambique 5-0 tại vòng 1/16 U17 World Cup 2026"),
        _slot("sentence", 4, [_url(VNE_CR7_1)], "VNEXPRESS / AL NASSR", "Cristiano Ronaldo lần đầu tập luyện cùng con trai ở đội một Al Nassr"),
        # Câu 5 (2 ảnh)
        _slot("sentence", 5, [_url(TN_CAHN_2)], "THANH NIÊN / MINH TÚ", "Công an Hà Nội hướng tới kỳ tích trước á quân Nhật Bản Kashiwa Reysol"),
        _slot("sentence", 5, [_url(TN_SYBACH_1)], "THANH NIÊN / VFF", "Bóng đá trẻ Việt Nam ghi dấu ấn đậm nét tại U17 World Cup 2026"),
    ],
}


NEWS_SPECS: List[Dict[str, Any]] = [
    # 01 (Nam — CAHN ĐẤU KASHIWA REYSOL LÚC 17H00 HÔM NAY)
    {
        "id": 1,
        "art_id": "art_01",
        "group": "AFC CHAMPIONS LEAGUE ELITE",
        "title": "CLB Công an Hà Nội sẵn sàng đại chiến Kashiwa Reysol tại AFC Champions League Elite",
        "summary": (
            "Lúc 17 giờ hôm nay ngày 1 tháng 12, câu lạc bộ Công an Hà Nội sẽ làm khách trên sân Sankyo Frontier Kashiwa của á quân Nhật Bản Kashiwa Reysol ở lượt trận thứ sáu vòng phân hạng khu vực Đông Á AFC Champions League Elite. "
            "Trước giờ bóng lăn, Kashiwa Reysol đang xếp hạng tư với 10 điểm, còn đại diện Việt Nam đứng thứ chín với bảy điểm và chỉ kém đội hạng tám Bắc Kinh về chỉ số phụ. "
            "Trang chủ Liên đoàn Bóng đá châu Á đánh giá đội bóng Nhật Bản dù sở hữu lợi thế sân nhà nhưng phải nhập cuộc cực kỳ thận trọng sau những gì Công an Hà Nội từng thể hiện trước Vissel Kobe. "
            "Huấn luyện viên Mano Polking khẳng định đội bóng ngành công an sẽ thi đấu sòng phẳng để hướng tới chiến thắng, bất chấp việc thiếu vắng hàng loạt trụ cột như Nguyễn Filip, Đình Bắc, Đình Trọng, Frans Putros, David Henen và Kevin Phạm Ba vì chấn thương."
        ),
        "source": "Thanh Niên / Tuổi Trẻ",
        "news_source": "THANH NIÊN / TUỔI TRẺ",
        "credit": "THANH NIÊN / CLB CAHN",
        "stat_badges": {
            "1": {"label": "17H00 HÔM NAY (01/12)", "value": "KASHIWA REYSOL vs CAHN", "sub": "Sân Sankyo Frontier Kashiwa, Nhật Bản"},
            "2": {"label": "CỤC DIỆN ĐÔNG Á", "value": "CAHN HẠNG 9 (7 ĐIỂM)", "sub": "Chỉ kém top 8 chỉ số phụ; Kashiwa xếp hạng 4 (10 điểm)"},
            "4": {"label": "THỬ THÁCH NHÂN SỰ", "value": "VẮNG 6 TRỤ CỘT", "sub": "Nguyễn Filip, Đình Bắc, Đình Trọng lỡ chuyến làm khách"},
        },
        "slots": [
            _slot("title", 0, [_url(TN_CAHN_1)], "THANH NIÊN / MINH TÚ", "Câu lạc bộ Công an Hà Nội quyết tâm tạo bất ngờ trên sân Kashiwa Reysol"),
            _slot("title", 0, [_url(TT_CAHN_1)], "TUỔI TRẺ / MINH ĐỖ", "Quang Hải là niềm hy vọng lớn của Công an Hà Nội ở đấu trường châu Á"),
            _slot("sentence", 1, [_url(TN_CAHN_2)], "THANH NIÊN / MINH TÚ", "Lượt trận thứ sáu khu vực Đông Á mở ra cơ hội bứt phá vào vòng 16 đội"),
            _slot("sentence", 2, [_url(TT_CAHN_2)], "TUỔI TRẺ / MINH ĐỖ", "Đoàn Văn Hậu cùng hàng thủ chuẩn bị cho thử thách trước dàn nội binh Nhật Bản"),
            _slot("sentence", 3, [_url(TN_CAHN_1)], "THANH NIÊN / MINH TÚ", "AFC cảnh báo Kashiwa Reysol trước sức bật của đại diện Việt Nam"),
            _slot("sentence", 4, [_url(TN_CAHN_POLKING), _url(TN_CAHN_ARTUR)], "THANH NIÊN / CLB CAHN", "Huấn luyện viên Mano Polking và Leo Artur tự tin dù vắng nhiều trụ cột"),
        ],
    },

    # 02 (Nữ — CLB CÔNG AN TP.HCM CHIA TAY HLV ARTHUR DILES)
    {
        "id": 2,
        "art_id": "art_02",
        "group": "V-LEAGUE 2026-2027",
        "title": "CLB Công an TP.HCM chính thức chia tay HLV Arthur Diles",
        "summary": (
            "Chiều ngày 30 tháng 11, câu lạc bộ Công an TP.HCM xác nhận đạt thỏa thuận chấm dứt hợp đồng trước thời hạn với huấn luyện viên trưởng Arthur Diles. "
            "Giọt nước tràn ly đến sau trận thua ngược 2-4 trước Hoàng Anh Gia Lai ngay trên sân nhà ở vòng chín V-League, nối dài mạch bốn thất bại liên tiếp trước Đà Nẵng, Công an Hà Nội, Hà Tĩnh và đội bóng phố núi. "
            "Chuỗi kết quả nghèo nàn khiến nhà đương kim vô địch Cúp Quốc gia tụt xuống vị trí thứ chín trên bảng xếp hạng, dù từng tạo tiếng vang khi thắng Buriram United 1-0 tại Shopee Cup. "
            "Trong thời gian tìm kiếm người thay thế chính thức, trợ lý Phùng Thanh Phương được giao nhiệm vụ tạm quyền dẫn dắt đội bóng."
        ),
        "source": "Thanh Niên / Tuổi Trẻ",
        "news_source": "THANH NIÊN / TUỔI TRẺ",
        "credit": "THANH NIÊN / TUỔI TRẺ",
        "stat_badges": {
            "1": {"label": "QUYẾT ĐỊNH CHIỀU 30/11", "value": "CHIA TAY ARTHUR DILES", "sub": "Khép lại khoảng 4 tháng cầm quyền tại đội bóng"},
            "2": {"label": "MẠCH TRẬN BẾT BÁT", "value": "4 TRẬN THUA LIÊN TIẾP", "sub": "Mới nhất thua ngược HAGL 2-4 dù dẫn trước 2-0"},
            "4": {"label": "PHƯƠNG ÁN TẠM QUYỀN", "value": "HLV PHÙNG THANH PHƯƠNG", "sub": "Tạm tiếp quản ghế nóng trong giai đoạn chuyển giao"},
        },
        "slots": [
            _slot("title", 0, [_url(TN_CATPHCM_1)], "THANH NIÊN / ĐỒNG NGUYÊN KHANG", "Huấn luyện viên Arthur Diles chia tay câu lạc bộ Công an TP.HCM chiều 30 tháng 11"),
            _slot("title", 0, [_url(TT_CATPHCM_2)], "TUỔI TRẺ / CAHCMFC", "Trợ lý Phùng Thanh Phương tạm quyền dẫn dắt câu lạc bộ Công an TP.HCM"),
            _slot("sentence", 1, [_url(TT_CATPHCM_1)], "TUỔI TRẺ / CAHCMFC", "Ông Arthur Diles chỉ đạo ở trận thua ngược Hoàng Anh Gia Lai 2-4"),
            _slot("sentence", 2, [_url(TN_CATPHCM_1)], "THANH NIÊN / ĐỒNG NGUYÊN KHANG", "Bốn trận thua liên tiếp tại V-League buộc ban lãnh đạo phải thay tướng"),
            _slot("sentence", 3, [_ddgs("Cong An TP HCM V-League 2026 match")], "BING SEARCH", "Đội bóng ngành công an rơi xuống hạng chín sau giai đoạn sa sút"),
            _slot("sentence", 4, [_url(TT_CATPHCM_2)], "TUỔI TRẺ / CAHCMFC", "Người cũ Phùng Thanh Phương đứng ra ổn định phòng thay đồ đội bóng"),
        ],
    },

    # 03 (Nam — SIÊU PHẨM LÊ SỸ BÁCH LỌT TOP 10 FIFA)
    {
        "id": 3,
        "art_id": "art_03",
        "group": "U17 WORLD CUP 2026",
        "title": "Siêu phẩm giật gót của Lê Sỹ Bách lọt Top 10 bàn thắng đẹp nhất vòng bảng U17 World Cup 2026",
        "summary": (
            "Liên đoàn Bóng đá thế giới FIFA vừa chính thức chọn pha lập công của tiền đạo Lê Sỹ Bách vào danh sách mười bàn thắng đẹp nhất vòng bảng U17 World Cup 2026. "
            "Tình huống diễn ra ngay phút thứ tư trận ra quân gặp U17 Bỉ hôm 20 tháng 11, khi Sỹ Bách thực hiện cú vô lê đánh gót chân trái ngẫu hứng sau quả phạt góc của Nguyễn Minh Thủy. "
            "Tuy nhiên, người hâm mộ Việt Nam không khỏi bất ngờ khi siêu phẩm sút phạt góc trực tiếp phút 84 của Chu Ngọc Nguyễn Lực trong chính trận đấu đó lại vắng mặt khỏi danh sách này. "
            "Dù không lọt top mười bình chọn vòng bảng, pha làm bàn của Nguyễn Lực vẫn đi vào lịch sử khi là bàn thắng kiểu Olympic đầu tiên ở sân chơi U17 World Cup."
        ),
        "source": "Thanh Niên / VnExpress / Dân Trí",
        "news_source": "THANH NIÊN / VNEXPRESS",
        "credit": "VNEXPRESS / VFF",
        "stat_badges": {
            "1": {"label": "VINH DANH TỪ FIFA", "value": "TOP 10 BÀN ĐẸP NHẤT", "sub": "Pha đánh gót mở tỷ số phút thứ 4 vào lưới U17 Bỉ"},
            "3": {"label": "TIẾC NUỐI LỚN", "value": "NGUYỄN LỰC VẮNG MẶT", "sub": "Cú đá phạt góc thành bàn phút 84 trượt danh sách FIFA"},
        },
        "slots": [
            _slot("title", 0, [_url(VNE_SYBACH_1)], "VNEXPRESS / ĐOÀN CA", "Lê Sỹ Bách ăn mừng bàn thắng mở tỷ số trong trận gặp U17 Bỉ"),
            _slot("title", 0, [_url(VNE_LUC_1)], "VNEXPRESS / ĐOÀN CA", "Pha đá phạt góc trực tiếp đi vào lịch sử của Chu Ngọc Nguyễn Lực"),
            _slot("sentence", 1, [_url(TN_SYBACH_1)], "THANH NIÊN / VFF", "Lê Sỹ Bách góp mặt trong danh sách Top 10 bàn thắng đẹp nhất vòng bảng"),
            _slot("sentence", 2, [_url(VNE_SYBACH_1)], "VNEXPRESS / ĐOÀN CA", "Cú vô lê giật gót chân trái đầy ngẫu hứng ngay phút thứ tư trận gặp Bỉ"),
            _slot("sentence", 3, [_url(VNE_LUC_1)], "VNEXPRESS / ĐOÀN CA", "Bàn thắng của Chu Ngọc Nguyễn Lực bất ngờ trượt Top 10 của FIFA"),
            _slot("sentence", 4, [_url(DT_U17VN_1)], "DÂN TRÍ / VFF", "Các tuyển thủ U17 Việt Nam để lại nhiều dấu ấn chuyên môn tại Qatar"),
        ],
    },

    # 04 (Nữ — U17 VIỆT NAM CHẠY NHIỀU HƠN TÂY BAN NHA VÀ ARGENTINA)
    {
        "id": 4,
        "art_id": "art_04",
        "group": "U17 WORLD CUP 2026",
        "title": "U17 Việt Nam chạy nhiều hơn Tây Ban Nha và Argentina tại U17 World Cup 2026",
        "summary": (
            "Theo số liệu chuyên môn vừa được trung tâm đào tạo FIFA công bố sau vòng bảng U17 World Cup 2026, đội tuyển U17 Việt Nam đạt quãng đường di chuyển trung bình 109,9 ki-lô-mét mỗi trận. "
            "Cường độ hoạt động bền bỉ này giúp các học trò của huấn luyện viên Cristiano Roland đứng hạng 29 trên tổng số 48 đội tuyển tham dự giải đấu tại Qatar. "
            "Đáng chú ý, thông số thể lực của U17 Việt Nam xếp trên hàng loạt nền bóng đá hàng đầu thế giới và châu lục như Argentina, Uruguay, Tây Ban Nha hay Hàn Quốc. "
            "Kết quả đo lường là minh chứng rõ nét cho sự tiến bộ về nền tảng thể lực và tinh thần chiến đấu không biết mệt mỏi của lứa cầu thủ trẻ Việt Nam."
        ),
        "source": "Tuổi Trẻ / Dân Trí",
        "news_source": "TUỔI TRẺ / DÂN TRÍ",
        "credit": "DÂN TRÍ / FIFA",
        "stat_badges": {
            "1": {"label": "FIFA TRAINING CENTRE", "value": "109,9 KM / TRẬN", "sub": "Quãng đường di chuyển trung bình tại vòng bảng"},
            "2": {"label": "XẾP HẠNG TOÀN GIẢI", "value": "HẠNG 29 / 48 ĐỘI", "sub": "Xếp trên Argentina, Tây Ban Nha, Uruguay, Hàn Quốc"},
        },
        "slots": [
            _slot("title", 0, [_url(TT_U17VN_1)], "TUỔI TRẺ / FIFA", "U17 Việt Nam duy trì cường độ vận động cao xuyên suốt ba trận vòng bảng"),
            _slot("title", 0, [_url(DT_U17VN_1)], "DÂN TRÍ / VFF", "Thầy trò huấn luyện viên Cristiano Roland xếp hạng 29 trên 48 đội về quãng đường chạy"),
            _slot("sentence", 1, [_url(VNE_LUC_1)], "VNEXPRESS / ĐOÀN CA", "U17 Việt Nam đạt trung bình 109,9 ki-lô-mét mỗi trận tại Qatar"),
            _slot("sentence", 2, [_url(TN_ROLAND_2)], "THANH NIÊN / VFF", "Các cầu thủ trẻ chơi kỷ luật và giữ cự ly đội hình suốt 90 phút"),
            _slot("sentence", 3, [_ddgs("Spain national youth football match action"), _ddgs("Argentina youth football team match action")], "BING SEARCH", "Thông số chạy của U17 Việt Nam vượt cả Tây Ban Nha lẫn Argentina"),
            _slot("sentence", 4, [_url(TT_U17VN_1)], "TUỔI TRẺ / FIFA", "Nền tảng thể lực cải thiện mở ra kỳ vọng mới cho bóng đá trẻ nước nhà"),
        ],
    },

    # 05 (Nam — TƯƠNG LAI HLV CRISTIANO ROLAND BỎ NGỎ)
    {
        "id": 5,
        "art_id": "art_05",
        "group": "BÓNG ĐÁ VIỆT NAM",
        "title": "Tương lai HLV Cristiano Roland ở U17 Việt Nam bỏ ngỏ sau World Cup",
        "summary": (
            "Sau hành trình lịch sử giành điểm và ghi năm bàn thắng tại U17 World Cup 2026, chiếc ghế huấn luyện viên trưởng đội tuyển U17 Việt Nam đang tạm thời bỏ trống. "
            "Ít người biết rằng ông Cristiano Roland hiện thuộc biên chế Trung tâm đào tạo bóng đá trẻ Hà Nội chứ không ký hợp đồng chính thức dài hạn với Liên đoàn Bóng đá Việt Nam. "
            "Nhà cầm quân người Brazil chỉ được biệt phái lên tuyển trong các đợt tập huấn và giải đấu lớn, nên đã trở về công việc đào tạo trẻ tại Hà Nội khi World Cup khép lại. "
            "Phải đến sau Đại hội Liên đoàn Bóng đá Việt Nam khóa mười vào tháng 1 năm 2027, ban chấp hành nhiệm kỳ mới sẽ họp bàn để ưu tiên giữ chân ông Roland hoặc cân nhắc các ứng viên nội giàu kinh nghiệm như ông Hoàng Anh Tuấn."
        ),
        "source": "Thanh Niên",
        "news_source": "THANH NIÊN",
        "credit": "THANH NIÊN / VFF",
        "stat_badges": {
            "2": {"label": "CƠ CHẾ HỢP ĐỒNG", "value": "BIỆT PHÁI TỪ HÀ NỘI", "sub": "Chưa có hợp đồng dài hạn trực tiếp với VFF"},
            "4": {"label": "CỘT MỐC CHỜ ĐỢI", "value": "ĐẠI HỘI VFF THÁNG 01/2027", "sub": "Ưu tiên ông Roland hoặc cân nhắc HLV Hoàng Anh Tuấn"},
        },
        "slots": [
            _slot("title", 0, [_url(TN_ROLAND_1)], "THANH NIÊN / VFF", "Huấn luyện viên Cristiano Roland đặt dấu ấn đậm nét cùng lứa cầu thủ 2009"),
            _slot("title", 0, [_url(TN_ROLAND_2)], "THANH NIÊN / VFF", "U17 Việt Nam trình diễn lối chơi tự tin dưới sự chỉ đạo của chiến lược gia Brazil"),
            _slot("sentence", 1, [_url(DT_U17VN_1)], "DÂN TRÍ / VFF", "Ghế thuyền trưởng U17 Việt Nam khép lại chu kỳ nhiệm vụ sau World Cup"),
            _slot("sentence", 2, [_url(TN_ROLAND_1)], "THANH NIÊN / VFF", "Ông Roland vốn thuộc biên chế Trung tâm đào tạo bóng đá trẻ Hà Nội"),
            _slot("sentence", 3, [_ddgs("Cristiano Roland coach U17 Vietnam")], "BING SEARCH", "Cựu trung vệ câu lạc bộ Hà Nội trở về công tác đào tạo trẻ cấp câu lạc bộ"),
            _slot("sentence", 4, [_ddgs("HLV Hoang Anh Tuan bong da Viet Nam")], "BING SEARCH", "VFF sẽ quyết định phương án nhân sự sau Đại hội tháng 1 năm 2027"),
        ],
    },

    # 06 (Nữ — BẢNG TỔNG SẮP ĐẠI HỘI THỂ THAO TOÀN QUỐC NGÀY 30/11)
    {
        "id": 6,
        "art_id": "art_06",
        "group": "ĐẠI HỘI THỂ THAO TOÀN QUỐC 2026",
        "title": "TP.HCM chạm mốc 133 HCV, Hà Nội bứt phá lên 116 HCV tại Đại hội Thể thao toàn quốc 2026",
        "summary": (
            "Tính đến hết ngày thi đấu 30 tháng 11, đoàn thể thao TP.HCM tiếp tục dẫn đầu bảng tổng sắp Đại hội Thể thao toàn quốc lần thứ mười với 133 huy chương vàng, 108 huy chương bạc và 144 huy chương đồng. "
            "Đoàn Hà Nội giữ vững vị trí thứ hai với 116 huy chương vàng, rút ngắn cách biệt xuống còn 17 huy chương vàng nhờ ngày thi đấu xuất sắc ở môn bắn súng với bốn ngôi vô địch. "
            "Khoảng cách giữa hai đoàn dẫn đầu với nhóm phía sau ngày càng nới rộng khi đoàn Quân Đội xếp thứ ba mới đạt 62 huy chương vàng và Công an Nhân dân đứng thứ tư với 41 huy chương vàng. "
            "Ngoài ra, đoàn chủ nhà còn thắng lớn ở môn đá cầu trong nhà và môn lặn để củng cố vững chắc ngôi nhất toàn đoàn."
        ),
        "source": "Tuổi Trẻ / Báo Văn Hóa",
        "news_source": "TUỔI TRẺ / BÁO VĂN HÓA",
        "credit": "TUỔI TRẺ",
        "stat_badges": {
            "1": {"label": "DẪN ĐẦU BẢNG TỔNG SẮP", "value": "TP.HCM: 133 HCV", "sub": "Tổng cộng 385 huy chương các loại (133V - 108B - 144Đ)"},
            "2": {"label": "BÁM ĐUỔI QUYẾT LIỆT", "value": "HÀ NỘI: 116 HCV", "sub": "Giành thêm 4 HCV bắn súng; kém TP.HCM 17 HCV"},
            "3": {"label": "TOP 4 TOÀN ĐOÀN", "value": "QUÂN ĐỘI 62 • CAND 41", "sub": "Hai đoàn dẫn đầu bỏ xa phần còn lại"},
        },
        "slots": [
            _slot("title", 0, [_url(TT_DAIHOI_1)], "TUỔI TRẺ", "Cuộc đua huy chương giữa đoàn TP.HCM và Hà Nội diễn ra sôi nổi tại Đại hội 2026"),
            _slot("title", 0, [_url(TN_BASKET_3)], "THANH NIÊN / ĐỘC LẬP", "Đoàn thể thao TP.HCM liên tiếp gặt hái vàng ở các môn tập thể và thế mạnh"),
            _slot("sentence", 1, [_url(TT_DAIHOI_1)], "TUỔI TRẺ", "Đoàn chủ nhà TP.HCM chạm mốc 133 huy chương vàng tính đến tối 30 tháng 11"),
            _slot("sentence", 2, [_ddgs("ban sung Dai hoi The thao toan quoc Vietnam shooting")], "BING SEARCH", "Đội tuyển bắn súng Hà Nội đóng góp bốn huy chương vàng trong ngày 30 tháng 11"),
            _slot("sentence", 3, [_url(TT_VOLLEY_2)], "TUỔI TRẺ / NHƯ HUY", "Đoàn Quân Đội giữ hạng ba với 62 huy chương vàng, xếp trên Công an Nhân dân"),
            _slot("sentence", 4, [_url(VNE_BASKET_3)], "VNEXPRESS", "Chiến thắng ở các môn thế mạnh giúp TP.HCM củng cố ngôi đầu bảng tổng sắp"),
        ],
    },

    # 07 (Nam — BÓNG RỔ NỮ TP.HCM VÔ ĐỊCH ĐẠI HỘI LẦN THỨ TƯ LIÊN TIẾP)
    {
        "id": 7,
        "art_id": "art_07",
        "group": "ĐẠI HỘI THỂ THAO TOÀN QUỐC 2026",
        "title": "Cặp song sinh Việt kiều Thảo My và Thảo Vy giúp bóng rổ nữ TP.HCM vô địch Đại hội lần thứ tư liên tiếp",
        "summary": (
            "Tối 30 tháng 11 tại nhà thi đấu Lãnh Binh Thăng chật kín khán giả, trận chung kết bóng rổ nữ năm đấu năm Đại hội Thể thao toàn quốc 2026 đã chứng kiến chiến thắng áp đảo 86-64 của TP.HCM trước Hà Nội. "
            "Cặp chị em song sinh Việt kiều Mỹ Trương Thảo My và Trương Thảo Vy nhập cuộc bùng nổ khi phối hợp ăn ý cùng tuyển thủ quốc gia Nguyễn Thị Tiểu Duy, tay ném xuất sắc nhất trận với 21 điểm. "
            "Dù các cô gái Hà Nội chơi kiên cường ở hiệp ba để có lúc thu hẹp cách biệt xuống còn sáu điểm, khả năng phòng ngự chắc chắn và bản lĩnh cuối trận giúp đội chủ nhà bứt lên giành thắng lợi chung cuộc. "
            "Kết quả này đưa bóng rổ nữ TP.HCM lập kỷ lục giành huy chương vàng bốn kỳ Đại hội Thể thao toàn quốc liên tiếp."
        ),
        "source": "Thanh Niên / VnExpress / Tiền Phong",
        "news_source": "THANH NIÊN / VNEXPRESS",
        "credit": "THANH NIÊN / VNEXPRESS",
        "stat_badges": {
            "1": {"label": "CHUNG KẾT BÓNG RỔ NỮ 5X5", "value": "TP.HCM 86-64 HÀ NỘI", "sub": "Nhà thi đấu Lãnh Binh Thăng tối 30/11"},
            "2": {"label": "NGÔI SAO TỎA SÁNG", "value": "THẢO MY - THẢO VY & TIỂU DUY", "sub": "Tiểu Duy dẫn đầu bảng điểm với 21 điểm"},
            "4": {"label": "THỐNG TRỊ TUYỆT ĐỐI", "value": "4 KỲ ĐẠI HỘI LIÊN TIẾP", "sub": "Bóng rổ nữ TP.HCM bảo vệ thành công tấm HCV"},
        },
        "slots": [
            _slot("title", 0, [_url(TN_BASKET_1)], "THANH NIÊN / ĐỘC LẬP", "Trương Thảo My thi đấu bùng nổ giúp bóng rổ nữ TP.HCM áp đảo ở chung kết"),
            _slot("title", 0, [_url(TN_BASKET_3)], "THANH NIÊN / ĐỘC LẬP", "Niềm vui vỡ òa của tuyển bóng rổ nữ TP.HCM với lần thứ tư liên tiếp đoạt HCV"),
            _slot("sentence", 1, [_url(VNE_BASKET_1)], "VNEXPRESS", "Nhà thi đấu Lãnh Binh Thăng chật kín người hâm mộ tối 30 tháng 11"),
            _slot("sentence", 2, [_url(TN_BASKET_2), _url(VNE_BASKET_2)], "THANH NIÊN / VNEXPRESS", "Cặp song sinh Thảo My - Thảo Vy cùng Nguyễn Thị Tiểu Duy tạo sức tấn công hủy diệt"),
            _slot("sentence", 3, [_url(VNE_BASKET_3)], "VNEXPRESS", "Hà Nội nỗ lực bám đuổi ở hiệp ba nhưng không thể ngăn sức mạnh của đội chủ nhà"),
            _slot("sentence", 4, [_url(TN_BASKET_3)], "THANH NIÊN / ĐỘC LẬP", "Bóng rổ nữ TP.HCM khẳng định vị thế số một qua bốn kỳ Đại hội liên tiếp"),
        ],
    },

    # 08 (Nữ — THANH THÚY TỎA SÁNG GIÚP BÓNG CHUYỀN NỮ TÂY NINH THẮNG QUÂN ĐỘI 3-2)
    {
        "id": 8,
        "art_id": "art_08",
        "group": "ĐẠI HỘI THỂ THAO TOÀN QUỐC 2026",
        "title": "Trần Thị Thanh Thúy tỏa sáng giúp bóng chuyền nữ Tây Ninh thắng ngược Quân Đội 3-2",
        "summary": (
            "Chiều 30 tháng 11 tại nhà thi đấu Rạch Miễu, khán giả đã được chứng kiến màn so tài nghẹt thở kéo dài năm set ở bảng D môn bóng chuyền nữ giữa Tây Ninh và đương kim vô địch quốc gia Quân Đội. "
            "Khởi đầu chệch choạc khi để thua 16-25 ở ván một, ngôi sao vừa trở về từ Nhật Bản Trần Thị Thanh Thúy đã kịp thời lên tiếng bằng những pha đập bóng uy lực giúp Tây Ninh thắng liền hai ván sau với cùng tỷ số 26-24. "
            "Ở thế chân tường, Hoàng Thị Kiều Trinh giúp đội bóng áo lính thắng lại 25-21 ở ván bốn để đưa trận đấu vào ván năm quyết định. "
            "Trong cuộc giằng co từng điểm số đến 17 đều, bản lĩnh của Thanh Thúy đúng lúc mang về chiến thắng 19-17, khép lại màn lội ngược dòng 3-2 đầy cảm xúc cho Tây Ninh."
        ),
        "source": "Thanh Niên / Tuổi Trẻ",
        "news_source": "THANH NIÊN / TUỔI TRẺ",
        "credit": "THANH NIÊN / TUỔI TRẺ",
        "stat_badges": {
            "1": {"label": "ĐẠI CHIẾN 5 SET NGÀY 30/11", "value": "TÂY NINH 3-2 QUÂN ĐỘI", "sub": "Tỷ số các ván: 16-25, 26-24, 26-24, 21-25, 19-17"},
            "2": {"label": "ĐẦU TÀU TÂY NINH", "value": "TRẦN THỊ THANH THÚY", "sub": "Ghi nhiều điểm quyết định trong các ván bản lề"},
        },
        "slots": [
            _slot("title", 0, [_url(TN_VOLLEY_1)], "THANH NIÊN / HUY VŨ", "Trần Thị Thanh Thúy bật cao đập bóng vượt qua hàng chắn đội Quân Đội"),
            _slot("title", 0, [_url(TT_VOLLEY_3)], "TUỔI TRẺ / ĐỨC KHUÊ", "Các cô gái Tây Ninh vỡ òa niềm vui sau chiến thắng 3-2 nghẹt thở"),
            _slot("sentence", 1, [_url(TT_VOLLEY_1)], "TUỔI TRẺ / NHƯ HUY", "Nhà thi đấu Rạch Miễu bùng nổ với màn đối đầu giữa Tây Ninh và Quân Đội"),
            _slot("sentence", 2, [_url(TN_VOLLEY_1)], "THANH NIÊN / HUY VŨ", "Thanh Thúy dẫn dắt lối chơi giúp Tây Ninh thắng liền hai ván 26-24"),
            _slot("sentence", 3, [_url(TN_VOLLEY_2), _url(TT_VOLLEY_2)], "THANH NIÊN / TUỔI TRẺ", "Đội Quân Đội phản công mạnh mẽ với sự xuất sắc của Hoàng Thị Kiều Trinh"),
            _slot("sentence", 4, [_url(TT_VOLLEY_3)], "TUỔI TRẺ / ĐỨC KHUÊ", "Tây Ninh thắng kịch tính 19-17 ở ván năm để giành thắng lợi chung cuộc"),
        ],
    },

    # 09 (Nam — BILLIARDS ĐẠI HỘI 2026: ĐOÀN MINH KIỆT ĐOẠT HCV CAROM 3 BĂNG)
    {
        "id": 9,
        "art_id": "art_09",
        "group": "ĐẠI HỘI THỂ THAO TOÀN QUỐC 2026",
        "title": "Billiards Đại hội 2026: Đoàn Minh Kiệt liên tiếp ghi sê-ri lớn giành HCV carom 3 băng",
        "summary": (
            "Trận chung kết nội dung carom ba băng nam môn billiards tại nhà thi đấu Nguyễn Du chiều 30 tháng 11 chứng kiến màn ngược dòng mãn nhãn của cơ thủ Đoàn Minh Kiệt đơn vị Bắc Ninh trước Nguyễn Nhất Hòa đơn vị Gia Lai. "
            "Bị đối thủ tung sê-ri chín điểm dẫn trước 12-0 ngay đầu trận, Minh Kiệt lập tức đáp trả bằng sê-ri chín điểm ở lượt cơ thứ năm rồi bùng nổ với sê-ri 10 điểm ở lượt cơ thứ tám để dẫn ngược 22-13. "
            "Bước sang hiệp hai, tay cơ Bắc Ninh tiếp tục duy trì cảm giác ghi điểm hoàn hảo với các sê-ri tám và bảy điểm để khép lại trận đấu với tỷ số 40-27 chỉ sau 16 lượt cơ. "
            "Hiệu suất trung bình 2,5 điểm mỗi lượt cơ giúp Đoàn Minh Kiệt xứng đáng bước lên bục cao nhất, trong khi Trần Thanh Lực và Nguyễn Văn Tài nhận đồng huy chương đồng."
        ),
        "source": "Thanh Niên",
        "news_source": "THANH NIÊN",
        "credit": "THANH NIÊN",
        "stat_badges": {
            "1": {"label": "CHUNG KẾT CAROM 3 BĂNG", "value": "MINH KIỆT 40-27 NHẤT HÒA", "sub": "Kết thúc chóng vánh chỉ sau 16 lượt cơ"},
            "2": {"label": "CHUỖI GHI ĐIỂM BÙNG NỔ", "value": "SÊ-RI 7, 8, 9 VÀ 10 ĐIỂM", "sub": "Hiệu suất cực cao đạt 2,5 điểm mỗi lượt cơ"},
        },
        "slots": [
            _slot("title", 0, [_url(TN_BILL_1)], "THANH NIÊN", "Cơ thủ Đoàn Minh Kiệt thi đấu thăng hoa trong trận chung kết carom ba băng"),
            _slot("title", 0, [_ddgs("3 cushion carom billiards tournament match")], "BING SEARCH", "Màn so tài đỉnh cao tại nhà thi đấu Nguyễn Du chiều 30 tháng 11"),
            _slot("sentence", 1, [_url(TN_NHATHOA)], "THANH NIÊN / GIA LAI", "Đoàn Minh Kiệt vượt qua Nguyễn Nhất Hòa để mang về tấm HCV cho Bắc Ninh"),
            _slot("sentence", 2, [_ddgs("billiards carom 3 cushion player shot")], "BING SEARCH", "Cơ thủ Bắc Ninh liên tiếp tung ra sê-ri chín và mười điểm để lội ngược dòng"),
            _slot("sentence", 3, [_url(TN_BILL_1)], "THANH NIÊN", "Minh Kiệt khép lại trận chung kết 40-27 chỉ sau 16 lượt cơ"),
            _slot("sentence", 4, [_ddgs("carom billiards table balls close up")], "BING SEARCH", "Hiệu suất 2,5 điểm mỗi lượt cơ khẳng định phong độ ấn tượng của nhà vô địch"),
        ],
    },

    # 10 (Nữ — CUNG THỦ LỘC THỊ ĐÀO GIÀNH 4 HCV VÀ PHÁ KỶ LỤC ĐẠI HỘI)
    {
        "id": 10,
        "art_id": "art_10",
        "group": "ĐẠI HỘI THỂ THAO TOÀN QUỐC 2026",
        "title": "Cung thủ Lộc Thị Đào giành 4 HCV và phá kỷ lục Đại hội Thể thao toàn quốc 2026",
        "summary": (
            "Ở môn bắn cung tại Đại hội Thể thao toàn quốc 2026, nữ cung thủ kỳ cựu Lộc Thị Đào vừa có kỳ đại hội thành công nhất trong sự nghiệp thi đấu đỉnh cao. "
            "Cô xuất sắc giành tới bốn huy chương vàng ở các nội dung 70 mét hai lần, 60 mét, đấu loại trực tiếp cá nhân và đồng đội nữ, bên cạnh hai huy chương bạc ở nội dung 50 mét và đồng đội hỗn hợp. "
            "Đáng tự hào hơn, tại cự ly 60 mét, Lộc Thị Đào còn phá vỡ kỷ lục đại hội để vượt xa thành tích ba huy chương vàng của chính mình cách đây bốn năm. "
            "Màn trở lại đầy bản lĩnh sau những giải đấu chưa trọn vẹn giúp nữ cung thủ tự tin hướng tới mục tiêu chinh phục huy chương vàng tại SEA Games 34."
        ),
        "source": "Thanh Niên",
        "news_source": "THANH NIÊN",
        "credit": "THANH NIÊN / NVCC",
        "stat_badges": {
            "1": {"label": "BẢNG VÀNG BẮN CUNG 2026", "value": "4 HCV • 2 HCB • 1 KỶ LỤC", "sub": "Thành tích tốt nhất sự nghiệp của Lộc Thị Đào"},
            "3": {"label": "CỘT MỐC CHUYÊN MÔN", "value": "PHÁ KỶ LỤC CỰ LY 60M", "sub": "Tạo đà tâm lý vững vàng hướng tới SEA Games 34"},
        },
        "slots": [
            _slot("title", 0, [_url(TN_ARCH_1)], "THANH NIÊN / NVCC", "Nữ cung thủ Lộc Thị Đào tỏa sáng rực rỡ tại Đại hội Thể thao toàn quốc 2026"),
            _slot("title", 0, [_url(TN_ARCH_2)], "THANH NIÊN / NVCC", "Lộc Thị Đào khẳng định bản lĩnh trở lại mạnh mẽ trên trường bắn"),
            _slot("sentence", 1, [_url(TN_ARCH_1)], "THANH NIÊN / NVCC", "Kỳ đại hội thành công nhất sự nghiệp của cung thủ Lộc Thị Đào"),
            _slot("sentence", 2, [_ddgs("Olympic archery target women athlete")], "BING SEARCH", "Cô thống trị bốn nội dung giành huy chương vàng và có thêm hai huy chương bạc"),
            _slot("sentence", 3, [_url(TN_ARCH_2)], "THANH NIÊN / NVCC", "Lộc Thị Đào thiết lập kỷ lục đại hội mới ở nội dung bắn cung 60 mét"),
            _slot("sentence", 4, [_ddgs("women archery Olympic style shooting")], "BING SEARCH", "Bước đệm quan trọng để nữ cung thủ hướng tới đấu trường SEA Games 34"),
        ],
    },

    # 11 (Nam — ÁN PHẠT DOPING ASIAD 2026 & TAY VỢT TỪNG THẮNG THÙY LINH)
    {
        "id": 11,
        "art_id": "art_11",
        "group": "THỂ THAO CHÂU Á",
        "title": "Ba VĐV bị xử lý doping Asiad 2026 và tay vợt từng thắng Nguyễn Thùy Linh nhận án cấm",
        "summary": (
            "Hội đồng Olympic châu Á vừa công bố quyết định xử lý ba trường hợp vi phạm quy định chống doping tại Asiad 2026 ở Nhật Bản, gồm hai vận động viên người Uzbekistan và một võ sĩ karate Turkmenistan. "
            "Cùng thời điểm, Liên đoàn Cầu lông thế giới BWF cũng ban hành án cấm thi đấu ba tháng đến hết ngày 20 tháng 12 đối với tài năng trẻ Thái Lan Pitchamon Opatniputh do mẫu thử lấy tại Asiad dương tính với chất lợi tiểu furosemide. "
            "Đáng chú ý, tay vợt 19 tuổi người Thái Lan chính là người đã ba lần liên tiếp đánh bại tay vợt số một Việt Nam Nguyễn Thùy Linh ở các giải đấu lớn trong năm 2026. "
            "Ngoài ra, chân chạy điền kinh Kazakhstan từng đối đầu Nguyễn Khánh Linh là Aiana Bolatbekkyzy cũng bị phát hiện chất cấm steroid, trong khi tính đến cuối tháng 11 không có vận động viên Việt Nam nào vi phạm."
        ),
        "source": "Tuổi Trẻ",
        "news_source": "TUỔI TRẺ",
        "credit": "TUỔI TRẺ",
        "stat_badges": {
            "2": {"label": "ÁN PHẠT TỪ BWF", "value": "CẤM PITCHAMON 3 THÁNG", "sub": "Dương tính furosemide ở mẫu thử ngày 17/09 tại Asiad"},
            "4": {"label": "ĐOÀN THỂ THAO VIỆT NAM", "value": "0 CA VI PHẠM DOPING", "sub": "Tính đến báo cáo ngày 28/11 của Cơ quan Kiểm tra quốc tế"},
        },
        "slots": [
            _slot("title", 0, [_url(TT_DOP_3)], "TUỔI TRẺ / BAT", "Tay vợt cầu lông Thái Lan Pitchamon Opatniputh nhận án cấm thi đấu ba tháng"),
            _slot("title", 0, [_ddgs("women 1500m track and field athletics Asian")], "BING SEARCH", "Chân chạy Kazakhstan Aiana Bolatbekkyzy cũng vướng nghi án chất cấm"),
            _slot("sentence", 1, [_ddgs("Olympic Council of Asia OCA conference")], "BING SEARCH", "Hội đồng Olympic châu Á công bố xử lý các trường hợp vi phạm doping tại Asiad 2026"),
            _slot("sentence", 2, [_url(TT_DOP_3)], "TUỔI TRẺ / BAT", "Pitchamon dương tính với furosemide trong mẫu thử lấy hồi tháng chín"),
            _slot("sentence", 3, [_ddgs("Nguyen Thuy Linh badminton tournament match")], "BING SEARCH", "Tay vợt Thái Lan từng ba lần vượt qua Nguyễn Thùy Linh trong năm 2026"),
            _slot("sentence", 4, [_ddgs("Nguyen Thi Oanh Nguyen Khanh Linh athletics")], "BING SEARCH", "Điền kinh Việt Nam từng nhiều lần so tài cùng đối thủ Kazakhstan ở các cự ly trung bình"),
        ],
    },

    # 12 (Nữ — ESPORTS VIỆT NAM HỤT VÔ ĐỊCH FREE FIRE THẾ GIỚI 2026)
    {
        "id": 12,
        "art_id": "art_12",
        "group": "ESPORTS QUỐC TẾ",
        "title": "Esports Việt Nam hụt chức vô địch thế giới Free Fire 2026 dù dẫn đầu bảng điểm",
        "summary": (
            "Tại vòng chung kết Giải vô địch thế giới Free Fire 2026 vừa khép lại ở Bangkok, hai đại diện Việt Nam là P Esports và Team Flash trải qua kịch bản đầy tiếc nuối dù thi đấu vượt trội về mặt điểm số. "
            "Sau mười ván đấu, P Esports dẫn đầu toàn giải với 160 điểm cùng 102 pha hạ gục đối thủ, trong khi Team Flash cũng có tới 147 điểm. "
            "Tuy nhiên, thể thức thi đấu Champion Rush quy định đội nào vượt mốc 110 điểm rồi giành chiến thắng thêm một ván sẽ lập tức đăng quang, tạo điều kiện cho Fluxo W7M của Brazil với chỉ 145 điểm thắng ván mười để đoạt cúp. "
            "Kết quả nghịch lý khiến P Esports ngậm ngùi nhận ngôi á quân kèm 160000 USD tiền thưởng thay vì 350000 USD cho nhà vô địch, còn Team Flash xếp hạng tư nhận 65000 USD."
        ),
        "source": "Tuổi Trẻ",
        "news_source": "TUỔI TRẺ",
        "credit": "TUỔI TRẺ / GARENA",
        "stat_badges": {
            "2": {"label": "DẪN ĐẦU BẢNG ĐIỂM", "value": "P ESPORTS: 160 ĐIỂM", "sub": "Cao nhất giải nhưng thiếu chiến thắng chốt hạ"},
            "3": {"label": "LUẬT CHAMPION RUSH", "value": "FLUXO W7M ĐĂNG QUANG", "sub": "Đội Brazil vô địch với 145 điểm nhờ thắng ván 10"},
            "4": {"label": "TIỀN THƯỞNG CHUNG CUỘC", "value": "Á QUÂN 160000 USD", "sub": "Team Flash hạng tư (65000 USD); nhà vô địch 350000 USD"},
        },
        "slots": [
            _slot("title", 0, [_ddgs("Free Fire World Series FFWS stage arena")], "BING SEARCH", "Giải vô địch thế giới Free Fire 2026 khép lại đầy kịch tính tại Bangkok"),
            _slot("title", 0, [_url(TT_FF_2)], "TUỔI TRẺ / GARENA", "Team Flash cũng thi đấu ấn tượng tại vòng chung kết ở Bangkok"),
            _slot("sentence", 1, [_ddgs("esports arena tournament stage crowd")], "BING SEARCH", "Hai đại diện Việt Nam tạo thế áp đảo trước 12 đội mạnh nhất thế giới"),
            _slot("sentence", 2, [_url(TT_FF_2)], "TUỔI TRẺ / GARENA", "P Esports ghi 160 điểm và dẫn đầu thông số hạ gục sau mười ván"),
            _slot("sentence", 3, [_ddgs("Fluxo esports Free Fire champion")], "BING SEARCH", "Thể thức Champion Rush giúp đại diện Brazil lật ngược thế cờ ở ván cuối"),
            _slot("sentence", 4, [_ddgs("esports championship trophy stage")], "BING SEARCH", "P Esports nhận 160000 USD tiền thưởng cho vị trí á quân thế giới"),
        ],
    },

    # 13 (Nam — VÁN 6 GIẢI VUA CỜ 2026: SINDAROV HẠ GUKESH SAU 25 NƯỚC)
    {
        "id": 13,
        "art_id": "art_13",
        "group": "CỜ VUA THẾ GIỚI",
        "title": "Ván 6 giải Vua cờ 2026: Javokhir Sindarov hạ Gukesh Dommaraju chỉ sau 25 nước đi",
        "summary": (
            "Đêm 30 tháng 11 theo giờ Việt Nam tại Thụy Sĩ, ván đấu thứ sáu trận tranh ngôi Vua cờ thế giới 2026 đã chứng kiến chiến thắng chóng vánh và đầy thuyết phục của kỳ thủ thách đấu Javokhir Sindarov trước đương kim vô địch Gukesh Dommaraju. "
            "Bất chấp việc phải cầm quân Đen và đang nắm lợi thế dẫn điểm, kỳ thủ trẻ Uzbekistan táo bạo tung ra khai cuộc Sicilian Accelerated Dragon vốn rất hiếm khi xuất hiện tại chung kết thế giới kể từ năm 1969. "
            "Thế trận phản công sắc bén cùng nước thí xe táo bạo khiến Gukesh lúng túng cạn thời gian và buộc phải bắt tay nhận thua chỉ sau 25 nước đi. "
            "Chiến thắng thứ hai liên tiếp giúp Sindarov nới rộng tỷ số lên 4-2, đặt nhà vô địch Ấn Độ vào tình thế cực kỳ hiểm nghèo trong phần còn lại của trận đấu."
        ),
        "source": "The Guardian / Tuổi Trẻ / FIDE",
        "news_source": "THE GUARDIAN / TUỔI TRẺ",
        "credit": "TUỔI TRẺ / FIDE",
        "stat_badges": {
            "1": {"label": "VÁN 6 CHUNG KẾT THẾ GIỚI", "value": "SINDAROV THẮNG 25 NƯỚC", "sub": "Cầm quân Đen thắng áp đảo tại Geneva, Thụy Sĩ"},
            "2": {"label": "VŨ KHÍ CHIẾN THUẬT", "value": "ACCELERATED DRAGON", "sub": "Khai cuộc hiếm gặp ở chung kết thế giới từ 1969"},
            "4": {"label": "TỶ SỐ SAU 6 VÁN", "value": "SINDAROV DẪN 4-2", "sub": "Gukesh chịu áp lực cực lớn ở nửa sau cuộc đấu"},
        },
        "slots": [
            _slot("title", 0, [_url(TT_CHESS_6)], "TUỔI TRẺ / FIDE", "Javokhir Sindarov và Gukesh Dommaraju trong ván đấu thứ sáu tại Thụy Sĩ"),
            _slot("title", 0, [_url(GUARD_CHESS_6)], "THE GUARDIAN / FIDE", "Nụ cười rạng rỡ của Sindarov sau chiến thắng liên tiếp thứ hai"),
            _slot("sentence", 1, [_url(TT_CHESS_6)], "TUỔI TRẺ / FIDE", "Ván sáu chứng kiến bước ngoặt lớn trong cuộc cạnh tranh ngôi Vua cờ 2026"),
            _slot("sentence", 2, [_ddgs("wooden chess board pieces close up match")], "BING SEARCH", "Khai cuộc Accelerated Dragon mang lại hiệu quả bất ngờ cho quân Đen"),
            _slot("sentence", 3, [_url(TT_CHESS_6)], "TUỔI TRẺ / FIDE", "Đương kim vô địch Gukesh đầu hàng ở nước 25 trước sức ép thời gian"),
            _slot("sentence", 4, [_url(GUARD_CHESS_6)], "THE GUARDIAN / FIDE", "Sindarov chạm một tay vào danh hiệu Vua cờ khi dẫn trước 4-2"),
        ],
    },

    # 14 (Nữ — XÁC ĐỊNH 8 ĐỘI ĐẦU TIÊN VÀO VÒNG 1/8 U17 WORLD CUP)
    {
        "id": 14,
        "art_id": "art_14",
        "group": "U17 WORLD CUP 2026",
        "title": "Xác định 8 đội đầu tiên vào vòng 1/8 U17 World Cup 2026",
        "summary": (
            "Loạt trận đầu tiên của vòng 32 đội tại U17 World Cup 2026 diễn ra tối 30 tháng 11 đã xác định tám tấm vé đầu tiên bước vào vòng 16 đội mạnh nhất. "
            "Các ứng cử viên vô địch đều phô diễn sức mạnh vượt trội khi U17 Brazil thắng đậm Mozambique 5-0 trong hiệp hai bùng nổ, Italy hạ Tajikistan 3-0, còn Argentina và Tây Ban Nha cùng giành thắng lợi 4-1 trước Mexico và Uzbekistan. "
            "Trong khi đó, đội cùng bảng với U17 Việt Nam là U17 Bỉ đánh bại Saudi Arabia 2-0, còn U17 Morocco dễ dàng vượt qua Chile 4-1. "
            "Kịch tính nhất là màn rượt đuổi tỷ số 2-2 giữa Croatia và Uruguay trước khi đại diện châu Âu thắng 6-5 trên chấm luân lưu, cùng tấm vé đi tiếp của Cộng hòa Ireland sau loạt sút luân lưu thắng Bờ Biển Ngà 4-2."
        ),
        "source": "Thanh Niên / Dân Trí",
        "news_source": "THANH NIÊN / DÂN TRÍ",
        "credit": "DÂN TRÍ / THANH NIÊN / FIFA",
        "stat_badges": {
            "2": {"label": "CƠN MƯA BÀN THẮNG", "value": "BRAZIL 5-0 • ARGENTINA 4-1", "sub": "Tây Ban Nha 4-1; Italy 3-0; Morocco 4-1"},
            "4": {"label": "ĐỊNH ĐOẠT LUÂN LƯU", "value": "CROATIA 6-5 • IRELAND 4-2", "sub": "Croatia vượt qua Uruguay sau trận hòa 2-2"},
        },
        "slots": [
            _slot("title", 0, [_url(DT_U17_CRO)], "DÂN TRÍ / FIFA", "U17 Croatia ăn mừng chiến thắng nghẹt thở trước Uruguay trên chấm luân lưu"),
            _slot("title", 0, [_url(DT_U17_BRA)], "DÂN TRÍ / FIFA", "U17 Brazil bùng nổ với năm bàn thắng trong hiệp hai trước Mozambique"),
            _slot("sentence", 1, [_ddgs("Italy national youth football team celebration")], "BING SEARCH", "Tám đại diện đầu tiên ghi tên vào vòng 1/8 U17 World Cup 2026"),
            _slot("sentence", 2, [_url(TN_U17_BRA), _url(DT_U17_BRA)], "THANH NIÊN / DÂN TRÍ", "Brazil, Italy, Argentina và Tây Ban Nha đều thắng đậm ở vòng 32 đội"),
            _slot("sentence", 3, [_ddgs("Belgium U17 national football team match")], "BING SEARCH", "U17 Bỉ vượt qua Saudi Arabia 2-0 để đối đầu U17 Italy tại vòng 1/8"),
            _slot("sentence", 4, [_url(DT_U17_CRO)], "DÂN TRÍ / FIFA", "Croatia hạ Uruguay 6-5 trên loạt sút 11 mét để hẹn gặp Argentina"),
        ],
    },

    # 15 (Nam — NEYMAR VƯỢT MỐC 500 BÀN THẮNG SỰ NGHIỆP)
    {
        "id": 15,
        "art_id": "art_15",
        "group": "BÓNG ĐÁ THẾ GIỚI",
        "title": "Neymar vượt cột mốc 500 bàn thắng sự nghiệp trong chiến thắng của Santos",
        "summary": (
            "Ngôi sao người Brazil Neymar vừa điền tên mình vào ngôi đền huyền thoại khi chính thức cán mốc 500 bàn thắng trong sự nghiệp thi đấu chuyên nghiệp. "
            "Trong trận đấu giữa Santos và Vitória tại giải vô địch quốc gia Brazil, tiền đạo 34 tuổi đóng góp một kiến tạo trước khi thực hiện cú sút phạt hàng rào đẳng cấp ở hiệp hai để ghi bàn thắng thứ 500. "
            "Chưa dừng lại ở đó, Neymar tiếp tục sút thành công quả phạt đền ở phút 83, ấn định thắng lợi 3-2 cho Santos và nâng tổng thành tích cá nhân lên 501 bàn. "
            "Chia sẻ sau trận đấu, anh bày tỏ niềm tự hào lớn khi đạt được con số đồ sộ này ở vai trò của một cầu thủ chạy cánh và tiền vệ tấn công."
        ),
        "source": "BBC Sport / beIN Sports",
        "news_source": "BBC SPORT / BEIN SPORTS",
        "credit": "BING SEARCH",
        "stat_badges": {
            "2": {"label": "SANTOS THẮNG VITÓRIA 3-2", "value": "CÚ ĐÚP + 1 KIẾN TẠO", "sub": "Ghi bàn từ đá phạt trực tiếp và phạt đền phút 83"},
            "3": {"label": "CỘT MỐC LỊCH SỬ", "value": "501 BÀN SỰ NGHIỆP", "sub": "Santos (162), PSG (126), Barca (114), Brazil (80)..."},
        },
        "slots": [
            _slot("title", 0, [_ddgs("Neymar Santos celebration 2025 2026")], "BING SEARCH", "Neymar tỏa sáng giúp Santos đánh bại Vitória với tỷ số 3-2"),
            _slot("title", 0, [_ddgs("Neymar Brazil football free kick")], "BING SEARCH", "Tiền đạo 34 tuổi chính thức vượt cột mốc 500 bàn thắng sự nghiệp"),
            _slot("sentence", 1, [_ddgs("Neymar Santos match dribble action")], "BING SEARCH", "Dấu mốc đáng nhớ trong sự nghiệp thi đấu lẫy lừng của Neymar"),
            _slot("sentence", 2, [_ddgs("Neymar free kick goal Santos")], "BING SEARCH", "Cú sút phạt hàng rào mẫu mực mang về bàn thắng thứ 500 cho siêu sao Brazil"),
            _slot("sentence", 3, [_ddgs("Neymar Santos celebration goal match")], "BING SEARCH", "Bàn thắng thứ 501 trên chấm phạt đền phút 83 ấn định ba điểm cho Santos"),
            _slot("sentence", 4, [_ddgs("Neymar smiling Santos fans")], "BING SEARCH", "Neymar tự hào với thành tích ghi bàn hiếm có đối với một cầu thủ chạy cánh"),
        ],
    },

    # 16 (Nữ — KHỦNG HOẢNG MANCHESTER UNITED: POCHETTINO CẢNH BÁO XUỐNG HẠNG)
    {
        "id": 16,
        "art_id": "art_16",
        "group": "NGOẠI HẠNG ANH",
        "title": "Báo động đỏ tại Manchester United: Pochettino cảnh báo nguy cơ xuống hạng, lãnh đạo bơm tiền tháng 1",
        "summary": (
            "Không khí tại Old Trafford đang trở nên u ám hơn bao giờ hết sau khi Manchester United thua hai trận liên tiếp với tỷ số 0-4 trước Liverpool và Brentford, nối dài mạch 10 trận không thắng và tụt xuống vị trí thứ 19 trên bảng xếp hạng. "
            "Huấn luyện viên Mauricio Pochettino ví tình thế hiện tại như quả cầu tuyết đang lăn xuống núi, đồng thời kêu gọi toàn đội và người hâm mộ chấm dứt sự độc hại để cùng nhau vượt qua cuộc chiến trụ hạng. "
            "Cựu thủ quân Gary Neville thẳng thắn nhận xét hàng phòng ngự Quỷ đỏ hiện chỉ ở trình độ giải hạng Nhất, khuyên Pochettino chuyển sang sơ đồ năm tiền vệ và phải mua gấp hai hậu vệ. "
            "Trước nguy cơ tổn thất hàng trăm triệu bảng nếu rớt hạng, tập đoàn INEOS đã bật đèn xanh tăng mạnh ngân sách chuyển nhượng tháng 1 để bổ sung trung vệ, hậu vệ trái và tiền đạo."
        ),
        "source": "BBC Sport / Sky Sports / VnExpress",
        "news_source": "BBC SPORT / SKY SPORTS",
        "credit": "BBC SPORT / VNEXPRESS",
        "stat_badges": {
            "1": {"label": "KHỦNG HOẢNG TRẦM TRỌNG", "value": "HẠNG 19 • 10 TRẬN KHÔNG THẮNG", "sub": "Lần đầu từ 1963 thua 2 trận liên tiếp cách biệt 4 bàn"},
            "2": {"label": "THÔNG ĐIỆP POCHETTINO", "value": "QUẢ CẦU TUYẾT LAO DỐC", "sub": "Kêu gọi nội bộ ngừng độc hại trước chuyến làm khách Newcastle"},
            "4": {"label": "PHẢN ỨNG TỪ INEOS", "value": "BƠM TIỀN THÁNG 01", "sub": "Ưu tiên chiêu mộ 2 hậu vệ và 1 tiền đạo cứu vãn mùa giải"},
        },
        "slots": [
            _slot("title", 0, [_url(BBC_MU_1)], "BBC SPORT", "Huấn luyện viên Mauricio Pochettino cùng Harry Maguire và Bruno Fernandes thất thần sau trận thua Brentford 0-4"),
            _slot("title", 0, [_url(VNE_MU_1)], "VNEXPRESS / REUTERS", "Nỗi thất vọng bao trùm Old Trafford khi Manchester United rơi xuống nhóm xuống hạng"),
            _slot("sentence", 1, [_url(VNE_MU_2)], "VNEXPRESS / AP", "Hai thất bại 0-4 liên tiếp đẩy Quỷ đỏ xuống vị trí thứ 19 Ngoại hạng Anh"),
            _slot("sentence", 2, [_url(BBC_MU_2)], "BBC SPORT", "Pochettino ví đội bóng như quả cầu tuyết lao dốc và kêu gọi toàn đội đoàn kết"),
            _slot("sentence", 3, [_url(VNE_MU_4)], "VNEXPRESS / AP", "Gary Neville đánh giá hàng thủ Manchester United hiện chỉ ngang tầm hạng Nhất"),
            _slot("sentence", 4, [_url(BBC_MU_3), _url(VNE_MU_3)], "BBC SPORT / VNEXPRESS", "Ban lãnh đạo INEOS chuẩn bị tăng quỹ chuyển nhượng tháng 1 để tránh kịch bản rớt hạng"),
        ],
    },

    # 17 (Nam — MAN CITY KHIẾU NẠI 5 TÌNH HUỐNG TRỌNG TÀI TỚI PRO REF)
    {
        "id": 17,
        "art_id": "art_17",
        "group": "NGOẠI HẠNG ANH",
        "title": "Manchester City gửi văn bản khiếu nại 5 tình huống trọng tài tới Pro Ref",
        "summary": (
            "Ban lãnh đạo Manchester City vừa gửi thư khiếu nại chính thức lên cơ quan quản lý trọng tài Ngoại hạng Anh Pro Ref để yêu cầu giải trình về năm tình huống gây tranh cãi trong trận hòa Arsenal 2-2 tại sân Emirates. "
            "Tâm điểm bức xúc là pha đánh đầu của Josko Gvardiol chạm tay tiền đạo Viktor Gyokeres ở phút bù giờ 96 nhưng không được thổi phạt đền. "
            "Ngoài ra, đội bóng thành Manchester còn liệt kê hai lần Jeremy Doku bị kéo tóc bởi Jurrien Timber và Bruno Guimaraes, pha vào bóng muộn của Max Dowman với Marc Guehi cùng tình huống Gabriel va chạm với thủ môn Gianluigi Donnarumma trước bàn gỡ hòa. "
            "Manchester City tỏ ra đặc biệt bất bình khi Pro Ref đến nay vẫn chưa đưa ra lời giải thích cụ thể hoặc xin lỗi công khai như một số sự cố trọng tài đầu mùa."
        ),
        "source": "BBC Sport / Sky Sports / VnExpress",
        "news_source": "BBC SPORT / SKY SPORTS",
        "credit": "VNEXPRESS / SKY SPORTS",
        "stat_badges": {
            "1": {"label": "VĂN BẢN GỬI PRO REF", "value": "KHIẾU NẠI 5 TÌNH HUỐNG", "sub": "Từ trận hòa Arsenal 2-2 tại sân Emirates"},
            "2": {"label": "TÌNH HUỐNG PHÚT 96", "value": "CHẠM TAY VIKTOR GYOKERES", "sub": "VAR từ chối quả phạt đền sau cú đánh đầu của Gvardiol"},
        },
        "slots": [
            _slot("title", 0, [_url(VNE_MC_2)], "VNEXPRESS / REUTERS", "Pha chạm tay gây tranh cãi dữ dội của Viktor Gyokeres ở phút 96"),
            _slot("title", 0, [_url(VNE_MC_3)], "VNEXPRESS / REUTERS", "Erling Haaland chất vấn trọng tài John Brooks ngay sau tiếng còi mãn cuộc"),
            _slot("sentence", 1, [_url(SKY_MC_1)], "SKY SPORTS", "Manchester City yêu cầu Pro Ref giải trình chính thức năm quyết định tại Emirates"),
            _slot("sentence", 2, [_url(VNE_MC_1)], "VNEXPRESS / REUTERS", "Tình huống từ chối phạt đền ở phút bù giờ cuối khiến nửa xanh thành Manchester phẫn nộ"),
            _slot("sentence", 3, [_ddgs("Jeremy Doku Manchester City Arsenal")], "BING SEARCH", "Các pha phạm lỗi với Jeremy Doku và thủ môn Donnarumma cũng được đưa vào đơn khiếu nại"),
            _slot("sentence", 4, [_url(VNE_MC_3)], "VNEXPRESS / REUTERS", "Đội chủ sân Etihad bất bình vì chưa nhận được phản hồi công khai từ ông Howard Webb"),
        ],
    },

    # 18 (Nữ — CHELSEA KIÊN NHẪN BẢO VỆ HLV XABI ALONSO)
    {
        "id": 18,
        "art_id": "art_18",
        "group": "NGOẠI HẠNG ANH",
        "title": "Chelsea kiên nhẫn bảo vệ HLV Xabi Alonso bất chấp chuỗi 4 thất bại",
        "summary": (
            "Theo tiết lộ của BBC Sport ngày 30 tháng 11, ban lãnh đạo câu lạc bộ Chelsea vẫn đặt niềm tin tuyệt đối vào huấn luyện viên Xabi Alonso dù đội bóng đang trải qua giai đoạn khủng hoảng phong độ. "
            "Thất bại 2-3 trước Nottingham Forest khiến đội bóng thành London nhận tới bốn trận thua trong năm vòng gần nhất và tụt xuống vị trí thứ 11 trên bảng xếp hạng Ngoại hạng Anh. "
            "Dù một số cầu thủ trong phòng thay đồ có băn khoăn về chiến thuật phòng ngự phản công và cách truyền đạt nhân sự, giới chủ BlueCo tin rằng việc sa thải tướng sớm như quá khứ sẽ không giải quyết được vấn đề. "
            "Chelsea muốn xây dựng tính ổn định dài hạn cho Xabi Alonso trước cuộc tiếp đón Crystal Palace sắp tới, bất chấp khởi đầu của ông đang bị so sánh với người tiền nhiệm Liam Rosenior."
        ),
        "source": "BBC Sport",
        "news_source": "BBC SPORT",
        "credit": "BING SEARCH",
        "stat_badges": {
            "2": {"label": "PHONG ĐỘ GẦN ĐÂY", "value": "THUA 4 / 5 TRẬN • HẠNG 11", "sub": "Mới nhất để thua Nottingham Forest 2-3"},
            "3": {"label": "LẬP TRƯỜNG CỦA BLUECO", "value": "KHÔNG SA THẢI SỚM", "sub": "Kiên quyết giữ ổn định cho HLV Xabi Alonso"},
        },
        "slots": [
            _slot("title", 0, [_ddgs("Xabi Alonso manager press conference")], "BING SEARCH", "Huấn luyện viên Xabi Alonso vẫn nhận được sự hậu thuẫn từ thượng tầng Chelsea"),
            _slot("title", 0, [_ddgs("Chelsea football team Premier League match action")], "BING SEARCH", "Chelsea đứng hạng 11 sau chuỗi trận khó khăn tại Ngoại hạng Anh"),
            _slot("sentence", 1, [_ddgs("Xabi Alonso touchline football coach")], "BING SEARCH", "Giới chủ Chelsea khẳng định kiên nhẫn với dự án của nhà cầm quân Tây Ban Nha"),
            _slot("sentence", 2, [_ddgs("Nottingham Forest Chelsea Premier League match")], "BING SEARCH", "Trận thua Nottingham Forest 2-3 đánh dấu thất bại thứ tư trong năm vòng của Chelsea"),
            _slot("sentence", 3, [_ddgs("Chelsea football team huddle pitch")], "BING SEARCH", "Nội bộ đội bóng cần thêm thời gian thích nghi với triết lý của huấn luyện viên mới"),
            _slot("sentence", 4, [_ddgs("Stamford Bridge stadium Chelsea London")], "BING SEARCH", "Đội chủ sân Stamford Bridge quyết tâm chấm dứt vòng lặp thay tướng liên tục"),
        ],
    },

    # 19 (Nam — INTER MIAMI CỦA LIONEL MESSI SỚM BỊ LOẠI Ở MLS PLAYOFFS)
    {
        "id": 19,
        "art_id": "art_19",
        "group": "BÓNG ĐÁ MỸ",
        "title": "Inter Miami của Lionel Messi sớm bị loại ở vòng 1 MLS Cup Playoffs 2026",
        "summary": (
            "Hành trình bảo vệ ngôi vương giải bóng đá nhà nghề Mỹ của Inter Miami và siêu sao Lionel Messi vừa khép lại theo cách đầy bất ngờ ngay tại vòng một play-off. "
            "Trước đối thủ Columbus Crew, đội bóng áo hồng thảm bại 0-3 ngay trên sân nhà ở lượt đi rồi tiếp tục nhận thất bại 0-1 ở lượt về bởi bàn thắng quyết định của Santiago Rodriguez ở phút bù giờ 90+2. "
            "Dù cá nhân Messi vừa trải qua mùa giải chính chói sáng với danh hiệu Chiếc giày vàng nhờ 26 bàn thắng và 17 kiến tạo, anh cùng Luis Suarez hay Rodrigo De Paul hoàn toàn tịt ngòi trong cả hai trận play-off. "
            "Truyền thông Mỹ chỉ ra sự chắp vá ở kỳ chuyển nhượng mùa đông là nguyên nhân lớn khiến Inter Miami hụt hơi và phải kết thúc mùa giải 2026 sớm hơn dự kiến."
        ),
        "source": "The Guardian / MLS Soccer",
        "news_source": "THE GUARDIAN / MLS",
        "credit": "THE GUARDIAN / GETTY",
        "stat_badges": {
            "2": {"label": "VÒNG 1 MLS CUP PLAYOFFS", "value": "COLUMBUS CREW THẮNG 2-0", "sub": "Inter Miami thua 0-3 sân nhà và 0-1 ở phút 90+2"},
            "3": {"label": "NGHỊCH LÝ CỦA MESSI", "value": "26 BÀN • TỊT NGÒI PLAY-OFF", "sub": "Giành Chiếc giày vàng mùa chính nhưng im tiếng vòng loại trực tiếp"},
        },
        "slots": [
            _slot("title", 0, [_url(GUARD_MESSI)], "THE GUARDIAN / GETTY", "Lionel Messi thất vọng khi mùa giải 2026 của Inter Miami khép lại ngay vòng một"),
            _slot("title", 0, [_url(GUARD_COLUMBUS)], "THE GUARDIAN / MLS", "Columbus Crew tạo địa chấn khi loại nhà đương kim vô địch sau hai lượt trận"),
            _slot("sentence", 1, [_url(GUARD_MESSI)], "THE GUARDIAN / GETTY", "Nhà đương kim vô địch MLS bất ngờ dừng bước sớm trước Columbus Crew"),
            _slot("sentence", 2, [_url(GUARD_COLUMBUS)], "THE GUARDIAN / MLS", "Bàn thắng phút 90+2 ở trận lượt về đặt dấu chấm hết cho tham vọng của Inter Miami"),
            _slot("sentence", 3, [_ddgs("Lionel Messi Inter Miami 2026 match")], "BING SEARCH", "Messi ghi 26 bàn ở mùa chính nhưng không thể lập công tại loạt đấu play-off"),
            _slot("sentence", 4, [_ddgs("Inter Miami Nu Stadium football")], "BING SEARCH", "Đội bóng bang Florida đối diện nhiều dấu hỏi về công tác chuyển nhượng"),
        ],
    },

    # 20 (Nữ — SERIE A & LA LIGA RẠNG SÁNG 01/12: MILAN VÀ ATALANTA THẮNG SÂN KHÁCH)
    {
        "id": 20,
        "art_id": "art_20",
        "group": "BÓNG ĐÁ CHÂU ÂU",
        "title": "Serie A và La Liga rạng sáng 01/12: AC Milan và Atalanta cùng thắng trên sân khách",
        "summary": (
            "Các trận đấu muộn thuộc vòng 13 Serie A rạng sáng 1 tháng 12 chứng kiến niềm vui trọn vẹn thuộc về những đội khách được đánh giá cao hơn. "
            "Trên sân của Cagliari, AC Milan nhập cuộc đầy chủ động và giành chiến thắng tối thiểu 1-0 nhờ pha lập công duy nhất từ rất sớm của tiền vệ Adrien Rabiot ở phút thứ tám. "
            "Ở trận đấu diễn ra trước đó, Atalanta cũng xuất sắc vượt qua chủ nhà Lecce với tỷ số 2-1 nhờ hai bàn thắng của Elif Elmas và Nikola Krstovic. "
            "Trong khi đó tại trận đấu muộn vòng 14 La Liga, hai câu lạc bộ Espanyol và Getafe cầm chân nhau trong thế trận giằng co không bàn thắng với tỷ số hòa 0-0."
        ),
        "source": "Báo Lâm Đồng / Báo Hà Tĩnh / 365Scores",
        "news_source": "BÁO LÂM ĐỒNG / 365SCORES",
        "credit": "BING SEARCH",
        "stat_badges": {
            "2": {"label": "SERIE A VÒNG 13", "value": "CAGLIARI 0-1 AC MILAN", "sub": "Adrien Rabiot ghi bàn quyết định ngay phút thứ 8"},
            "3": {"label": "CÁC TRẬN ĐẤU KHÁC", "value": "ATALANTA 2-1 • ESPANYOL 0-0", "sub": "Elmas và Krstovic lập công trên sân Lecce"},
        },
        "slots": [
            _slot("title", 0, [_ddgs("Adrien Rabiot AC Milan Serie A match")], "BING SEARCH", "Adrien Rabiot ghi bàn duy nhất giúp AC Milan giành trọn ba điểm trên sân Cagliari"),
            _slot("title", 0, [_ddgs("Atalanta celebration Serie A 2026")], "BING SEARCH", "Atalanta nối dài phong độ ấn tượng bằng thắng lợi 2-1 trước Lecce"),
            _slot("sentence", 1, [_ddgs("AC Milan San Siro stadium match")], "BING SEARCH", "Hai đội khách AC Milan và Atalanta cùng ca khúc khải hoàn rạng sáng 1 tháng 12"),
            _slot("sentence", 2, [_ddgs("Adrien Rabiot AC Milan Serie A")], "BING SEARCH", "Bàn thắng phút thứ tám của Rabiot giúp đội bóng áo sọc đỏ đen giữ sạch lưới rời Sardegna"),
            _slot("sentence", 3, [_ddgs("Atalanta Serie A match celebration")], "BING SEARCH", "Elif Elmas và Nikola Krstovic tỏa sáng mang về ba điểm cho Atalanta"),
            _slot("sentence", 4, [_ddgs("Espanyol Getafe La Liga match")], "BING SEARCH", "Cuộc đối đầu giữa Espanyol và Getafe khép lại với kết quả hòa 0-0"),
        ],
    },

    # 21 (Nam — RONALDO TẬP LUYỆN CÙNG CON TRAI Ở ĐỘI MỘT AL NASSR)
    {
        "id": 21,
        "art_id": "art_21",
        "group": "BÓNG ĐÁ THẾ GIỚI",
        "title": "Cristiano Ronaldo lần đầu tập luyện cùng con trai ở đội một Al Nassr",
        "summary": (
            "Khoảnh khắc đặc biệt vừa xuất hiện trên sân tập của câu lạc bộ Al Nassr sáng 30 tháng 11 khi siêu sao Cristiano Ronaldo lần đầu tiên tập luyện chung giáo án cùng con trai cả Cristiano Ronaldo Junior. "
            "Tiền đạo trẻ 16 tuổi mới được huấn luyện viên trưởng Ange Postecoglou quyết định triệu tập từ đội U17 lên đội một để thử sức cùng các đàn anh. "
            "Theo truyền thông Bồ Đào Nha và Arab Saudi, màn thể hiện nổi bật của Cristianinho ở cấp độ trẻ đã thuyết phục ban huấn luyện trao cơ hội cọ xát chuyên nghiệp cho anh. "
            "Hình ảnh hai cha con ở tuổi 41 và 16 cùng sát cánh trên sân cỏ thu hút sự chú ý lớn của người hâm mộ toàn cầu với kỳ vọng một ngày được chứng kiến cả hai thi đấu chính thức bên nhau."
        ),
        "source": "VnExpress / A Bola",
        "news_source": "VNEXPRESS / A BOLA",
        "credit": "VNEXPRESS / AL NASSR",
        "stat_badges": {
            "1": {"label": "CỘT MỐC GIA ĐÌNH", "value": "HAI CHA CON CHUNG ĐỘI MỘT", "sub": "Ronaldo (41 tuổi) và con trai (16 tuổi) tại Al Nassr"},
            "2": {"label": "QUYẾT ĐỊNH CHUYÊN MÔN", "value": "POSTECOGLOU TRIỆU TẬP", "sub": "Đôn Cristiano Ronaldo Jr từ đội trẻ U17"},
        },
        "slots": [
            _slot("title", 0, [_url(VNE_CR7_1)], "VNEXPRESS / AL NASSR", "Cristiano Ronaldo Junior tập luyện cùng các ngôi sao đội một Al Nassr"),
            _slot("title", 0, [_url(VNE_CR7_2)], "VNEXPRESS / AL NASSR", "Khoảnh khắc hai cha con nhà Ronaldo đứng chung sân tập sáng 30 tháng 11"),
            _slot("sentence", 1, [_url(VNE_CR7_1)], "VNEXPRESS / AL NASSR", "Tiền đạo trẻ 16 tuổi có lần đầu trải nghiệm không khí tập luyện ở đội một"),
            _slot("sentence", 2, [_ddgs("Ange Postecoglou football manager touchline")], "BING SEARCH", "Huấn luyện viên Ange Postecoglou đánh giá cao tiềm năng của Cristianinho"),
            _slot("sentence", 3, [_url(VNE_CR7_2)], "VNEXPRESS / AL NASSR", "Cậu cả nhà Ronaldo ghi dấu ấn mạnh mẽ trong màu áo U17 Al Nassr"),
            _slot("sentence", 4, [_ddgs("Cristiano Ronaldo Al Nassr training pitch")], "BING SEARCH", "Người hâm mộ kỳ vọng hai cha con sớm có dịp sát cánh ở một trận đấu chính thức"),
        ],
    },

    # 22 (Nữ — MARIO VUSKOVIC TRỞ LẠI SAU 4 NĂM ÁN PHẠT DOPING, HAMBURG HÒA BAYERN)
    {
        "id": 22,
        "art_id": "art_22",
        "group": "BUNDESLIGA",
        "title": "Mario Vuskovic trở lại sau 4 năm án phạt doping, giúp Hamburg cầm hòa Bayern Munich",
        "summary": (
            "Sân cỏ Bundesliga vừa chứng kiến câu chuyện đầy cảm xúc khi trung vệ người Croatia Mario Vuskovic chơi trọn 90 phút giúp Hamburg cầm hòa gã khổng lồ Bayern Munich với tỷ số 0-0. "
            "Đây là trận đấu chính thức đầu tiên của cầu thủ 25 tuổi sau tròn bốn năm ngồi ngoài chấp hành án cấm thi đấu vì mẫu thử dương tính chất cấm hồi cuối năm 2022. "
            "Trước Bayern Munich phải thi đấu thiếu người trong hiệp hai do tấm thẻ đỏ trực tiếp của Joshua Kimmich cuối hiệp một, Vuskovic chỉ huy hàng thủ Hamburg đứng vững đầy quả cảm. "
            "Sau tiếng còi mãn cuộc, trung vệ này xúc động chia sẻ rằng anh như vỡ òa cảm xúc và gọi đây là trận đấu lớn nhất cuộc đời mình."
        ),
        "source": "The Guardian",
        "news_source": "THE GUARDIAN",
        "credit": "THE GUARDIAN / SAMPICS",
        "stat_badges": {
            "1": {"label": "KẾT QUẢ BUNDESLIGA", "value": "HAMBURG 0-0 BAYERN MUNICH", "sub": "Bayern mất Joshua Kimmich cuối hiệp 1 vì thẻ đỏ"},
            "2": {"label": "MÀN TÁI XUẤT CẢM XÚC", "value": "TRỞ LẠI SAU 4 NĂM", "sub": "Trận chính thức đầu tiên của Vuskovic kể từ tháng 11/2022"},
        },
        "slots": [
            _slot("title", 0, [_url(GUARD_VUSKOVIC)], "THE GUARDIAN / SAMPICS", "Mario Vuskovic chơi trọn 90 phút ngày tái xuất giúp Hamburg cầm hòa Bayern Munich"),
            _slot("title", 0, [_ddgs("Volksparkstadion Hamburg aerial stadium")], "BING SEARCH", "Bayern Munich bế tắc rời sân Hamburg trong thế thiếu người"),
            _slot("sentence", 1, [_url(GUARD_VUSKOVIC)], "THE GUARDIAN / SAMPICS", "Trung vệ Croatia giữ sạch lưới trước hàng công hùng mạnh của Bayern Munich"),
            _slot("sentence", 2, [_ddgs("Mario Vuskovic Hamburger SV football")], "BING SEARCH", "Vuskovic trở lại sân cỏ sau tròn bốn năm vắng bóng kể từ tháng 11 năm 2022"),
            _slot("sentence", 3, [_ddgs("Joshua Kimmich Bayern Munich red card")], "BING SEARCH", "Joshua Kimmich nhận thẻ đỏ trực tiếp khiến Bayern chịu sức ép suốt hiệp hai"),
            _slot("sentence", 4, [_url(GUARD_VUSKOVIC)], "THE GUARDIAN / SAMPICS", "Vuskovic gọi màn tái xuất này là trận đấu ý nghĩa nhất sự nghiệp"),
        ],
    },

    # 23 (100% Giọng Nữ — MỤC TIN VẮN CUỐI VIDEO: CÁC TIN THỂ THAO KHÁC)
    {
        "id": 23,
        "art_id": "art_23",
        "group": "CÁC TIN THỂ THAO KHÁC",
        "title": "Điểm nhanh các tin thể thao đáng chú ý khác",
        "voice_preset": "secondary",
        "summary": (
            "Tại giải hạng nhất Thái Lan, huấn luyện viên Park Hang Seo trở lại băng ghế chỉ đạo sau án cấm hai trận để giúp Kanchanaburi Power thắng Chiangmai United 3-0, nối dài mạch tám trận bất bại và vươn lên nhì bảng với 24 điểm. "
            "Ở làng cờ tướng Trung Quốc, thần đồng 18 tuổi Mạnh Phồn Duệ vượt qua đương kim vô địch Vương Vũ Bác trong loạt cờ nhanh chung kết để lần đầu đăng quang ngôi vô địch cá nhân toàn quốc. "
            "Tại đấu trường esports, ba đại diện PUBG Việt Nam gồm Anyone's Legend, Reluctant Squad và Alpha Gaming chính thức bước vào giải vô địch thế giới PGC 2026 tổng thưởng 1,5 triệu USD khởi tranh hôm nay 1 tháng 12 dù vắng bộ đôi Himass và Tanvuu. "
            "Tại Đại hội Thể thao toàn quốc 2026, môn roller lần đầu tiên được đưa vào chương trình thi đấu chính thức trong hai ngày đầu tháng 12 tại TP.HCM với 112 vận động viên tranh 14 bộ huy chương. "
            "Theo thống kê mới về đấu trường trẻ, đội tuyển U17 Việt Nam đã vươn lên đứng thứ hai Đông Nam Á trong lịch sử tham dự vòng chung kết U17 World Cup, chỉ sau Indonesia và xếp trên Thái Lan. "
            "Ở môn phóng phi tiêu, kết quả bốc thăm giải vô địch thế giới đưa nhà đương kim vô địch 19 tuổi Luke Littler chạm trán cựu vô địch người Hà Lan Christian Kist ngay tại vòng mở màn. "
            "Trên bàn đấu snooker UK Championship, nhà vô địch thế giới Wu Yize đánh bại Michael Holt kịch tính 6-5 ở ván quyết định để ghi tên vào vòng 16 cơ thủ mạnh nhất. "
            "Khép lại bản tin, kỷ lục gia marathon Sabastian Sawe với thành tích 1 giờ 59 phút 30 giây tại London nhận giải Khoảnh khắc của năm của World Athletics, trung tâm Jordie Barrett của New Zealand được bầu là Cầu thủ bóng bầu dục nam xuất sắc nhất năm, còn tay golf Đức Nicolai von Dellingshausen vô địch Australian PGA Championship 2026 với tổng điểm âm 16 gậy."
        ),
        "source": "Tuổi Trẻ / VnExpress / Dân Trí / BBC Sport",
        "news_source": "ĐIỂM ĐỌC TỔNG HỢP",
        "credit": "TUỔI TRẺ / BBC SPORT",
        "stat_badges": {
            "1": {"label": "THAI LEAGUE 2", "value": "HLV PARK BẤT BẠI 8 TRẬN", "sub": "Kanchanaburi Power thắng 3-0, vươn lên nhì bảng"},
            "2": {"label": "CỜ TƯỚNG TRUNG QUỐC", "value": "MẠNH PHỒN DUỆ (18 TUỔI)", "sub": "Hạ Vương Vũ Bác, lần đầu vô địch toàn quốc"},
            "3": {"label": "PUBG WORLD 2026", "value": "3 ĐỘI VIỆT NAM TRANH TÀI", "sub": "Tổng quỹ thưởng 1,5 triệu USD khởi tranh 01/12"},
            "8": {"label": "VINH DANH QUỐC TẾ", "value": "SAWE • BARRETT • DELLINGSHAUSEN", "sub": "Điền kinh, Rugby và Golf ghi danh các ngôi sao"},
        },
        "slots": [
            _slot("title", 0, [_url(TT_PARK_1)], "TUỔI TRẺ / KPF", "Huấn luyện viên Park Hang Seo dẫn dắt Kanchanaburi Power thăng hoa tại Thái Lan"),
            _slot("title", 0, [_url(VNE_MPD_2)], "VNEXPRESS / DƯƠNG THÀNH VÃN BÁO", "Kỳ thủ 18 tuổi Mạnh Phồn Duệ lần đầu vô địch cờ tướng cá nhân Trung Quốc"),
            _slot("title", 0, [_url(BBC_SNOOKER_1)], "BBC SPORT", "Wu Yize thắng kịch tính Michael Holt 6-5 tại giải snooker UK Championship"),
            # Câu 1: Park Hang Seo
            _slot("sentence", 1, [_url(TT_PARK_1), _url(TT_PARK_2)], "TUỔI TRẺ / KPF", "Kanchanaburi Power FC thắng Chiangmai United 3-0 ngày ông Park trở lại"),
            # Câu 2: Mạnh Phồn Duệ
            _slot("sentence", 2, [_url(VNE_MPD_1), _url(VNE_MPD_2)], "VNEXPRESS / DƯƠNG THÀNH VÃN BÁO", "Mạnh Phồn Duệ đánh bại Vương Vũ Bác để lên ngôi Vua cờ tướng Trung Quốc"),
            # Câu 3: PUBG PGC 2026
            _slot("sentence", 3, [_url(TT_PUBG_1), _ddgs("PUBG Esports tournament stage players PC")], "TUỔI TRẺ / BING SEARCH", "Ba đội PUBG Việt Nam tranh tài ở giải thế giới 1,5 triệu USD"),
            # Câu 4: Roller Đại hội 2026
            _slot("sentence", 4, [_url(TT_ROLLER_1), _url(TT_ROLLER_2)], "TUỔI TRẺ / HOÀNG TÙNG", "112 vận động viên tranh tài lần đầu tiên ở môn roller Đại hội Thể thao toàn quốc"),
            # Câu 5: U17 VN hạng 2 ĐNÁ
            _slot("sentence", 5, [_url(DT_U17_DNA_1), _url(DT_U17_DNA_2)], "DÂN TRÍ / VFF", "U17 Việt Nam đứng thứ hai Đông Nam Á trong lịch sử U17 World Cup"),
            # Câu 6: Luke Littler Darts
            _slot("sentence", 6, [_url(BBC_DARTS_1)], "BBC SPORT", "Nhà vô địch Luke Littler chạm trán Christian Kist tại vòng một Darts thế giới"),
            # Câu 7: Wu Yize Snooker
            _slot("sentence", 7, [_url(BBC_SNOOKER_1), _url(BBC_SNOOKER_2)], "BBC SPORT", "Wu Yize ngược dòng hạ Michael Holt 6-5 tại vòng 32 UK Championship"),
            # Câu 8: Sawe, Jordie Barrett, Nicolai von Dellingshausen
            _slot("sentence", 8, [_ddgs("Sabastian Sawe London Marathon Kenya"), _url(DT_GOLF_1)], "BING SEARCH / DÂN TRÍ", "Sabastian Sawe thắng giải World Athletics và Nicolai von Dellingshausen vô địch Australian PGA"),
            _slot("sentence", 8, [_ddgs("Jordie Barrett New Zealand rugby player")], "BING SEARCH", "Jordie Barrett giành danh hiệu Cầu thủ bóng bầu dục nam xuất sắc nhất năm"),
        ],
    },
]
