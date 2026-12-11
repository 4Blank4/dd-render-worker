# -*- coding: utf-8 -*-
"""
daily_11_12_data.py — Dữ liệu kịch bản & kế hoạch hình ảnh bản tin 16:9 ngày 11.12.2026
Tuân thủ quy chuẩn:
  - Mở đầu (00): Shutter Trailer (intro_mode='shutter_trailer')
    & Thoại Open-Loop Hook (22–28s, Zero-Spoiler, post_pause_sec=0.75)
  - 26 bản tin chính độc lập (01–26): Thế giới & Tin nóng trước (01–16) -> Việt Nam & Khu vực sau (17–26),
    1 sự kiện / 1 vấn đề = 1 tin (Anti-Bundling), luân phiên Nam/Nữ
  - Mục 27 (CÁC TIN THỂ THAO KHÁC): Câu liên kết giọng Nam -> Giọng Nữ Ngọc Huyền điểm nhanh 10 nhóm tin bên lề (coverflow_3d)
  - Thị giác v2.5 chống khuôn mẫu: gắn `sentence_charts` có chọn lọc cho 8 tin giàu số liệu nhất,
    18 tin còn lại giữ thuần ảnh báo chí đa tầng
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


# ── URL ảnh báo chí sạch HD 10.12 – 11.12.2026 (Việt Nam & Thế giới) ──

# Tin 01: AC Milan 3-0 Sunderland (Europa League & CĐV Sunderland)
VNE_SUN_1 = "https://i1-thethao.vnecdn.net/2026/12/10/images-11-jfif-1796887447-9790-1796887533.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=Ix5Ca-tXSyaR7L60Zc3w0w"
VNE_SUN_2 = "https://i1-thethao.vnecdn.net/2026/12/10/San-Siro-bound-1796887234-9036-1796887533.png?w=1020&h=0&q=100&dpr=1&fit=crop&s=pylB1r9CHXQ8gHA0rQykFg"
VNE_SUN_3 = "https://i1-thethao.vnecdn.net/2026/12/10/zR7JnNMDguKLD2Qv12Iul8uIdLfaLj-8584-9927-1796887533.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=foqtx8nQ-9GboD5_05gqxg"
VNE_AMORIM_1 = "https://i1-thethao.vnecdn.net/2026/12/10/05012f51-6a8c-43b9-80e3-cb1fa9-4896-3094-1796892683.png?w=1020&h=0&q=100&dpr=1&fit=crop&s=0BtqQV6FTsOkQ3usk4c9DA"
VNE_AMORIM_2 = "https://i1-thethao.vnecdn.net/2026/12/10/e4224755-1a39-43f3-87bf-ba34bf-7597-8939-1796892683.png?w=1020&h=0&q=100&dpr=1&fit=crop&s=ukn6cFT8Np_lwzgcLT5XwA"

# Tin 06: Bán kết U17 World Cup 2026 (Italy 3-0 Pháp, Tây Ban Nha thắng luân lưu Senegal)
VNE_U17_ITA = "https://i1-thethao.vnecdn.net/2026/12/11/HZMeYj9X0AAUKz-jpeg-1796925494-4310-1796926010.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=snF5vjKV4gsMbFqx1xefRg"
VNE_U17_ESP = "https://i1-thethao.vnecdn.net/2026/12/11/HZMUcWqW8AApCOf-jpeg-179692579-5933-9260-1796926010.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=iC-nbNiZMe0my3SGnyUZMQ"
DT_U17_ITA = "https://cdnphoto.dantri.com.vn/158-nZjEu8GRH7-ArOpHJWRgxjs=/thumb_w/1020/2026/12/11/u17y1fifa10-12-26-cropped-1796924131812.jpg"
DT_U17_ESP = "https://cdnphoto.dantri.com.vn/hgaasDB_tYkMur2ReuYR2QdQ0I4=/thumb_w/1020/2026/12/11/u17tbn1fifa10-12-26-cropped-1796924150971.jpg"
TT_U17_ESP = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/12/10/anh-chup-man-hinh-2026-12-11-luc-053734-17969422868211471355473.png"

# Tin 08: FIFA dừng trao giải Hòa bình sau tranh cãi về ông Trump
VNE_TRUMP_1 = "https://i1-thethao.vnecdn.net/2026/12/10/A-nh-ma-n-hi-nh-2026-12-10-lu-6104-9666-1796904927.png?w=1020&h=0&q=100&dpr=1&fit=crop&s=rDpRoqhXs_hwaYrjOSV53w"
VNE_TRUMP_2 = "https://i1-thethao.vnecdn.net/2026/12/10/A-nh-ma-n-hi-nh-2026-12-10-lu-6353-5065-1796904927.png?w=1020&h=0&q=100&dpr=1&fit=crop&s=GA6w1aO6wCeXUEAUtwm_ug"
VNE_TRUMP_3 = "https://i1-thethao.vnecdn.net/2026/12/10/trump-1796904910-1932-1796904927.webp?w=1020&h=0&q=100&dpr=1&fit=crop&s=LGMZYo2oIg81qOr8I00kfA"

# Tin 09: Athletic Bilbao tung video vạch mặt Real Madrid TV
VNE_BIL_RM_1 = "https://i1-thethao.vnecdn.net/2026/12/10/Screenshot-2026-12-10-175652-1-2658-4619-1796900911.png?w=1020&h=0&q=100&dpr=1&fit=crop&s=wHtqLIPuZrMlqFmf0K4s0g"
VNE_BIL_RM_2 = "https://iv1.vnecdn.net/thethao/images/web/2026/12/10/real-bi-to-gay-suc-ep-len-trong-tai-va-ha-thap-doi-thu-1796900704.jpg?w=0&h=0&q=100&dpr=1&fit=crop&s=ietcaofhI7PYmr_vBQATHQ"
VNE_BIL_RM_3 = "https://i1-thethao.vnecdn.net/2026/12/10/5ab314d9-dceb-409a-8b8c-da5629-9790-4632-1796900911.png?w=1020&h=0&q=100&dpr=1&fit=crop&s=e4gwH64z1L2KveR4TuC_Lw"
VNE_BIL_RM_4 = "https://i1-thethao.vnecdn.net/2026/12/10/3c7f374d-8081-44c4-9081-53b2aa-2638-1893-1796900911.png?w=1020&h=0&q=100&dpr=1&fit=crop&s=Aijib867wMcjbmRA-QEuwg"

# Tin 11: Javokhir Sindarov trở thành Vua cờ thứ 19
VNE_SINDAROV_1 = "https://i1-thethao.vnecdn.net/2026/12/11/Sindarov-2-8124-1796946379.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=cJYagrVBbSO0NdXs5y-bJA"
VNE_SINDAROV_2 = "https://i1-thethao.vnecdn.net/2026/12/11/Sindarov-1-2996-1796946379.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=oVef_LjbOT8roLQu_CPKTw"
TT_SINDAROV = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/12/10/93578392714144692905624835912089096599552031n11zon-17968757300721560913518.jpg"

# Tin 17: CAHN 1-1 Svay Rieng
VNE_CAHN = "https://i1-thethao.vnecdn.net/2026/12/10/1796906323514-e4a3f914ec39cff3-2021-2217-1796914774.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=UUEt88Tn2GwKEmPaHvIESQ"
TT_CAHN_1 = "https://cdn2.tuoitre.vn/thumb_w/1460/471584752817336320/2026/12/10/base64-17969143284001648027556.jpeg"
TT_CAHN_2 = "https://cdn2.tuoitre.vn/thumb_w/1460/471584752817336320/2026/12/10/base64-17969143284161398284908.jpeg"
TT_CAHN_3 = "https://cdn2.tuoitre.vn/thumb_w/1460/471584752817336320/2026/12/10/base64-1796914560181259061157.jpeg"
TT_CAHN_4 = "https://cdn2.tuoitre.vn/thumb_w/1460/471584752817336320/2026/12/10/10i3279-1796914225616808843741.jpeg"
TT_CAHN_POLKING = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/12/10/base64-17969170958481196499520.jpeg"

# Tin 18: Man Utd đồng ý sang Việt Nam du đấu hè 2027 gặp PSG
VNE_MU_VN = "https://i1-thethao.vnecdn.net/2026/12/10/Man-Utd-da-i-tha-ng-2434-1796902065.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=mqeZDjwgIlXrn-pidrr1-Q"

# Tin 20: Malaysia nhận thông báo CAS & FIFA mở rộng điều tra
DT_MALAY_1 = "https://cdnphoto.dantri.com.vn/uAP29djM7RuivgUCgsfB6TLxFR0=/thumb_w/1020/2026/12/10/dem-nay-cas-ra-phan-quyet-voi-bong-da-malaysia-kho-lat-nguoc-the-co-1772080221345-1796880608541.jpg"
DT_MALAY_2 = "https://cdnphoto.dantri.com.vn/Rq8Q7F6XI6ybRE9J_K3HtLPx1qQ=/thumb_w/1020/2026/12/10/cauthunhaptichmalaysia-1796880684287.jpg"

# Tin 21: Bán kết & Chung kết bóng chuyền Đại hội Thể thao toàn quốc 2026
DT_VB_HN_TN_1 = "https://cdnphoto.dantri.com.vn/ovE8FItQwsUcjxZyAkT_etLHxHA=/thumb_w/1020/2026/12/10/bongchuyen2hientran10-12-26-1796916577201.jpg"
DT_VB_HN_TN_2 = "https://cdnphoto.dantri.com.vn/752yXxw_opMq7qTSLZHijc1DJoI=/thumb_w/1020/2026/12/10/bongchuyen1hientran10-12-26-1796916576624.jpg"
TT_VB_CAND = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/12/10/cong-an-nhan-dan-bong-chuyen-dai-hoi-the-thao-toan-quoc-1796908108207526156564.jpeg"
TT_VB_THANHTHUY_1 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/12/10/bong-chuyen-nu-dai-hoi-the-thao-toan-quoc-tay-ninh-ha-noi-2-17968941121931661260321.jpeg"
TT_VB_THANHTHUY_2 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/12/10/bong-chuyen-nu-dai-hoi-the-thao-toan-quoc-tay-ninh-ha-noi-1-1796894112185487387912.jpeg"

# Tin 22: Đoàn TP.HCM chạm mốc 196 HCV (tổng 545 huy chương) & 4 HCV TDDC
DT_TPHCM_FUTSAL = "https://cdnphoto.dantri.com.vn/K9PvWzUa27L7gE0DEVWM6lplkT0=/thumb_w/1020/2026/12/10/tphcm6ht10-12-26-1796921725733.jpg"
DT_TPHCM_KIEM = "https://cdnphoto.dantri.com.vn/186eDYcw2VE0jeSAPPrAbu4CThg=/thumb_w/1020/2026/12/10/tphcm8ht10-12-26-1796921728681.jpg"
DT_TPHCM_TDDC = "https://cdnphoto.dantri.com.vn/XhXsx77XVIsfnZetM_s-39Z0UEw=/thumb_w/1920/2026/12/10/tphcm-gianh-4-hcv-thang-ap-dao-tai-mon-the-duc-dung-cu-dai-hoi-2026-11-edited-1796893508431.jpg"
DT_TPHCM_GEN = "https://cdnphoto.dantri.com.vn/6vbUeEo2-24HCqGh69SSoNkjumE=/thumb_w/1020/2026/12/10/tphcm2ht10-12-26-1796921717623.jpg"

# Tin 23: Lê Quang Liêm lỡ hat-trick HCV cờ vua Đại hội
TT_LQL = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/12/10/lql-chessbase-india-1796902064255206109170.jpg"

# Tin 24: Tuyển cờ tướng Việt Nam ngược dòng thắng Quảng Tây 65-63
TT_COTUONG_1 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/5/21/nguyen-minh-nhat-quang-2-1779366342666637325071.jpg"
TT_COTUONG_2 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/12/9/nguyen-thanh-bao-edit-17967789210951015885858.png"

# Tin 25: U23 nữ Việt Nam lần đầu thành lập & tập buổi đầu tiên
TT_U23NU_1 = "https://cdn2.tuoitre.vn/thumb_w/1460/471584752817336320/2026/12/10/base64-17968986673011414187636.jpeg"
TT_U23NU_2 = "https://cdn2.tuoitre.vn/thumb_w/1460/471584752817336320/2026/12/10/base64-1796898667318550476927.jpeg"
TT_U23NU_3 = "https://cdn2.tuoitre.vn/thumb_w/1460/471584752817336320/2026/12/10/base64-1796898667342268159856.jpeg"
TT_U23NU_4 = "https://cdn2.tuoitre.vn/thumb_w/1460/471584752817336320/2026/12/10/base64-1796898667358343522507.jpeg"

# Tin 26: Nữ VĐV pickleball gãy chân gây sốc báo quốc tế
DT_PICK_INJ_1 = "https://cdnphoto.dantri.com.vn/fZQNM0M-j807lYiDwf09q_2o9Qg=/thumb_w/1020/2026/12/10/nan-nhan-edited-1796826087883-1796869847252-1796879872919.jpg"
DT_PICK_INJ_2 = "https://cdnphoto.dantri.com.vn/MYuOSlA5TTr4lUMcXANTujjxBgc=/thumb_w/1020/2026/12/10/3334745e-8744-4e55-a829-1e584f0989de-edited-1796879956828.jpg"
DT_PICK_INJ_3 = "https://cdnphoto.dantri.com.vn/dq8yzxw6RYatvYPbxKp7d8dqLRk=/thumb_w/1020/2026/12/10/e482c880-6055-4b1b-ba50-92c90003699e-1796880011650.jpg"

# Tin 27: Ảnh bổ trợ cho CÁC TIN THỂ THAO KHÁC (Coverflow 3D)
VNE_RAYO_BIL_1 = "https://i1-thethao.vnecdn.net/2026/12/10/AFP-20261210-DPPI-40227245-011-7032-5601-1796885562.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=DmmHaN_2dFeFvIGmGJTf2g"
VNE_RAYO_BIL_2 = "https://i1-thethao.vnecdn.net/2026/12/10/7f7c8f282f8f7eb84cfac6510ca95b-5653-7434-1796885562.webp?w=1020&h=0&q=100&dpr=1&fit=crop&s=9KyGrtEGlHKm8p2oBoFyFw"
DT_BUITHINGAN_1 = "https://cdnphoto.dantri.com.vn/jAqzON_DeJF0muahwL-SrwzHhqc=/thumb_w/980/2026/12/09/bui-thi-ngan-4-1796809197070.jpg"
TT_PICK_LONG = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/12/10/nguoidanongcambutda-1796917195831304170273-17969187150031830269091.png"
TT_PICK_CAND = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/12/10/khoanhkhachaivandongvien-1-17969174836021799488443.png"
TT_BEMAC_1 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/12/10/base64-17968916106821327167927.jpeg"


# ── CẢNH MỞ ĐẦU (INTRO ID 00): SHUTTER TRAILER + OPEN-LOOP HOOK (ZERO-SPOILER) ──
INTRO_DATA: Dict[str, Any] = {
    "id": 0,
    "group": "MỞ ĐẦU BẢN TIN • 11.12",
    "title": "Toàn cảnh thể thao 11/12",
    "intro_mode": "shutter_trailer",
    "open_loop": True,
    "hide_title": True,
    "post_pause_sec": 0.75,
    "summary": (
        "Sân San Siro vừa chứng kiến màn đổ bộ lịch sử sau 23 năm chờ đợi, giữa đêm bóng đá châu Âu chứng kiến hàng loạt cú sảy chân khó tin. "
        "Tại đấu trường trẻ thế giới, hai tấm vé chung kết đã gọi tên những đại diện xứng đáng, cùng thời khắc tân Vua cờ 21 tuổi bước lên đỉnh cao. "
        "Ở trong nước, thông tin Man Utd hẹn ngày sang Việt Nam gây sốt mạng xã hội, bên cạnh cuộc rượt đuổi nghẹt thở của Công an Hà Nội tại Hàng Đẫy. "
        "Hãy cùng Điểm Đọc theo dõi toàn cảnh bản tin thể thao ngay sau đây."
    ),
    "voice_segments": [
        {
            "voice_preset": "primary",
            "text": "Sân San Siro vừa chứng kiến màn đổ bộ lịch sử sau 23 năm chờ đợi, giữa đêm bóng đá châu Âu chứng kiến hàng loạt cú sảy chân khó tin.",
        },
        {
            "voice_preset": "secondary",
            "text": (
                "Tại đấu trường trẻ thế giới, hai tấm vé chung kết đã gọi tên những đại diện xứng đáng, "
                "cùng thời khắc tân Vua cờ 21 tuổi bước lên đỉnh cao."
            ),
        },
        {
            "voice_preset": "primary",
            "text": (
                "Ở trong nước, thông tin Man Utd hẹn ngày sang Việt Nam gây sốt mạng xã hội, "
                "bên cạnh cuộc rượt đuổi nghẹt thở của Công an Hà Nội tại Hàng Đẫy."
            ),
        },
        {
            "voice_preset": "secondary",
            "is_bridge": True,
            "text": "Hãy cùng Điểm Đọc theo dõi toàn cảnh bản tin thể thao ngay sau đây.",
        },
    ],
    "source": "BBC Sport / The Guardian / UEFA / VnExpress / Tuổi Trẻ / Dân Trí",
    "news_source": "ĐIỂM ĐỌC THỂ THAO",
    "credit": "UEFA / VnExpress / Tuổi Trẻ / Dân Trí",
    "voice_preset": "mixed",
    "stat_badges": {
        "1": {"label": "CÚP CHÂU ÂU", "value": "ĐÊM ĐỊA CHẤN"},
        "2": {"label": "U17 & CỜ VUA", "value": "LỘ DIỆN TÂN VƯƠNG"},
        "3": {"label": "BÓNG ĐÁ VIỆT NAM", "value": "SÔI ĐỘNG HÀNG ĐẪY"},
        "4": {"label": "BẢN TIN 11.12", "value": "ĐIỂM ĐỌC THỂ THAO"},
    },
    "slots": [
        _slot("sentence", 1, [_url(VNE_SUN_3), _url(VNE_AMORIM_2)], "VnExpress", "Không khí cuồng nhiệt tại San Siro trong đêm Europa League"),
        _slot("sentence", 2, [_url(VNE_U17_ITA), _url(VNE_SINDAROV_1)], "VnExpress", "U17 World Cup lộ diện chung kết và tân Vua cờ 21 tuổi"),
        _slot("sentence", 3, [_url(VNE_MU_VN), _url(TT_CAHN_1)], "VnExpress / Tuổi Trẻ", "Tin nóng Man Utd hẹn sang Việt Nam và trận cầu tại Hàng Đẫy"),
        _slot("sentence", 4, [_url(DT_TPHCM_FUTSAL), _url(DT_VB_HN_TN_1)], "Dân Trí", "Chuyển tiếp vào toàn cảnh bản tin thể thao 11/12"),
    ],
}


# ── 26 BẢN TIN CHÍNH ĐỘC LẬP + MỤC 27 CÁC TIN THỂ THAO KHÁC ──
NEWS_SPECS: List[Dict[str, Any]] = [
    # ═══════════════ CỤM 1: BÓNG ĐÁ & THỂ THAO THẾ GIỚI (01–16) ═══════════════
    {
        "id": 1,
        "group": "EUROPA LEAGUE",
        "title": "AC Milan thắng đậm Sunderland 3-0, dập tắt màn diễu hành lịch sử sau 23 năm",
        "summary": (
            "Đêm 10 tháng 12 tại lượt sáu Europa League, hàng chục nghìn cổ động viên Sunderland đã tràn sang Milan để đáp trả lời chế giễu suốt 23 năm từ kình địch Newcastle. "
            "Họ mặc áo mang dòng chữ Mackem ở Milan phủ kín khán đài sân San Siro, nhưng niềm vui bên ngoài sân cỏ không giúp đội bóng Anh tránh khỏi thất bại. "
            "Thầy trò huấn luyện viên Ruben Amorim định đoạt trận đấu ngay trong hiệp một bằng ba bàn thắng của Goncalo Ramos, Ardon Jashari và tài năng trẻ Francesco Camarda. "
            "Chiến thắng thuyết phục 3-0 giúp AC Milan củng cố vững chắc vị thế tại vòng phân hạng, đồng thời khép lại chuyến hành quân đầy cảm xúc của người hâm mộ vùng Đông Bắc nước Anh."
        ),
        "source": "VnExpress / The Guardian / UEFA",
        "news_source": "THE GUARDIAN / VNEXPRESS",
        "credit": "VnExpress / UEFA",
        "voice_preset": "primary",
        "sentence_charts": {
            "3": {
                "kind": "match_scoreboard",
                "league": "LƯỢT 6 EUROPA LEAGUE • SAN SIRO",
                "title": "AC Milan định đoạt chiến thắng ngay trong hiệp một",
                "venue": "MILAN, ITALY",
                "status": "KẾT THÚC",
                "home": {"name": "AC Milan", "score": 3, "color": "#06B6D4", "note": "HLV Ruben Amorim giải quyết gọn sau 38 phút"},
                "away": {"name": "Sunderland", "score": 0, "color": "#EF4444", "note": "Hàng chục nghìn CĐV xóa dớp 23 năm tới Milan"},
                "events": [
                    {"minute": "12'", "player": "Gonçalo Ramos mở tỷ số", "team": "AC Milan"},
                    {"minute": "34'", "player": "Ardon Jashari nhân đôi cách biệt", "team": "AC Milan"},
                    {"minute": "38'", "player": "Francesco Camarda ấn định 3-0", "team": "AC Milan"},
                ],
                "exit_fx": "slide_left_blur",
            },
        },
        "slots": [
            _slot("title", 0, [_url(VNE_AMORIM_2), _url(VNE_SUN_3)], "VnExpress", "AC Milan đại thắng Sunderland 3-0 tại San Siro"),
            _slot("sentence", 1, [_ddgs("Sunderland fans Milan San Siro"), _url(VNE_SUN_1)], "VnExpress", "Cổ động viên Sunderland đổ bộ sang Milan đáp trả 23 năm bị chế giễu"),
            _slot("sentence", 2, [_url(VNE_SUN_3), _ddgs("Sunderland fans San Siro Milan Europa League")], "VnExpress", "Biển áo đấu và cờ Sunderland trên đường phố Milan"),
            _slot("sentence", 3, [_url(VNE_AMORIM_1), _ddgs("AC Milan players celebrate San Siro")], "VnExpress", "Thầy trò Ruben Amorim ghi liền ba bàn ngay hiệp một"),
            _slot("sentence", 4, [_url(VNE_AMORIM_2), _ddgs("San Siro stadium Milan night")], "VnExpress", "AC Milan thắng thuyết phục 3-0 ở lượt sáu Europa League"),
        ],
    },
    {
        "id": 2,
        "group": "EUROPA LEAGUE",
        "title": "Địa chấn Europa League: Bournemouth đứt mạch toàn thắng trước Viktoria Plzen ngay trên sân nhà",
        "summary": (
            "Một trong những bất ngờ lớn nhất lượt trận thứ sáu Europa League diễn ra trên sân Vitality, nơi Bournemouth nhận thất bại đầu tiên tại cúp châu Âu. "
            "Đang sở hữu chuỗi toàn thắng 100 phần trăm từ đầu chiến dịch, đại diện Ngoại hạng Anh sớm vượt lên dẫn trước nhờ pha lập công của tiền đạo trẻ Eli Kroupi. "
            "Tuy nhiên, tinh thần kiên cường giúp Viktoria Plzen vùng lên mạnh mẽ với các bàn thắng của Christophe Kabongo và Filip Prebsl. "
            "Bàn quyết định của cầu thủ tuổi teen Tobias Paliscak giúp đội bóng Cộng hòa Séc thắng ngược 3-2, cắt đứt chuỗi trận hoàn hảo của chủ nhà Bournemouth."
        ),
        "source": "The Guardian / UEFA / SuperSport",
        "news_source": "THE GUARDIAN / UEFA",
        "credit": "UEFA / Sky Sports",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_ddgs("AFC Bournemouth Europa League football match"), _ddgs("Viktoria Plzen players celebrate")], "UEFA", "Bournemouth bất ngờ thua ngược Viktoria Plzen 2-3 tại Vitality"),
            _slot("sentence", 1, [_ddgs("Vitality Stadium Bournemouth football"), _ddgs("AFC Bournemouth team huddle")], "UEFA", "Bournemouth bước vào lượt sáu với thành tích toàn thắng"),
            _slot("sentence", 2, [_ddgs("Eli Kroupi Bournemouth football"), _ddgs("Bournemouth football action")], "Sky Sports", "Eli Kroupi đưa đại diện Ngoại hạng Anh sớm vươn lên"),
            _slot("sentence", 3, [_ddgs("FC Viktoria Plzen football match"), _ddgs("Viktoria Plzen celebration")], "UEFA", "Viktoria Plzen kiên cường lội ngược dòng ngay trên đất Anh"),
            _slot("sentence", 4, [_ddgs("Europa League matchball stadium"), _ddgs("Viktoria Plzen team victory")], "UEFA", "Thất bại 2-3 chấm dứt mạch trận hoàn hảo của Bournemouth"),
        ],
    },
    {
        "id": 3,
        "group": "EUROPA LEAGUE",
        "title": "Juventus thắng hủy diệt 5-1 để độc chiếm ngôi đầu bảng Europa League",
        "summary": (
            "Thi đấu trên sân trung lập tại Bucharest, Juventus thể hiện sức mạnh vượt trội khi đè bẹp Hapoel Beer-Sheva với tỷ số đậm 5-1. "
            "Tiền đạo trẻ Jeff Ekhator cùng Randal Kolo Muani mỗi người lập một cú đúp, bên cạnh pha lập công còn lại thuộc về Nicolas Gonzalez. "
            "Ba điểm trọn vẹn đưa Bà đầm già thành Turin độc chiếm ngôi đầu bảng xếp hạng Europa League với 16 điểm sau sáu lượt trận. "
            "Bám sát ngay phía sau ở nhóm dẫn đầu là Bayer Leverkusen, Benfica và Bournemouth cùng sở hữu 15 điểm trước kỳ nghỉ đông."
        ),
        "source": "UEFA / Juventus / OneFootball",
        "news_source": "UEFA / ONEFOOTBALL",
        "credit": "UEFA / Juventus",
        "voice_preset": "primary",
        "sentence_charts": {
            "3": {
                "kind": "stat_bars",
                "kicker": "BẢNG XẾP HẠNG EUROPA LEAGUE • SAU LƯỢT 6",
                "title": "Top 4 dẫn đầu vòng phân hạng trước kỳ nghỉ đông",
                "unit": "Điểm số sau 6 lượt trận",
                "items": [
                    {"label": "1. Juventus (Thắng Hapoel Beer-Sheva 5-1)", "value": 100, "display": "16 điểm", "highlight": True},
                    {"label": "2. Bayer Leverkusen (Thắng Beşiktaş 4-0)", "value": 94, "display": "15 điểm", "color": "linear-gradient(90deg, #38BDF8, #06B6D4)"},
                    {"label": "3. Benfica (Thắng OFI Crete 6-1)", "value": 94, "display": "15 điểm", "color": "linear-gradient(90deg, #10B981, #34D399)"},
                    {"label": "4. Bournemouth (Thua Plzeň 2-3)", "value": 94, "display": "15 điểm", "color": "linear-gradient(90deg, #F59E0B, #FBBF24)"},
                ],
                "exit_fx": "clip_wipe_left",
            },
        },
        "slots": [
            _slot("title", 0, [_ddgs("Juventus Randal Kolo Muani football"), _ddgs("Juventus players celebrate goal")], "Juventus / UEFA", "Juventus thắng đậm 5-1 để dẫn đầu bảng xếp hạng Europa League"),
            _slot("sentence", 1, [_ddgs("Juventus team match Europa League"), _ddgs("National Arena Bucharest stadium")], "UEFA", "Juventus thi đấu áp đảo trên sân trung lập ở Bucharest"),
            _slot("sentence", 2, [_ddgs("Randal Kolo Muani Juventus"), _ddgs("Nicolas Gonzalez Juventus")], "Juventus", "Kolo Muani và Ekhator lập cú đúp giúp Juventus ghi năm bàn"),
            _slot("sentence", 3, [_ddgs("Juventus celebration Turin"), _ddgs("UEFA Europa League trophy")], "UEFA", "Bà đầm già vươn lên vị trí số một với 16 điểm sau sáu lượt"),
            _slot("sentence", 4, [_ddgs("Bayer Leverkusen Benfica football"), _ddgs("Europa League football stadium")], "OneFootball", "Leverkusen, Benfica và Bournemouth bám sát với 15 điểm"),
        ],
    },
    {
        "id": 4,
        "group": "CONFERENCE LEAGUE",
        "title": "Cú sốc Conference League: Ajax thua trắng 0-2 trên sân Sint-Truiden",
        "summary": (
            "Tại lượt trận thứ năm Conference League, câu lạc bộ giàu truyền thống Ajax Amsterdam bất ngờ nhận thất bại 0-2 trên sân của đại diện nước Bỉ Sint-Truiden. "
            "Đội bóng Hà Lan áp đảo hoàn toàn về thế trận với tỷ lệ kiểm soát bóng lên tới 63 phần trăm, nhưng lại bế tắc trước hàng phòng ngự kín kẽ của chủ nhà. "
            "Bước sang hiệp hai, tiền đạo Samed Bazdar trở thành người hùng của Sint-Truiden khi lập cú đúp sắc bén ở các phút 52 và 82. "
            "Trận thua muối mặt trên sân Stayen giáng đòn mạnh vào tham vọng giành vé vào thẳng vòng một tám của Ajax tại đấu trường châu Âu."
        ),
        "source": "UEFA / Ajax Life / SofaScore",
        "news_source": "UEFA / AJAX LIFE",
        "credit": "UEFA / NL Times",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_ddgs("Ajax Amsterdam Conference League football"), _ddgs("Sint-Truiden VV football celebration")], "UEFA", "Ajax nhận trận thua sốc 0-2 trước Sint-Truiden tại Bỉ"),
            _slot("sentence", 1, [_ddgs("Ajax Amsterdam players football match"), _ddgs("Stayen stadium Sint-Truiden")], "UEFA", "Trận đấu lượt năm Conference League tại sân Stayen"),
            _slot("sentence", 2, [_ddgs("Ajax football possession attack"), _ddgs("Sint-Truiden football defense")], "SofaScore", "Ajax kiểm soát bóng 63 phần trăm nhưng không thể xuyên phá hàng thủ chủ nhà"),
            _slot("sentence", 3, [_ddgs("Samed Bazdar football striker"), _ddgs("Sint-Truiden celebration")], "UEFA", "Samed Bazdar lập cú đúp ở hiệp hai nhấn chìm đại diện Hà Lan"),
            _slot("sentence", 4, [_ddgs("Ajax disappointed players football"), _ddgs("Conference League matchball")], "Ajax Life", "Ajax gặp khó trong cuộc đua giành suất vào thẳng vòng 1/8"),
        ],
    },
    {
        "id": 5,
        "group": "CONFERENCE LEAGUE",
        "title": "Brighton đánh rơi chiến thắng khó tin trước Monaco tại Conference League",
        "summary": (
            "Cũng tại lượt năm Conference League, câu lạc bộ Brighton đánh rơi chiến thắng ngay trên sân nhà Amex dù đã tạo lợi thế rất lớn trước Monaco. "
            "Hai bàn thắng đẹp mắt của Ibrahim Osman và Yasin Ayari giúp đại diện Ngoại hạng Anh vươn lên dẫn trước 2-0 một cách đầy thuyết phục. "
            "Thế nhưng kịch bản điên rồ lại xảy ra ở cuối trận, khi cầu thủ vào sân thay người Edan Diop ghi liền hai bàn ở các phút 73 và 75. "
            "Trận hòa 2-2 khiến huấn luyện viên Fabian Hurzeler không giấu nổi sự tiếc nuối, còn Monaco tiếp tục giữ vững mạch bất bại trên đỉnh bảng."
        ),
        "source": "The Guardian / AS Monaco / UEFA",
        "news_source": "THE GUARDIAN / UEFA",
        "credit": "The Guardian / AS Monaco",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_ddgs("Brighton AS Monaco football"), _ddgs("Amex Stadium Brighton night")], "The Guardian", "Brighton hòa tiếc nuối 2-2 trước Monaco dù dẫn trước hai bàn"),
            _slot("sentence", 1, [_ddgs("Brighton football match Amex Stadium"), _ddgs("AS Monaco players football")], "UEFA", "Brighton tạo thế trận thuận lợi trên sân nhà ở lượt năm Conference League"),
            _slot("sentence", 2, [_ddgs("Yasin Ayari Brighton football"), _ddgs("Ibrahim Osman football")], "The Guardian", "Ibrahim Osman và Yasin Ayari giúp chủ nhà dẫn trước 2-0"),
            _slot("sentence", 3, [_ddgs("Edan Diop AS Monaco"), _ddgs("AS Monaco celebration football")], "AS Monaco", "Edan Diop lập cú đúp chỉ trong hai phút để gỡ hòa cho đội bóng Công quốc"),
            _slot("sentence", 4, [_ddgs("Fabian Hurzeler Brighton manager"), _ddgs("AS Monaco team celebration")], "The Guardian", "HLV Fabian Hurzeler tiếc nuối khi đội đánh rơi ba điểm ở phút cuối"),
        ],
    },
    {
        "id": 6,
        "group": "U17 WORLD CUP 2026",
        "title": "Xác định chung kết U17 World Cup 2026: U17 Italy đè bẹp U17 Pháp 3-0, Tây Ban Nha thắng luân lưu Senegal",
        "summary": (
            "Hai trận bán kết FIFA U17 World Cup 2026 diễn ra tối 10 tháng 12 tại Qatar đã khép lại với những kịch bản đầy bất ngờ. "
            "Ở trận bán kết đầu tiên, U17 Italy thi đấu thăng hoa để đè bẹp ứng viên vô địch U17 Pháp 3-0, nhờ bàn mở tỷ số của Federico Croci và cú đúp từ Jacopo Landi. "
            "Trong cặp đấu còn lại, U17 Senegal chơi đầy quả cảm dù mất người vì thẻ đỏ của Ibrahima Dione và cầm hòa U17 Tây Ban Nha 0-0 sau 90 phút. "
            "Trên chấm luân lưu 11 mét, bản lĩnh giúp U17 Tây Ban Nha thắng 4-2 để hẹn đấu U17 Italy trong trận chung kết diễn ra ngày 13 tháng 12."
        ),
        "source": "Tuổi Trẻ / Dân Trí / VnExpress / FIFA",
        "news_source": "FIFA / VNEXPRESS / DÂN TRÍ",
        "credit": "FIFA / Azzurri / SEFF",
        "voice_preset": "secondary",
        "sentence_charts": {
            "4": {
                "kind": "split_contrast",
                "kicker": "CHUNG KẾT FIFA U17 WORLD CUP 2026 • QATAR",
                "title": "Hai đại diện châu Âu hẹn nhau ở trận tranh cúp ngày 13/12",
                "left_title": "U17 TÂY BAN NHA",
                "left_value": "4-2 PEN",
                "left_sub": "Hòa Senegal 0-0 rồi thắng luân lưu bản lĩnh",
                "left_color": "#F59E0B",
                "right_title": "U17 ITALY",
                "right_value": "THẮNG 3-0",
                "right_sub": "Quật ngã U17 Pháp (Croci 24', Landi 61', 80')",
                "right_color": "#06B6D4",
                "exit_fx": "zoom_dissolve",
            },
        },
        "slots": [
            _slot("title", 0, [_url(VNE_U17_ITA), _url(VNE_U17_ESP)], "VnExpress / FIFA", "U17 Italy và U17 Tây Ban Nha giành vé vào chung kết U17 World Cup 2026"),
            _slot("sentence", 1, [_url(DT_U17_ITA), _url(DT_U17_ESP)], "Dân Trí", "Hai trận bán kết tại Học viện Aspire diễn ra đầy kịch tính"),
            _slot("sentence", 2, [_url(VNE_U17_ITA), _url(DT_U17_ITA)], "VnExpress / Dân Trí", "U17 Italy gây bất ngờ khi đánh bại U17 Pháp với tỷ số 3-0"),
            _slot("sentence", 3, [_url(VNE_U17_ESP), _url(TT_U17_ESP)], "VnExpress / Tuổi Trẻ", "U17 Senegal phòng ngự kiên cường dù phải chơi thiếu người"),
            _slot("sentence", 4, [_url(DT_U17_ESP), _url(VNE_U17_ITA)], "Dân Trí / VnExpress", "Tây Ban Nha thắng luân lưu 4-2 để gặp Italy ở chung kết ngày 13 tháng 12"),
        ],
    },
    {
        "id": 7,
        "group": "NGOẠI HẠNG ANH",
        "title": "Aston Villa gia hạn hợp đồng kỷ lục đến năm 2031 với HLV Unai Emery",
        "summary": (
            "Ngày 10 tháng 12, câu lạc bộ Aston Villa chính thức công bố gia hạn hợp đồng dài hạn, giữ chân huấn luyện viên trưởng Unai Emery ở lại sân Villa Park đến năm 2031. "
            "Thỏa thuận mới đặt dấu chấm hết cho mọi tin đồn, liên hệ nhà cầm quân người Tây Ban Nha với các đội bóng lớn tại Ngoại hạng Anh trong thời gian qua. "
            "Kể từ khi nhậm chức vào tháng 11 năm 2022, Emery đã làm thay đổi hoàn toàn bộ mặt Aston Villa với hai mùa giải liên tiếp giành vé dự Champions League. "
            "Đỉnh cao là chức vô địch Europa League lịch sử vừa qua, giúp chiến lược gia này nâng kỷ lục cá nhân lên năm lần đăng quang tại đấu trường này."
        ),
        "source": "BBC Sport / Aston Villa FC",
        "news_source": "BBC SPORT / ASTON VILLA",
        "credit": "BBC Sport / Aston Villa",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_ddgs("Unai Emery Aston Villa manager"), _ddgs("Villa Park stadium Aston Villa")], "BBC Sport", "Aston Villa trói chân HLV Unai Emery tới năm 2031"),
            _slot("sentence", 1, [_ddgs("Unai Emery Aston Villa touchline"), _ddgs("Aston Villa football team")], "Aston Villa FC", "Bản hợp đồng dài hạn mới khẳng định niềm tin tuyệt đối từ ban lãnh đạo"),
            _slot("sentence", 2, [_ddgs("Unai Emery smiling Aston Villa"), _ddgs("Villa Park Premier League")], "BBC Sport", "Chấm dứt mọi đồn đoán về tương lai của chiến lược gia Tây Ban Nha"),
            _slot("sentence", 3, [_ddgs("Aston Villa Champions League celebration"), _ddgs("Unai Emery coaching")], "BBC Sport", "Dấu ấn đưa Aston Villa trở lại sân chơi danh giá nhất châu Âu"),
            _slot("sentence", 4, [_ddgs("Unai Emery Europa League trophy"), _ddgs("Aston Villa fans Villa Park")], "BBC Sport", "Kỷ lục gia với năm lần vô địch Europa League trong sự nghiệp"),
        ],
    },
    {
        "id": 8,
        "group": "BÓNG ĐÁ THẾ GIỚI",
        "title": "FIFA dừng trao giải Hòa bình năm 2026 sau làn sóng tranh cãi quanh ông Donald Trump",
        "summary": (
            "Theo tiết lộ của tờ The Guardian, Ủy ban Trách nhiệm xã hội FIFA trong cuộc họp tại Zurich đã đề nghị tạm dừng trao giải thưởng Hòa bình trong năm 2026. "
            "Động thái này xuất phát từ làn sóng phản đối dữ dội, sau khi Chủ tịch Gianni Infantino trao giải thưởng đầu tiên cho Tổng thống Mỹ Donald Trump hồi cuối năm ngoái. "
            "Nhiều liên đoàn thành viên như Na Uy, cùng các nghị sĩ châu Âu chỉ trích FIFA vi phạm nguyên tắc trung lập chính trị khi vinh danh một nguyên thủ quốc gia. "
            "Tương lai lâu dài của giải thưởng đã bị hoãn quyết định sang năm 2027, và ông Donald Trump có thể trở thành người duy nhất từng nhận danh hiệu này."
        ),
        "source": "The Guardian / VnExpress / Tuổi Trẻ",
        "news_source": "THE GUARDIAN / VNEXPRESS",
        "credit": "VnExpress / Reuters",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(VNE_TRUMP_1), _url(VNE_TRUMP_2)], "VnExpress / Reuters", "FIFA quyết định dừng trao giải Hòa bình năm 2026"),
            _slot("sentence", 1, [_url(VNE_TRUMP_2), _ddgs("FIFA headquarters Zurich")], "VnExpress", "Ủy ban Trách nhiệm xã hội FIFA họp bàn tại Zurich"),
            _slot("sentence", 2, [_url(VNE_TRUMP_1), _url(VNE_TRUMP_3)], "VnExpress", "Tranh cãi bùng phát sau lễ trao giải cho Tổng thống Mỹ Donald Trump"),
            _slot("sentence", 3, [_url(VNE_TRUMP_3), _ddgs("Gianni Infantino FIFA press conference")], "VnExpress", "Nhiều liên đoàn thành viên phản đối vì lo ngại vi phạm trung lập chính trị"),
            _slot("sentence", 4, [_url(VNE_TRUMP_2), _url(VNE_TRUMP_1)], "VnExpress", "Tương lai giải thưởng bị hoãn tới năm 2027 và đứng trước nguy cơ xóa bỏ"),
        ],
    },
    {
        "id": 9,
        "group": "LA LIGA",
        "title": "Athletic Bilbao tung video vạch mặt Real Madrid gây sức ép lên trọng tài và hạ thấp đối thủ",
        "summary": (
            "Câu lạc bộ Athletic Bilbao vừa gây chú ý lớn tại Tây Ban Nha, khi đăng tải một đoạn video dài hai phút rưỡi chỉ trích thẳng thắn Real Madrid. "
            "Đội bóng xứ Basque cáo buộc kênh truyền hình nội bộ Real Madrid TV đã cắt ghép phiến diện, bóp méo bối cảnh sau trận hòa 1-1 ở vòng 15 La Liga. "
            "Theo Bilbao, cách làm truyền thông này nhằm gây sức ép nặng nề lên giới trọng tài, đồng thời làm tổn hại uy tín của các đối thủ tại giải quốc nội. "
            "Thông điệp bảo vệ sự tôn trọng đối thủ của Athletic Bilbao lập tức nhận được sự đồng tình, từ nhiều câu lạc bộ La Liga và Hiệp hội Trọng tài Tây Ban Nha."
        ),
        "source": "VnExpress / EFE / AP",
        "news_source": "VNEXPRESS / EFE",
        "credit": "VnExpress / EFE / AP",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(VNE_BIL_RM_2), _url(VNE_BIL_RM_1)], "VnExpress / EFE", "Athletic Bilbao công khai chỉ trích kênh truyền hình nội bộ Real Madrid"),
            _slot("sentence", 1, [_url(VNE_BIL_RM_1), _url(VNE_BIL_RM_2)], "VnExpress", "Đoạn video dài hơn hai phút nhắm vào cách truyền thông của đội bóng Hoàng gia"),
            _slot("sentence", 2, [_url(VNE_BIL_RM_3), _url(VNE_BIL_RM_4)], "VnExpress / AP", "Tranh cãi bắt nguồn từ các tình huống trọng tài ở trận hòa 1-1 tại San Mames"),
            _slot("sentence", 3, [_url(VNE_BIL_RM_4), _url(VNE_BIL_RM_1)], "VnExpress", "Bilbao cho rằng những góc nhìn một chiều đang tạo áp lực bất công lên trọng tài"),
            _slot("sentence", 4, [_url(VNE_BIL_RM_2), _url(VNE_BIL_RM_3)], "VnExpress", "Nhiều đội bóng La Liga và giới trọng tài ủng hộ tiếng nói của Athletic Bilbao"),
        ],
    },
    {
        "id": 10,
        "group": "Y HỌC THỂ THAO",
        "title": "Nghiên cứu chấn động: Cầu thủ chuyên nghiệp có nguy cơ mắc bệnh thần kinh vận động MND cao gấp đôi",
        "summary": (
            "Một công trình nghiên cứu do Đại học King's College London công bố vừa gây chấn động giới bóng đá Anh, về rủi ro bệnh thần kinh vận động MND. "
            "Phân tích dữ liệu của hơn 26000 cầu thủ nam chuyên nghiệp giai đoạn 1946 đến 2015 cho thấy, tỷ lệ mắc bệnh ở cầu thủ là 1 trên 150, cao gấp đôi mức 1 trên 300 của người thường. "
            "Đáng ngạc nhiên là các tiền vệ đối mặt rủi ro cao gấp ba lần, trong khi hậu vệ vốn đánh đầu nhiều nhất lại có tỷ lệ thấp hơn đồng đội. "
            "Các nhà khoa học khẳng định bóng đá không trực tiếp gây bệnh, mà có thể liên quan đến đặc thù vận động cường độ cao hoặc cơ địa thể lực đặc biệt."
        ),
        "source": "BBC Sport / King's College London",
        "news_source": "BBC SPORT",
        "credit": "BBC Sport / Premier League",
        "voice_preset": "secondary",
        "sentence_charts": {
            "2": {
                "kind": "stat_bars",
                "kicker": "NGHIÊN CỨU HƠN 26000 CẦU THỦ CHUYÊN NGHIỆP (1946–2015)",
                "title": "Tỷ lệ nguy cơ mắc bệnh thần kinh vận động MND suốt đời",
                "unit": "Báo cáo King's College London & Viện MND Vương quốc Anh",
                "items": [
                    {"label": "Tiền vệ chuyên nghiệp", "value": 100, "display": "Cao gấp 3 lần", "highlight": True},
                    {"label": "Mặt bằng cầu thủ chuyên nghiệp", "value": 67, "display": "1/150 (Gấp đôi người thường)", "color": "linear-gradient(90deg, #38BDF8, #06B6D4)"},
                    {"label": "Dân số phổ thông", "value": 33, "display": "1/300", "color": "linear-gradient(90deg, #64748B, #94A3B8)"},
                ],
                "exit_fx": "fold_vertical",
            },
        },
        "slots": [
            _slot("title", 0, [_ddgs("football player header action Premier League"), _ddgs("footballer midfield match England")], "BBC Sport", "Nghiên cứu mới về nguy cơ bệnh thần kinh vận động ở cầu thủ chuyên nghiệp"),
            _slot("sentence", 1, [_ddgs("medical research laboratory brain science"), _ddgs("English football match pitch")], "BBC Sport", "Nghiên cứu thực hiện bởi Đại học King's College London"),
            _slot("sentence", 2, [_ddgs("football players midfield Premier League"), _ddgs("soccer player heading ball")], "BBC Sport", "Khảo sát hơn 26000 cầu thủ chuyên nghiệp giai đoạn 1946 đến 2015"),
            _slot("sentence", 3, [_ddgs("football defender tackle Premier League"), _ddgs("football striker running pitch")], "BBC Sport", "Tiền vệ có nguy cơ cao gấp ba lần trong khi hậu vệ lại thấp hơn"),
            _slot("sentence", 4, [_ddgs("Wembley Stadium London pitch"), _ddgs("Premier League match ball grass")], "BBC Sport", "Lợi ích tim mạch của bóng đá vẫn vượt xa tỷ lệ rủi ro hiếm gặp"),
        ],
    },
    {
        "id": 11,
        "group": "CỜ VUA THẾ GIỚI",
        "title": "Kỳ thủ 21 tuổi Javokhir Sindarov trở thành Vua cờ thứ 19 trong lịch sử thế giới",
        "summary": (
            "Tối 10 tháng 12 tại Geneva Thụy Sĩ, làng cờ vua thế giới chính thức đón nhận Vua cờ thứ 19 trong lịch sử khi Javokhir Sindarov đăng quang ngôi vô địch. "
            "Bước vào ván đấu thứ 13 với lợi thế dẫn điểm an toàn, kỳ thủ 21 tuổi người Uzbekistan cầm quân trắng thủ hòa thành công Gukesh Dommaraju sau 69 nước đi. "
            "Kết quả này ấn định tỷ số chung cuộc 7,5 - 5,5 nghiêng về Sindarov, giúp anh lên ngôi vô địch mà không cần đánh ván thứ 14 cuối cùng. "
            "Trước đó ở ván 12 đúng dịp sinh nhật tuổi 21, Sindarov từng tạo bước ngoặt quyết định bằng nước thí hậu thiên tài để khuất phục đương kim vô địch."
        ),
        "source": "VnExpress / Tuổi Trẻ / World Chess / FIDE",
        "news_source": "VNEXPRESS / FIDE",
        "credit": "FIDE / VnExpress / Tuổi Trẻ",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(VNE_SINDAROV_1), _url(TT_SINDAROV)], "FIDE / VnExpress", "Javokhir Sindarov trở thành Vua cờ thứ 19 ở tuổi 21"),
            _slot("sentence", 1, [_url(VNE_SINDAROV_2), _ddgs("Javokhir Sindarov Uzbekistan chess")], "FIDE / VnExpress", "Kỳ thủ Uzbekistan bắt tay Gukesh tại Thụy Sĩ ngày 10 tháng 12"),
            _slot("sentence", 2, [_ddgs("Gukesh Dommaraju Javokhir Sindarov chess"), _url(VNE_SINDAROV_2)], "FIDE / VnExpress", "Sindarov cầm trắng thủ hòa Gukesh sau 69 nước đi ở ván 13"),
            _slot("sentence", 3, [_url(TT_SINDAROV), _url(VNE_SINDAROV_2)], "Tuổi Trẻ / FIDE", "Chiến thắng chung cuộc 7,5 - 5,5 giúp anh vô địch sớm một ván"),
            _slot("sentence", 4, [_url(VNE_SINDAROV_1), _ddgs("FIDE World Chess Championship trophy")], "VnExpress", "Bước ngoặt đến từ nước thí hậu thiên tài đúng ngày sinh nhật tuổi 21"),
        ],
    },
    {
        "id": 12,
        "group": "QUYỀN ANH HẠNG NẶNG",
        "title": "Tyson Fury từ chối bắt tay Anthony Joshua tại lễ cân nặng, hơn đối thủ 8 kg trước đại chiến Cardiff",
        "summary": (
            "Rạng sáng 11 tháng 12 theo giờ Việt Nam, buổi lễ cân nặng trước trận tranh đai hạng nặng WBA giữa Tyson Fury và Anthony Joshua đã diễn ra đầy căng thẳng tại Xứ Wales. "
            "Tyson Fury bước lên bàn cân ở mức khoảng 122 kg, nặng hơn Anthony Joshua đúng 8 kg khi cựu vô địch Olympic chỉ đạt mức 114 kg. "
            "Ngay sau khi rời bàn cân, Joshua chủ động đưa tay bày tỏ sự tôn trọng, nhưng Fury lập tức gạt phắt và buông lời thách thức đối thủ. "
            "Trận siêu kinh điển toàn Anh kéo dài 12 hiệp sẽ chính thức thượng đài vào đêm 11 tháng 12 tại sân vận động Principality ở Cardiff."
        ),
        "source": "BBC Sport / Sky Sports",
        "news_source": "BBC SPORT / SKY SPORTS",
        "credit": "Sky Sports / BBC Sport",
        "voice_preset": "secondary",
        "sentence_charts": {
            "2": {
                "kind": "split_contrast",
                "kicker": "LỄ CÂN NẶNG WBA HẠNG NẶNG • CARDIFF",
                "title": "Tyson Fury nặng hơn Anthony Joshua 8 kg trước giờ thượng đài",
                "left_title": "TYSON FURY",
                "left_value": "122 KG",
                "left_sub": "270 lbs • Từ chối bắt tay, hẹn hạ knock-out",
                "left_color": "#06B6D4",
                "right_title": "ANTHONY JOSHUA",
                "right_value": "114 KG",
                "right_sub": "252 lbs • Chủ động bắt tay nhưng bị gạt bỏ",
                "right_color": "#F59E0B",
                "exit_fx": "collapse_down",
            },
        },
        "slots": [
            _slot("title", 0, [_ddgs("Tyson Fury Anthony Joshua weigh in 2026"), _ddgs("Tyson Fury Anthony Joshua face off")], "BBC Sport / Sky Sports", "Tyson Fury từ chối bắt tay Anthony Joshua tại buổi cân nặng"),
            _slot("sentence", 1, [_ddgs("Tyson Fury boxing training workout"), _ddgs("Principality Stadium Cardiff boxing")], "BBC Sport", "Không khí căng thẳng tại buổi cân chính thức ở Xứ Wales"),
            _slot("sentence", 2, [_ddgs("Anthony Joshua boxing workout portrait"), _ddgs("Tyson Fury heavyweight boxer")], "Sky Sports", "Fury đạt 122 kg và tạo lợi thế nặng hơn Joshua 8 kg"),
            _slot("sentence", 3, [_ddgs("Tyson Fury angry microphone boxing"), _ddgs("Anthony Joshua boxing press")], "BBC Sport", "Fury gạt phắt cái bắt tay thiện chí của đối thủ trên sân khấu"),
            _slot("sentence", 4, [_ddgs("Principality Stadium Cardiff"), _ddgs("Tyson Fury Anthony Joshua")], "Sky Sports", "Trận tranh đai WBA hạng nặng diễn ra đêm 11 tháng 12 tại Cardiff"),
        ],
    },
    {
        "id": 13,
        "group": "FORMULA 1",
        "title": "McLaren tung góc quay 360 độ mới kháng cáo án phạt 7,7 triệu bảng của Lando Norris",
        "summary": (
            "Đội đua McLaren chuẩn bị bước vào phiên điều trần trực tuyến với Liên đoàn Ôtô Quốc tế FIA trong ngày 11 tháng 12, để lật lại án phạt tại chặng cuối Abu Dhabi. "
            "Trước đó, Lando Norris bị phạt cộng năm giây vì lỗi vượt ra ngoài đường đua khi phòng thủ trước George Russell, khiến anh tụt từ hạng tư xuống hạng năm. "
            "Hệ quả là McLaren đánh mất vị trí thứ ba trên bảng xếp hạng đồng đội vào tay Red Bull đúng một điểm, tương đương khoản tiền thưởng 7,7 triệu bảng. "
            "Theo BBC Sport, McLaren quyết định nộp bổ sung dữ liệu camera 360 độ chưa từng công bố trên xe của cả hai tay đua làm bằng chứng mới."
        ),
        "source": "BBC Sport / Formula 1 / RacingNews365",
        "news_source": "BBC SPORT / FORMULA 1",
        "credit": "BBC Sport / F1",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_ddgs("Lando Norris McLaren MCL39 Formula 1"), _ddgs("McLaren F1 Abu Dhabi Grand Prix")], "BBC Sport / F1", "McLaren kháng cáo án phạt 5 giây của Lando Norris tại Abu Dhabi"),
            _slot("sentence", 1, [_ddgs("Yas Marina Circuit Abu Dhabi night F1"), _ddgs("Formula 1 Abu Dhabi Grand Prix track")], "Formula 1", "Phiên điều trần trực tuyến của FIA diễn ra trong ngày 11 tháng 12"),
            _slot("sentence", 2, [_ddgs("Lando Norris George Russell F1"), _ddgs("George Russell Mercedes F1")], "BBC Sport", "Pha tranh chấp với George Russell khiến Norris bị cộng 5 giây"),
            _slot("sentence", 3, [_ddgs("McLaren F1 garage pit wall"), _ddgs("Red Bull Racing F1 car")], "RacingNews365", "McLaren mất hạng ba đồng đội và 7,7 triệu bảng chỉ vì kém 1 điểm"),
            _slot("sentence", 4, [_ddgs("Lando Norris helmet McLaren cockpit"), _ddgs("McLaren Formula 1 pit stop")], "BBC Sport", "Đội đua Anh dùng góc quay 360 độ mới để xin xem xét lại phán quyết"),
        ],
    },
    {
        "id": 14,
        "group": "VÕ THUẬT UFC",
        "title": "Bóng ma bán độ rung chuyển UFC: Công tố viên Mỹ truy tố cựu HLV James Krause và hai võ sĩ",
        "summary": (
            "Ngày 10 tháng 12 tại tòa án liên bang Brooklyn, cơ quan công tố Mỹ chính thức công bố cáo trạng truy tố đường dây cá cược và dàn xếp tỷ số trong giải UFC. "
            "Ba cái tên bị buộc tội gồm cựu huấn luyện viên nổi tiếng James Krause, cùng hai võ sĩ từng thi đấu tại UFC là Darrick Minner và Jeffrey Molina. "
            "Theo hồ sơ điều tra, nhóm bị cáo bị cáo buộc sử dụng thông tin chấn thương nội bộ và dàn xếp một trận đấu để trục lợi cá cược phi pháp. "
            "Vụ án giáng một đòn mạnh vào uy tín giải võ tổng hợp lớn nhất hành tinh, ngay trước thềm sự kiện UFC 335 cuối tuần này."
        ),
        "source": "BBC Sport / CityNews",
        "news_source": "BBC SPORT / CITYNEWS",
        "credit": "BBC Sport / UFC",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_ddgs("UFC octagon cage arena Las Vegas"), _ddgs("James Krause UFC coach")], "BBC Sport / UFC", "Cựu HLV James Krause và hai võ sĩ UFC bị truy tố tội dàn xếp trận đấu"),
            _slot("sentence", 1, [_ddgs("federal courthouse Brooklyn New York"), _ddgs("UFC fight arena")], "CityNews", "Cáo trạng được công tố viên liên bang tại Brooklyn công bố ngày 10 tháng 12"),
            _slot("sentence", 2, [_ddgs("Darrick Minner UFC fighter"), _ddgs("Jeffrey Molina UFC")], "BBC Sport", "Hai võ sĩ Darrick Minner và Jeffrey Molina vướng vào đường dây cá cược"),
            _slot("sentence", 3, [_ddgs("MMA UFC referee fighter octagon"), _ddgs("sports betting odds screen")], "BBC Sport", "Nhóm bị cáo bị điều tra hành vi dùng tin nội bộ để đặt cược"),
            _slot("sentence", 4, [_ddgs("UFC 335 T-Mobile Arena Las Vegas"), _ddgs("UFC championship belt")], "UFC", "Bê bối nổ ra ngay trước thềm sự kiện UFC 335 tại Las Vegas"),
        ],
    },
    {
        "id": 15,
        "group": "QUẦN VỢT THẾ GIỚI",
        "title": "Làng quần vợt dậy sóng khi ATP cắt giảm tiền thưởng và quy mô nội dung đánh đôi từ năm 2028",
        "summary": (
            "Hội đồng Hiệp hội Quần vợt Nam chuyên nghiệp ATP vừa bỏ phiếu thông qua gói cải tổ gây tranh cãi, cắt giảm mạnh quy mô và tiền thưởng nội dung đánh đôi từ năm 2028. "
            "Theo quy định mới, tỷ lệ quỹ thưởng dành cho đánh đôi bị hạ từ 20 phần trăm xuống còn 15 phần trăm, chuyển khoảng 9,2 triệu USD sang hỗ trợ vòng loại đánh đơn. "
            "Đồng thời, số cặp tham dự các giải Masters 1000 cũng bị thu hẹp từ 32 xuống còn 24 cặp, cùng nhiều cắt giảm ở hệ thống ATP 500 và 250. "
            "Tay vợt số một đánh đôi thế giới Henry Patten bức xúc gọi đây là một ngày buồn cho quần vợt, vì quyết định này dập tắt giấc mơ của nhiều vận động viên chuyên đôi."
        ),
        "source": "BBC Sport / The Straits Times",
        "news_source": "BBC SPORT / STRAITS TIMES",
        "credit": "BBC Sport / LTA",
        "voice_preset": "primary",
        "sentence_charts": {
            "2": {
                "kind": "hud_kpi_card",
                "badge": "CẢI TỔ GÂY TRANH CÃI CỦA ATP TỪ NĂM 2028",
                "big_value": "20% → 15% QUỸ THƯỞNG",
                "label": "Chuyển 9,2 triệu USD từ đánh đôi sang vòng loại & vòng đầu đánh đơn",
                "sub": "Nhánh Masters 1000 giảm từ 32 xuống 24 cặp • Số 1 thế giới Henry Patten phản đối",
                "exit_fx": "zoom_dissolve",
            },
        },
        "slots": [
            _slot("title", 0, [_ddgs("Henry Patten Harri Heliovaara tennis"), _ddgs("ATP Tour tennis doubles match")], "BBC Sport", "Số một đánh đôi thế giới Henry Patten phản đối kế hoạch cắt giảm của ATP"),
            _slot("sentence", 1, [_ddgs("tennis doubles match court"), _ddgs("ATP Tour tennis ball net")], "The Straits Times", "ATP thông qua lộ trình thu hẹp nội dung đánh đôi từ năm 2028"),
            _slot("sentence", 2, [_ddgs("tennis stadium match court ATP"), _ddgs("tennis player serving match")], "BBC Sport", "Tỷ lệ tiền thưởng đánh đôi bị giảm từ 20 xuống 15 phần trăm"),
            _slot("sentence", 3, [_ddgs("ATP Masters 1000 tennis tournament"), _ddgs("tennis doubles celebration")], "BBC Sport", "Các giải Masters 1000 chỉ còn 24 cặp thay vì 32 cặp như hiện tại"),
            _slot("sentence", 4, [_ddgs("Henry Patten tennis trophy"), _ddgs("Harri Heliovaara Henry Patten")], "LTA / BBC Sport", "Henry Patten gọi quyết định của ATP là một ngày buồn cho môn quần vợt"),
        ],
    },
    {
        "id": 16,
        "group": "CẦU LÔNG THẾ GIỚI",
        "title": "BWF World Tour Finals 2026 ngày thứ hai: An Se-young vào bán kết, Kunlavut thắng lại, Antonsen gục ngã",
        "summary": (
            "Ngày thi đấu thứ hai vòng bảng giải BWF World Tour Finals 2026 tại Hàng Châu ngày 10 tháng 12, tiếp tục chứng kiến nhiều màn so tài kịch tính. "
            "Ở nội dung đơn nữ, tay vợt số một thế giới An Se-young thắng ngược ngoạn mục Tomoka Miyazaki sau ba ván 16-21, 21-19 và 21-3 để sớm đoạt vé vào bán kết. "
            "Tại bảng B đơn nam, đương kim số một thế giới Kunlavut Vitidsarn lấy lại thể diện khi vượt qua tài năng trẻ Pháp Alex Lanier 21-16 và 21-19. "
            "Trong khi đó, tay vợt Ấn Độ Lakshya Sen lại gây ấn tượng mạnh khi đánh bại hạt giống Anders Antonsen 18-21, 21-19 và 21-15 sau 81 phút thi đấu."
        ),
        "source": "BWF Badminton / NDTV / Sportsline",
        "news_source": "BWF BADMINTON / NDTV",
        "credit": "BWF Badminton",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_ddgs("An Se-young badminton BWF"), _ddgs("Kunlavut Vitidsarn badminton")], "BWF Badminton", "An Se-young giành vé bán kết còn Kunlavut thắng trận đầu ở Hàng Châu"),
            _slot("sentence", 1, [_ddgs("badminton tournament stadium BWF"), _ddgs("badminton match BWF court")], "BWF Badminton", "Lượt trận thứ hai vòng bảng diễn ra sôi động ngày 10 tháng 12"),
            _slot("sentence", 2, [_ddgs("An Se-young Korea badminton"), _ddgs("Tomoka Miyazaki badminton")], "BWF Badminton", "An Se-young ngược dòng thắng Tomoka Miyazaki 21-3 ở ván quyết định"),
            _slot("sentence", 3, [_ddgs("Kunlavut Vitidsarn Thailand badminton"), _ddgs("Alex Lanier badminton")], "BWF Badminton", "Kunlavut Vitidsarn đánh bại Alex Lanier sau hai ván đấu"),
            _slot("sentence", 4, [_ddgs("Lakshya Sen badminton match"), _ddgs("Anders Antonsen badminton")], "BWF Badminton", "Lakshya Sen hạ Anders Antonsen sau 81 phút kịch tính"),
        ],
    },

    # ═══════════════ CỤM 2: THỂ THAO VIỆT NAM & KHU VỰC (17–26) ═══════════════
    {
        "id": 17,
        "group": "SHOPEE CUP 2026",
        "title": "Công an Hà Nội thoát thua Svay Rieng ở phút bù giờ dù chơi hơn người hơn 70 phút",
        "summary": (
            "Tối 10 tháng 12 trên sân Hàng Đẫy, câu lạc bộ Công an Hà Nội bất ngờ gặp vô vàn khó khăn, khi tiếp đón đại diện Campuchia Svay Rieng ở lượt ba bảng B Shopee Cup. "
            "Đội khách gây sốc với bàn mở tỷ số của Johannes Tartarotti ngay phút thứ 12, trước khi đội trưởng Takashi Odawara nhận thẻ đỏ trực tiếp ở phút 19. "
            "Chơi hơn người hơn 70 phút và tung ra tới 35 cú sút, nhưng chủ nhà vẫn bế tắc cho đến khi trung vệ Bùi Hoàng Việt Anh đánh đầu gỡ hòa 1-1 ở phút bù giờ thứ nhất. "
            "Họp báo sau trận, huấn luyện viên Alexandre Polking thẳng thắn thừa nhận đội bóng dứt điểm quá phung phí, đồng thời khen ngợi tinh thần không bỏ cuộc của học trò."
        ),
        "source": "Thanh Niên / Tuổi Trẻ / VnExpress / Dân Trí",
        "news_source": "THANH NIÊN / TUỔI TRẺ",
        "credit": "Tuổi Trẻ / VnExpress",
        "voice_preset": "primary",
        "sentence_charts": {
            "3": {
                "kind": "hud_kpi_card",
                "badge": "SHOPEE CUP 2026 • SÂN HÀNG ĐẪY",
                "big_value": "35 CÚ SÚT / 1 BÀN",
                "label": "Công an Hà Nội chơi hơn người từ phút 19 nhưng chỉ gỡ hòa 1-1 ở phút 90+1",
                "sub": "HLV Polking: 'Chúng tôi sút 35 lần và chỉ ghi 1 bàn, hòa vẫn đỡ hơn thua'",
                "exit_fx": "slide_left_blur",
            },
        },
        "slots": [
            _slot("title", 0, [_url(VNE_CAHN), _url(TT_CAHN_1)], "VnExpress / Tuổi Trẻ", "Bùi Hoàng Việt Anh cứu Công an Hà Nội khỏi trận thua trước Svay Rieng"),
            _slot("sentence", 1, [_url(TT_CAHN_1), _url(TT_CAHN_2)], "Tuổi Trẻ", "Công an Hà Nội dồn ép nghẹt thở trên sân Hàng Đẫy tối 10 tháng 12"),
            _slot("sentence", 2, [_url(TT_CAHN_3), _url(TT_CAHN_4)], "Tuổi Trẻ", "Svay Rieng mở tỷ số phút 12 nhưng mất người từ phút 19"),
            _slot("sentence", 3, [_url(TT_CAHN_2), _url(TT_CAHN_3)], "Tuổi Trẻ", "Chủ nhà tung 35 cú dứt điểm trước khi gỡ hòa ở phút bù giờ"),
            _slot("sentence", 4, [_url(TT_CAHN_POLKING), _url(TT_CAHN_1)], "Tuổi Trẻ", "HLV Alexandre Polking thẳng thắn chỉ ra sự phung phí của hàng công"),
        ],
    },
    {
        "id": 18,
        "group": "BÓNG ĐÁ VIỆT NAM",
        "title": "Báo Anh tiết lộ Man Utd đồng ý sang Việt Nam du đấu hè 2027, dự kiến chạm trán PSG tại Hà Nội",
        "summary": (
            "Chiều 10 tháng 12, chuyên trang uy tín The Athletic của Anh tiết lộ Manchester United đã đạt thỏa thuận sơ bộ sang Việt Nam du đấu vào mùa hè năm 2027. "
            "Tâm điểm của chuyến đi tiền mùa giải này, được dự kiến là trận giao hữu đình đám giữa Quỷ đỏ và gã khổng lồ nước Pháp Paris Saint-Germain. "
            "Trận cầu đinh nhiều khả năng diễn ra tại một siêu sân vận động mới ở Hà Nội đang được triển khai xây dựng, nhằm phục vụ chiến lược mở rộng thương mại toàn cầu. "
            "Dù vậy, nguồn tin lưu ý kế hoạch vẫn phụ thuộc vào tiến độ hoàn thành hạ tầng sân bãi tại Việt Nam, cũng như lịch trình thực tế của Man Utd tại Ngoại hạng Anh."
        ),
        "source": "The Athletic / VnExpress / SGGP",
        "news_source": "THE ATHLETIC / VNEXPRESS",
        "credit": "VnExpress / AP",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(VNE_MU_VN), _ddgs("Manchester United PSG football match")], "VnExpress / AP", "Man Utd đạt thỏa thuận sơ bộ sang Việt Nam đá giao hữu hè 2027"),
            _slot("sentence", 1, [_ddgs("Old Trafford Manchester United stadium"), _ddgs("Manchester United training squad")], "VnExpress", "Tờ The Athletic hé lộ kế hoạch du đấu Đông Nam Á của Quỷ đỏ"),
            _slot("sentence", 2, [_ddgs("Paris Saint-Germain team celebration"), _ddgs("Manchester United vs PSG")], "VnExpress", "Trận đấu tâm điểm dự kiến là cuộc đối đầu giữa Man Utd và PSG"),
            _slot("sentence", 3, [_ddgs("modern football stadium architecture Hanoi"), _ddgs("football fans Vietnam stadium")], "SGGP", "Trận giao hữu hướng tới tổ chức tại siêu sân vận động mới ở Hà Nội"),
            _slot("sentence", 4, [_ddgs("Mauricio Pochettino Manchester United"), _url(VNE_MU_VN)], "VnExpress", "Kế hoạch cuối cùng còn chờ tiến độ sân bãi và lịch thi đấu Ngoại hạng Anh"),
        ],
    },
    {
        "id": 19,
        "group": "BILLIARDS CAROM 3 BĂNG",
        "title": "Trần Quyết Chiến thua ngược số 1 thế giới 39-40 nhưng vẫn vào vòng 1/8 World Cup Ai Cập",
        "summary": (
            "Tối 10 tháng 12 tại vòng 32 cơ thủ World Cup billiards Hurghada ở Ai Cập, Trần Quyết Chiến mở màn bảng A bằng chiến thắng kịch tính 40-38 trước Alejandro Santiago. "
            "Bước sang lượt trận thứ hai chạm trán cơ thủ số một thế giới Cho Myung-woo, đại diện Việt Nam chơi bùng nổ ở hiệp hai với sê-ri tám điểm để dẫn ngược 39-30. "
            "Tuy nhiên ở thời khắc chỉ còn cách chiến thắng đúng một điểm, Quyết Chiến lại đánh hỏng thế bi khó và để đối thủ Hàn Quốc lội ngược dòng thắng 40-39. "
            "Dẫu nhận thất bại đầy tiếc nuối, Trần Quyết Chiến vẫn xuất sắc giành vé đi tiếp vào vòng 1/8 cùng đồng đội Trần Thanh Lực, người vừa hạ Nady Riad 40-34."
        ),
        "source": "Lao Động / Thanh Niên / Báo Hải Phòng",
        "news_source": "LAO ĐỘNG / THANH NIÊN",
        "credit": "Thanh Niên / Lao Động",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_ddgs("Trần Quyết Chiến billiards carom 3 cushion"), _ddgs("Cho Myung-woo billiards carom")], "Lao Động / Thanh Niên", "Trần Quyết Chiến so tài kịch tính với số 1 thế giới Cho Myung-woo"),
            _slot("sentence", 1, [_ddgs("3 cushion carom billiards player"), _ddgs("carom 3 cushion billiards table")], "Lao Động", "Quyết Chiến khởi đầu vòng 32 bằng thắng lợi 40-38 trước cơ thủ Mexico"),
            _slot("sentence", 2, [_ddgs("Cho Myung-woo UMB World Cup"), _ddgs("Trần Quyết Chiến billiards match")], "Thanh Niên", "Tay cơ Việt Nam dẫn tới 39-30 ở lượt cơ 19 trước đối thủ Hàn Quốc"),
            _slot("sentence", 3, [_ddgs("billiards carom player aiming cue"), _ddgs("Cho Myung-woo celebration")], "Lao Động", "Cho Myung-woo tận dụng cơ hội cuối để thắng ngược sát nút 40-39"),
            _slot("sentence", 4, [_ddgs("Trần Thanh Lực billiards carom"), _ddgs("UMB World Cup Hurghada billiards")], "Lao Động", "Cả Trần Quyết Chiến lẫn Trần Thanh Lực đều ghi danh vào vòng 1/8"),
        ],
    },
    {
        "id": 20,
        "group": "BÓNG ĐÁ ĐÔNG NAM Á",
        "title": "Malaysia nhận thông báo mới từ CAS vụ nhập tịch gian lận khiến họ bị xử thua tuyển Việt Nam 0-3",
        "summary": (
            "Liên quan đến bê bối bảy cầu thủ nhập tịch gian lận hồ sơ khiến tuyển Malaysia bị xử thua tuyển Việt Nam 0-3, Tòa án Trọng tài Thể thao CAS vừa phát đi thông báo mới. "
            "Theo chia sẻ từ đại diện truyền thông CAS với báo giới ngày 9 và 10 tháng 12, toàn văn căn cứ pháp lý cho đơn kháng cáo của Liên đoàn Bóng đá Malaysia sẽ được công bố trước hết năm 2026. "
            "Trước đó, quyết định kỷ luật của FIFA và AFC đã hủy trận thắng 4-0 của Malaysia hồi tháng 6 năm 2025, giúp tuyển Việt Nam rộng cửa giành vé dự Asian Cup 2027. "
            "Không dừng lại ở án phạt cũ, các quan chức FIFA hiện đã trực tiếp tới trụ sở liên đoàn tại Malaysia, để mở rộng điều tra trách nhiệm các cá nhân đứng sau vụ làm giả giấy tờ."
        ),
        "source": "Dân Trí / Thanh Niên / Tuổi Trẻ",
        "news_source": "DÂN TRÍ / THANH NIÊN",
        "credit": "Dân Trí / FAM / FIFA",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(DT_MALAY_1), _url(DT_MALAY_2)], "Dân Trí / FAM", "CAS sắp công bố toàn văn phán quyết vụ Malaysia kháng cáo"),
            _slot("sentence", 1, [_ddgs("Court of Arbitration for Sport Lausanne"), _ddgs("Malaysia football team national")], "Dân Trí", "Thông báo chính thức về thời điểm ra văn bản phán quyết vụ bảy cầu thủ nhập tịch"),
            _slot("sentence", 2, [_url(DT_MALAY_2), _ddgs("Football Association of Malaysia")], "Dân Trí / FIFA", "Hồ sơ kháng cáo của Liên đoàn Bóng đá Malaysia kéo dài sang cuối năm 2026"),
            _slot("sentence", 3, [_ddgs("đội tuyển Việt Nam thi đấu Asian Cup"), _url(DT_MALAY_1)], "Thanh Niên", "Án xử thua 0-3 giúp tuyển Việt Nam nắm lợi thế lớn tại vòng loại Asian Cup 2027"),
            _slot("sentence", 4, [_url(DT_MALAY_2), _ddgs("FIFA headquarters investigation")], "Dân Trí", "FIFA trực tiếp tới trụ sở bóng đá Malaysia để truy cứu trách nhiệm hậu trường"),
        ],
    },
    {
        "id": 21,
        "group": "ĐẠI HỘI THỂ THAO 2026",
        "title": "Xác định hai cặp chung kết lịch sử bóng chuyền Đại hội Thể thao toàn quốc 2026, Thanh Thúy dừng bước",
        "summary": (
            "Tối 10 tháng 12 tại Nhà thi đấu Rạch Miễu TP.HCM, hai trận bán kết còn lại của môn bóng chuyền trong nhà Đại hội Thể thao toàn quốc 2026 đã diễn ra vô cùng sôi nổi. "
            "Ở nội dung nữ, đội Hà Nội dưới sự dẫn dắt của huấn luyện viên Nguyễn Tuấn Kiệt, xuất sắc thắng trắng Tây Ninh của chủ công Trần Thị Thanh Thúy với tỷ số 3-0. "
            "Chiến thắng thuyết phục giúp bóng chuyền nữ Hà Nội lần đầu tiên trong lịch sử, lọt vào trận chung kết Đại hội để chạm trán đương kim vô địch Quân đội. "
            "Tại nhánh nam, đội Công an Nhân dân cũng vượt qua Ninh Bình 3-0, qua đó hẹn gặp đội nam Quân đội trong hai trận tranh huy chương vàng diễn ra ngay ngày 11 tháng 12."
        ),
        "source": "Tuổi Trẻ / Dân Trí / Quân đội Nhân dân",
        "news_source": "TUỔI TRẺ / DÂN TRÍ",
        "credit": "Dân Trí / Tuổi Trẻ",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(DT_VB_HN_TN_2), _url(TT_VB_CAND)], "Dân Trí / Tuổi Trẻ", "Bóng chuyền nữ Hà Nội và nam Công an Nhân dân vào chung kết Đại hội 2026"),
            _slot("sentence", 1, [_url(DT_VB_HN_TN_1), _url(TT_VB_THANHTHUY_1)], "Dân Trí / Tuổi Trẻ", "Nhà thi đấu Rạch Miễu chật kín khán giả trong đêm bán kết 10 tháng 12"),
            _slot("sentence", 2, [_url(TT_VB_THANHTHUY_1), _url(TT_VB_THANHTHUY_2)], "Tuổi Trẻ", "Trần Thị Thanh Thúy và đội Tây Ninh dừng bước trước hàng chắn Hà Nội"),
            _slot("sentence", 3, [_url(TT_VB_THANHTHUY_2), _url(DT_VB_HN_TN_2)], "Tuổi Trẻ / Dân Trí", "Nữ Hà Nội lần đầu tiên vào chung kết Đại hội để đối đầu Quân đội"),
            _slot("sentence", 4, [_url(TT_VB_CAND), _url(DT_VB_HN_TN_1)], "Tuổi Trẻ / Dân Trí", "Nam Công an Nhân dân thắng Ninh Bình 3-0 để tranh HCV với Quân đội"),
        ],
    },
    {
        "id": 22,
        "group": "ĐẠI HỘI THỂ THAO 2026",
        "title": "Đoàn TP.HCM chạm mốc 196 HCV ở Đại hội Thể thao toàn quốc 2026, tiến sát ngôi nhất toàn đoàn sau 24 năm",
        "summary": (
            "Tính đến tối 10 tháng 12, đoàn thể thao chủ nhà TP.HCM tiếp tục củng cố vững chắc ngôi đầu bảng tổng sắp huy chương Đại hội Thể thao toàn quốc lần thứ X. "
            "Với cú bứt phá thêm bốn huy chương vàng áp đảo ở môn thể dục dụng cụ cùng vàng futsal nam sau 12 năm, TP.HCM đã chạm mốc 196 huy chương vàng và tổng 545 huy chương. "
            "Khoảng cách này giúp đoàn thành phố mang tên Bác bỏ xa đoàn xếp nhì Hà Nội với 162 huy chương vàng, và đoàn hạng ba Quân đội với 78 huy chương vàng. "
            "Chỉ còn hai ngày trước lễ bế mạc 12 tháng 12, thể thao TP.HCM đang đứng trước cơ hội lịch sử giải cơn khát ngôi nhất toàn đoàn sau 24 năm chờ đợi."
        ),
        "source": "Dân Trí / Tuổi Trẻ / Thanh Niên / 24h",
        "news_source": "DÂN TRÍ / TUỔI TRẺ",
        "credit": "Dân Trí / Thanh Niên",
        "voice_preset": "secondary",
        "sentence_charts": {
            "3": {
                "kind": "stat_bars",
                "kicker": "BẢNG TỔNG SẮP HUY CHƯƠNG • TỐI 10/12/2026",
                "title": "Top 5 đoàn dẫn đầu Đại hội Thể thao toàn quốc lần thứ X",
                "unit": "Cập nhật tối 10/12 trước ngày thi đấu áp chót",
                "items": [
                    {"label": "1. TP.HCM (Tổng 545 huy chương)", "value": 100, "display": "196 HCV", "highlight": True},
                    {"label": "2. Hà Nội (Tổng 435 huy chương)", "value": 83, "display": "162 HCV", "color": "linear-gradient(90deg, #38BDF8, #06B6D4)"},
                    {"label": "3. Quân đội (Tổng 256 huy chương)", "value": 40, "display": "78 HCV", "color": "linear-gradient(90deg, #10B981, #34D399)"},
                    {"label": "4. Hải Phòng (Tổng 172 huy chương)", "value": 33, "display": "64 HCV", "color": "linear-gradient(90deg, #F59E0B, #FBBF24)"},
                    {"label": "5. Công an Nhân dân (Tổng 162 huy chương)", "value": 28, "display": "54 HCV", "color": "linear-gradient(90deg, #64748B, #94A3B8)"},
                ],
                "exit_fx": "clip_wipe_left",
            },
        },
        "slots": [
            _slot("title", 0, [_url(DT_TPHCM_TDDC), _url(DT_TPHCM_FUTSAL)], "Dân Trí", "Đoàn TP.HCM chạm mốc 196 HCV và dẫn đầu áp đảo Đại hội 2026"),
            _slot("sentence", 1, [_url(DT_TPHCM_GEN), _url(DT_TPHCM_KIEM)], "Dân Trí", "Thể thao TP.HCM tiến gần ngôi nhất toàn đoàn sau 24 năm"),
            _slot("sentence", 2, [_url(DT_TPHCM_TDDC), _url(DT_TPHCM_FUTSAL)], "Dân Trí", "Giành thêm 4 HCV thể dục dụng cụ và HCV futsal nam lịch sử"),
            _slot("sentence", 3, [_url(DT_TPHCM_KIEM), _url(DT_TPHCM_GEN)], "Dân Trí", "TP.HCM bỏ xa Hà Nội 34 HCV trên bảng tổng sắp tối 10 tháng 12"),
            _slot("sentence", 4, [_url(DT_TPHCM_FUTSAL), _url(DT_TPHCM_TDDC)], "Dân Trí", "Đại hội chuẩn bị khép lại với lễ bế mạc vào sáng 12 tháng 12"),
        ],
    },
    {
        "id": 23,
        "group": "CỜ VUA VIỆT NAM",
        "title": "Lê Quang Liêm giành cú đúp HCV cờ vua Đại hội, lỡ hẹn hat-trick vàng",
        "summary": (
            "Chiều 10 tháng 12, môn cờ vua tại Đại hội Thể thao toàn quốc 2026 đã chính thức khép lại, sau ngày thi đấu cuối cùng ở các nội dung cờ siêu chớp đôi. "
            "Đại kiện tướng số một Việt Nam Lê Quang Liêm không thể cùng đồng đội TP.HCM giành thêm huy chương vàng ngày cuối, đành lỡ hẹn với mục tiêu lập hat-trick vàng. "
            "Tuy nhiên, anh vẫn khép lại đại hội ấn tượng với cú đúp huy chương vàng, ở nội dung cờ nhanh đôi nam nữ cùng Nguyễn Thị Mai Hưng và cờ chớp cá nhân nam. "
            "Kết quả chung cuộc ở bộ môn cờ vua chứng kiến đoàn Hà Nội xuất sắc xếp nhất toàn đoàn, ngay phía trên đoàn TP.HCM của Lê Quang Liêm."
        ),
        "source": "Tuổi Trẻ / Thể Thao 247 / SGGP",
        "news_source": "TUỔI TRẺ / SGGP",
        "credit": "Tuổi Trẻ / ChessBase India",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(TT_LQL), _ddgs("Lê Quang Liêm chess tournament")], "Tuổi Trẻ", "Lê Quang Liêm giành cú đúp HCV cờ vua tại Đại hội 2026"),
            _slot("sentence", 1, [_ddgs("chess tournament Vietnam players"), _url(TT_LQL)], "Tuổi Trẻ", "Môn cờ vua Đại hội khép lại chiều 10 tháng 12 với nội dung siêu chớp đôi"),
            _slot("sentence", 2, [_ddgs("Le Quang Liem chess board"), _ddgs("chess clock tournament game")], "Tuổi Trẻ", "Kỳ thủ số một Việt Nam lỡ cơ hội hoàn tất cú hat-trick vàng"),
            _slot("sentence", 3, [_ddgs("Nguyễn Thị Mai Hưng cờ vua"), _url(TT_LQL)], "Thể Thao 247", "Anh vẫn sở hữu hai HCV cờ nhanh đôi nam nữ và cờ chớp cá nhân"),
            _slot("sentence", 4, [_ddgs("thi đấu cờ vua Việt Nam"), _url(TT_LQL)], "SGGP", "Đoàn Hà Nội giành ngôi nhất toàn đoàn bộ môn cờ vua"),
        ],
    },
    {
        "id": 24,
        "group": "CỜ TƯỚNG VIỆT NAM",
        "title": "Tuyển cờ tướng Việt Nam lội ngược dòng thắng Quảng Tây 65-63, vô địch ngay trên đất Trung Quốc",
        "summary": (
            "Sáng 10 tháng 12, đội tuyển cờ tướng Việt Nam gồm tám kỳ thủ đến từ TP.HCM, Đồng Nai và Bắc Ninh tạo nên màn ngược dòng ngoạn mục tại giải giao hữu Cúp Bát Hùng ở Quảng Tây. "
            "Bước vào vòng tám cuối cùng trong thế bị chủ nhà Quảng Tây dẫn trước 57-55, các kỳ thủ Việt Nam đã thi đấu bùng nổ để thắng đậm 10-6 ở lượt đấu quyết định. "
            "Nhờ những thắng lợi then chốt của Nguyễn Minh Nhật Quang, Đào Cao Khoa và Phan Nguyễn Công Minh, tuyển Việt Nam thắng chung cuộc 65-63 để vô địch ngay trên đất Trung Quốc. "
            "Lão tướng 48 tuổi Nguyễn Thành Bảo tiếp tục là điểm tựa vững vàng, khi dẫn đầu thành tích cá nhân toàn giải với tổng cộng 12 điểm."
        ),
        "source": "Tuổi Trẻ / Bongdaplus / Thể Thao 247",
        "news_source": "TUỔI TRẺ / BONGDAPLUS",
        "credit": "Tuổi Trẻ / Baidu / TLKĐ",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(TT_COTUONG_1), _url(TT_COTUONG_2)], "Tuổi Trẻ / TLKĐ", "Tuyển cờ tướng Việt Nam vô địch Cúp Bát Hùng ngay tại Trung Quốc"),
            _slot("sentence", 1, [_url(TT_COTUONG_2), _url(TT_COTUONG_1)], "Tuổi Trẻ", "Đội cờ tướng Việt Nam gồm tám kỳ thủ tranh tài tại Ninh Minh, Quảng Tây"),
            _slot("sentence", 2, [_ddgs("cờ tướng Việt Nam thi đấu"), _ddgs("xiangqi chinese chess tournament")], "Bongdaplus", "Bị dẫn 55-57 sau bảy vòng nhưng Việt Nam thắng 10-6 ở vòng cuối"),
            _slot("sentence", 3, [_ddgs("Đào Cao Khoa Nguyễn Minh Nhật Quang cờ tướng"), _url(TT_COTUONG_1)], "Tuổi Trẻ", "Chiến thắng quyết định giúp Việt Nam lội ngược dòng thắng chung cuộc 65-63"),
            _slot("sentence", 4, [_ddgs("Nguyễn Thành Bảo cờ tướng"), _ddgs("chinese chess board match")], "Tuổi Trẻ / TLKĐ", "Lão tướng Nguyễn Thành Bảo dẫn đầu bảng cá nhân với 12 điểm"),
        ],
    },
    {
        "id": 25,
        "group": "BÓNG ĐÁ NỮ VIỆT NAM",
        "title": "Lần đầu tiên bóng đá nữ Việt Nam thành lập đội tuyển U23, chính thức tập buổi đầu tiên",
        "summary": (
            "Chiều 10 tháng 12 tại Hà Nội, đội tuyển U23 nữ Việt Nam đã chính thức bước vào buổi tập đầu tiên, đánh dấu cột mốc lần đầu tiên bóng đá nữ nước nhà có cấp độ đội tuyển này. "
            "Dưới sự dẫn dắt của huấn luyện viên trưởng Hoàng Văn Phúc, đợt hội quân quy tụ 29 cầu thủ trẻ, nòng cốt là những gương mặt triển vọng như Kiều Oanh, Bảo Trâm và Minh Chuyên. "
            "Việc ra đời lứa U23 giúp hoàn thiện hệ thống đào tạo trẻ từ U14 đến đội tuyển quốc gia, tránh khoảng trống lực lượng chuyển tiếp cho các giải đấu lớn. "
            "Sau giai đoạn tập luyện tại Hà Nội đến ngày 19 tháng 12, toàn đội sẽ sang Trung Quốc tập huấn và đá giao hữu từ 20 đến 30 tháng 12."
        ),
        "source": "VFF / Tuổi Trẻ / Zing News",
        "news_source": "VFF / TUỔI TRẺ",
        "credit": "Tuổi Trẻ / VFF",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(TT_U23NU_1), _url(TT_U23NU_2)], "Tuổi Trẻ / VFF", "Đội tuyển U23 nữ Việt Nam chính thức tập luyện buổi đầu tiên ngày 10 tháng 12"),
            _slot("sentence", 1, [_url(TT_U23NU_2), _url(TT_U23NU_1)], "Tuổi Trẻ", "Cột mốc lịch sử khi bóng đá nữ Việt Nam lần đầu thành lập đội U23"),
            _slot("sentence", 2, [_url(TT_U23NU_3), _url(TT_U23NU_4)], "Tuổi Trẻ", "HLV Hoàng Văn Phúc triệu tập 29 cầu thủ trẻ giàu triển vọng"),
            _slot("sentence", 3, [_url(TT_U23NU_4), _url(TT_U23NU_2)], "Tuổi Trẻ", "Lứa U23 tạo cầu nối nhân sự kế cận cho đội tuyển nữ quốc gia"),
            _slot("sentence", 4, [_ddgs("đội tuyển nữ Việt Nam tập luyện"), _ddgs("bóng đá nữ Việt Nam sân tập")], "Tuổi Trẻ", "Toàn đội sẽ lên đường sang Trung Quốc tập huấn vào ngày 20 tháng 12"),
        ],
    },
    {
        "id": 26,
        "group": "THỂ THAO CỘNG ĐỒNG",
        "title": "Nữ vận động viên Việt Nam gãy chân trên sân pickleball gây sửng sốt truyền thông quốc tế",
        "summary": (
            "Một đoạn video ghi lại tai nạn kinh hoàng tại sân pickleball ở Hải Phòng vừa thu hút sự chú ý mạnh mẽ, từ cộng đồng thể thao trong nước lẫn truyền thông quốc tế ngày 10 tháng 12. "
            "Trong tình huống rướn người lao lên sát lưới cứu bóng, một nữ người chơi phong trào bị mất thăng bằng, ngã quỵ dẫn đến chấn thương gãy xương đùi nghiêm trọng. "
            "Nhiều trang tin quốc tế như NewsBreak của Mỹ đã chia sẻ lại sự việc với sự ngạc nhiên lớn, bởi pickleball vốn được xem là môn thể thao nhẹ nhàng và ít va chạm. "
            "Các bác sĩ y học thể thao khuyến cáo người chơi cần khởi động kỹ, tránh phanh gấp hoặc đổi hướng đột ngột ở tư thế mất trụ để phòng ngừa chấn thương nặng."
        ),
        "source": "Dân Trí / Tuổi Trẻ / Lao Động / NewsBreak",
        "news_source": "DÂN TRÍ / NEWSBREAK",
        "credit": "Dân Trí",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_ddgs("pickleball court match action"), _ddgs("pickleball players indoor court")], "Dân Trí", "Tai nạn chấn thương trên sân pickleball tại Hải Phòng gây chú ý quốc tế"),
            _slot("sentence", 1, [_ddgs("pickleball match indoor court players"), _ddgs("pickleball rally net")], "Dân Trí", "Đoạn video sự cố nhận nhiều bình luận từ báo chí nước ngoài ngày 10 tháng 12"),
            _slot("sentence", 2, [_url(DT_PICK_INJ_1)], "Dân Trí", "Pha rướn người cứu bóng sát lưới dẫn đến chấn thương nặng"),
            _slot("sentence", 3, [_ddgs("pickleball paddle net ball court"), _ddgs("pickleball tournament court")], "Dân Trí", "Trang tin Mỹ bày tỏ kinh ngạc về mức độ chấn thương ở môn thể thao phong trào"),
            _slot("sentence", 4, [_ddgs("athlete knee stretching warm up court"), _ddgs("sports physiotherapy leg stretching")], "Dân Trí", "Chuyên gia khuyến cáo khởi động kỹ và hạn chế đổi hướng đột ngột khi mất trụ"),
        ],
    },

    # ═══════════════ MỤC 27: CÁC TIN THỂ THAO KHÁC (CÂU LIÊN KẾT GIỌNG NAM -> GIỌNG NỮ ĐỌC TIN) ═══════════════
    {
        "id": 27,
        "group": "CÁC TIN THỂ THAO KHÁC",
        "title": "Điểm nhanh các tin thể thao đáng chú ý khác",
        "title_voice_preset": "primary",
        "spoken_title": "Đó là 26 tin thể thao nổi bật nhất hôm nay. Tiếp theo đây, mời quý vị cùng điểm nhanh các tin thể thao bên lề đáng chú ý khác.",
        "summary": (
            "Ở các trận đáng chú ý khác tại lượt sáu Europa League, Bayer Leverkusen đè bẹp Besiktas 4-0, Benfica thắng OFI Crete 6-1, Celtic thắng Omonia 3-2, còn Crystal Palace hòa 2-2 kèm tuyên bố giữ chân Mateta của huấn luyện viên Thomas Frank. "
            "Tại Tây Ban Nha, trận đấu La Liga kéo dài tròn hai tháng giữa Rayo Vallecano và Athletic Bilbao, từ phút 24 ngày 10 tháng 10 đã khép lại với chiến thắng 5-0 cho Bilbao. "
            "Trên đường đua Formula 1, FIA thông qua động cơ V8 tăng áp trở lại từ năm 2030, còn Aston Martin bổ nhiệm Jonathan Wheatley làm Lãnh đội trưởng từ đầu năm 2027 để Adrian Newey tập trung kỹ thuật. "
            "Ở môn bóng bầu dục, cựu tuyển thủ All Blacks Akira Ioane bị câu lạc bộ Nhật Bản điều tra và gạch tên sau đoạn video ẩu đả đường phố tại Osaka. "
            "Tại làng quyền anh, nhà vô địch Olympic Imane Khelif tiết lộ từng suýt giải nghệ vì áp lực tranh cãi giới tính, trong khi huyền thoại Katie Taylor được BBC trao giải Thành tựu trọn đời năm 2026. "
            "Ở môn phi tiêu, nữ cơ thủ Fallon Sherrock gây sốt khi chia sẻ tài khoản từ 36 bảng nhảy vọt lên 501000 bảng sau chiến thắng trước Luke Littler trên Netflix. "
            "Về an ninh cricket quốc tế, tuyển Anh được cảnh báo đề cao cảnh giác sau vụ cướp đấu súng cách khách sạn tại Nam Phi 350 mét, còn cựu thủ quân Pakistan Mohammad Rizwan khiếu nại lên ICC việc bị thu điện thoại không lệnh ở London. "
            "Trước chung kết NBA Cup ngày 11 tháng 12, tiền vệ Keldon Johnson của San Antonio Spurs dính chấn thương rách cơ đùi và nghỉ vài tuần, trong lúc Sir Ben Ainslie tái xuất dẫn dắt đội thuyền buồm Anh dự America's Cup. "
            "Quay về Đại hội Thể thao toàn quốc 2026, ba gương mặt điền kinh Bùi Thị Ngân, Lê Thị Cẩm Tú và Ngần Ngọc Nghĩa vừa đồng loạt ghi dấu ấn với những kỷ lục mới. "
            "Trong khi đó, tổng trọng tài pickleball Phạm Duy Long vừa làm rõ vụ bóc dán lại tem vợt khiến đôi nữ Hải Phòng bị xử thua 0-2, còn lễ bế mạc 12 tháng 12 cháy sạch 1000 vé trong chưa đầy hai phút. "
            "Khép lại bản tin, tối nay 11 tháng 12, vòng 11 V-League rực lửa với trận đỉnh bảng Thép Xanh Nam Định gặp đội bất bại Sông Lam Nghệ An lúc 18 giờ, và derby Thủ đô Thể Công Viettel gặp Hà Nội FC lúc 19 giờ 15."
        ),
        "source": "UEFA / BBC Sport / The Guardian / Thanh Niên / Tuổi Trẻ / VnExpress",
        "news_source": "TỔNG HỢP QUỐC TẾ & VIỆT NAM",
        "credit": "UEFA / BBC Sport / Tuổi Trẻ / VnExpress",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(TT_BEMAC_1), _ddgs("sports stadium night lights")], "Tuổi Trẻ", "Tổng hợp các tin thể thao bên lề đáng chú ý khác"),
            _slot("sentence", 1, [_ddgs("Bayer Leverkusen Bundesliga action"), _ddgs("Jean-Philippe Mateta Crystal Palace")], "UEFA / BBC Sport", "Leverkusen thắng Besiktas 4-0, Benfica thắng 6-1 và Crystal Palace giữ chân Mateta"),
            _slot("sentence", 1, [_ddgs("Celtic FC Europa League celebration")], "UEFA / BBC Sport", "Celtic giành chiến thắng 3-2 trên sân của Omonia"),
            _slot("sentence", 2, [_url(VNE_RAYO_BIL_1), _url(VNE_RAYO_BIL_2)], "VnExpress / AFP", "Trận đấu Rayo Vallecano gặp Athletic Bilbao kéo dài tròn hai tháng"),
            _slot("sentence", 2, [_url(VNE_RAYO_BIL_2), _ddgs("Athletic Bilbao football celebration")], "VnExpress / AFP", "Bilbao giành chiến thắng 5-0 khi đá tiếp từ phút 24"),
            _slot("sentence", 3, [_ddgs("Formula 1 engine V8 car racing"), _ddgs("Jonathan Wheatley Aston Martin F1")], "BBC Sport / F1", "FIA duyệt động cơ V8 từ 2030 và Aston Martin bổ nhiệm Jonathan Wheatley"),
            _slot("sentence", 3, [_ddgs("Aston Martin Aramco Formula 1 car")], "Formula 1", "Adrian Newey tập trung toàn lực cho vai trò giám đốc kỹ thuật"),
            _slot("sentence", 4, [_ddgs("Akira Ioane All Blacks rugby"), _ddgs("rugby match Japan League One")], "BBC Sport", "Cựu tuyển thủ All Blacks Akira Ioane bị điều tra sau video ẩu đả tại Osaka"),
            _slot("sentence", 4, [_ddgs("Dotonbori Osaka night street")], "BBC Sport", "CLB Nhật Bản tạm gạch tên Akira Ioane để làm rõ vụ việc"),
            _slot("sentence", 5, [_ddgs("Imane Khelif Olympic boxing gold"), _ddgs("Katie Taylor boxing champion")], "BBC Sport", "Imane Khelif từng suýt giải nghệ còn Katie Taylor nhận giải Thành tựu trọn đời"),
            _slot("sentence", 5, [_ddgs("Katie Taylor Croke Park boxing")], "BBC Sport", "Huyền thoại quyền anh Ireland nhận vinh danh từ BBC"),
            _slot("sentence", 6, [_ddgs("Fallon Sherrock darts player"), _ddgs("PDC World Darts Championship stage")], "BBC Sport", "Fallon Sherrock kể chuyện tài khoản nhảy từ 36 bảng lên 501000 bảng"),
            _slot("sentence", 6, [_ddgs("Luke Littler darts match")], "BBC Sport", "Chiến thắng trước Luke Littler mang về khoản thưởng kỷ lục"),
            _slot("sentence", 7, [_ddgs("England cricket team match action"), _ddgs("Ben Stokes England cricket team")], "BBC Sport", "Tuyển cricket Anh cảnh giác tại Nam Phi và Mohammad Rizwan khiếu nại lên ICC"),
            _slot("sentence", 7, [_ddgs("Lord's cricket ground London")], "BBC Sport", "Cảnh sát Anh và ICC vào cuộc làm rõ vụ thu giữ điện thoại tại London"),
            _slot("sentence", 8, [_ddgs("Keldon Johnson San Antonio Spurs"), _ddgs("Ben Ainslie America's Cup sailing")], "ESPN / BBC Sport", "Keldon Johnson chấn thương trước chung kết NBA Cup và Sir Ben Ainslie tái xuất"),
            _slot("sentence", 8, [_ddgs("AC75 America's Cup racing yacht")], "BBC Sport", "Sir Ben Ainslie dẫn dắt chiến dịch America's Cup cuối cùng"),
            _slot("sentence", 9, [_ddgs("track and field women 800m race"), _ddgs("athletics sprint track stadium runner")], "Dân Trí / Lao Động", "Kỷ lục gia điền kinh Bùi Thị Ngân, Lê Thị Cẩm Tú và Ngần Ngọc Nghĩa"),
            _slot("sentence", 10, [_url(TT_PICK_LONG), _url(TT_PICK_CAND)], "Tuổi Trẻ", "Làm rõ vụ bóc dán lại tem vợt pickleball Hải Phòng và sức hút lễ bế mạc 1000 vé"),
            _slot("sentence", 11, [_ddgs("sân vận động Thiên Trường Nam Định"), _ddgs("Hà Nội FC Thể Công Viettel Hàng Đẫy")], "VOV / VPF", "Vòng 11 V-League tối 11 tháng 12 với hai cặp đấu đinh tại Thiên Trường và Hàng Đẫy"),
            _slot("sentence", 11, [_ddgs("Thép Xanh Nam Định V-League bóng đá")], "VPF", "Nam Định gặp SLNA và derby Thủ đô Thể Công Viettel đấu Hà Nội FC"),
        ],
    },
]
