# -*- coding: utf-8 -*-
"""
weekly_07_12_data.py — Dữ liệu kịch bản & kế hoạch hình ảnh Bản Tin Tổng Hợp Tuần Weekly-07.12.2026
Khung tuần chuẩn: 30/11–06/12/2026 (00:01 Thứ Hai 30/11 -> 23:59 Chủ Nhật 06/12), cập nhật 07/12/2026.
Tuân thủ quy chuẩn AGENTS.md:
  - Mở đầu (00): Coverflow 3D (ngày 07 lẻ, intro_mode='coverflow_3d') & Open-Loop Hook (Zero-Spoiler, post_pause_sec=0.75)
  - 25 bản tin chính độc lập (01–25): Thế giới & Tin nóng lên trước (01–15) -> Việt Nam & Khu vực theo sau (16–25)
  - Mục 26 (CÁC TIN THỂ THAO KHÁC): Câu liên kết ngắt nhịp đọc bằng giọng Nam (`title_voice_preset='primary'`,
    `spoken_title`), sau đó chuyển về giọng Nữ Ngọc Huyền (`voice_preset='secondary'`) đọc tin bên lề.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path
from typing import Any, Dict, List

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

ROOT = Path(__file__).resolve().parent.parent


def _local(rel_path: str) -> tuple[str, str]:
    return ("local", str(ROOT / "outputs" / rel_path))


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


# ── URL ảnh báo chí HD sạch mới (chiều-tối 06/12 -> sáng 07/12/2026) ──
VNE_MC_958 = "https://i1-thethao.vnecdn.net/2026/12/07/man-city-1796578958-5542-1796579146.webp?w=1020&h=0&q=100&dpr=1&fit=crop&s=tEW5uT3Y-olNmNyGs-8g0A"
GUA_MC_958 = "https://i.guim.co.uk/img/media/42f009f44c9c80e392a548618fac732a7b4d89b2/1061_818_2419_1935/master/2419.jpg?width=1200&dpr=1&s=none&crop=none"

DT_MU_YORO = "https://cdnphoto.dantri.com.vn/iVOx33iKrHMzsDxeHRLitB3uIgE=/thumb_w/1020/2026/12/06/epa13431108-leny-yoro-manchester-united-1127714307989510-1796535691885.jpg"
TN_MU_COV = "https://images2.thanhnien.vn/528068263637045248/2026/12/6/21a-online-1796566444157553351191.jpg"
GUA_MU_LIMIT = "https://i.guim.co.uk/img/media/d470547bbd0a45e333e4ac836c007dc4d1f23b80/2073_1145_3122_2498/master/3122.jpg?width=1200&dpr=1&s=none&crop=none"

SKY_ARS_GABRIEL = "https://e1.365dm.com/26/12/1920x1080/skysports-gabriel-arsenal-premier-league_7426470.jpg?20261206181357"
SKY_SPURS_KUDUS = "https://e2.365dm.com/26/12/1920x1080/skysports-goal-spurs_7426388.jpg?20261206171738"
VNE_ARS_SPURS = "https://i1-thethao.vnecdn.net/2026/12/07/tottenham-jpeg-1796581494-5613-1796582259.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=PTbOQYoP5flaeIwHVg689w"

GUA_SUN_NEW = "https://i.guim.co.uk/img/media/fd2d01125def98be32b087ed7ae4263eee43a757/398_0_2624_2099/master/2624.jpg?width=1200&dpr=1&s=none&crop=none"

VNE_REAL_BILBAO = "https://i1-thethao.vnecdn.net/2026/12/07/ap26340603709733-1796596077-1541-1796596085.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=LaSmgOH-U5dXb6fuSqvcjg"
DT_REAL_BILBAO = "https://cdnphoto.dantri.com.vn/GRfpO7CMQpZTamQI5K_Zl45N2lg=/thumb_w/1020/2026/12/07/real1-1796598070509.webp"

TN_U17_JAPAN = "https://images2.thanhnien.vn/528068263637045248/2026/12/6/japan-17965818087941545842621.jpg"
DT_U17_QF = "https://cdnphoto.dantri.com.vn/hxv9rLZnfLjp68ES1ZL2gkwBCTI=/thumb_w/1020/2026/12/06/u17nhat1fifa6-12-26-1796575625107.jpeg"

GUA_EURO_TUCHEL = "https://i.guim.co.uk/img/media/bb6157513c2d4eb37179f660bb6b69e7a106bbe8/506_0_4623_3700/master/4623.jpg?width=1200&dpr=1&s=none&crop=none"

GUA_F1_MAX = "https://i.guim.co.uk/img/media/610e090ee377569e5a937b6b7433ae7767f4a141/262_0_4680_3744/master/4680.jpg?width=1200&dpr=1&s=none&crop=none"
SKY_F1_MAX = "https://e0.365dm.com/26/12/1920x1080/skysports-max-verstappen-red-bull_7426331.jpg?20261206164025"
SKY_F1_HAM = "https://e2.365dm.com/26/12/1920x1080/skysports-f1-lewis-hamilton_7426397.jpg?20261206172220"

GUA_SWIM_DOUGLASS = "https://i.guim.co.uk/img/media/6b52dbd0bed1af27dc832ead80ecba05a3c3bdae/692_162_3762_3010/master/3762.jpg?width=1200&dpr=1&s=none&crop=none"
GUA_SWIM_MCEVOY = "https://i.guim.co.uk/img/media/7265c146eb250087ab7aa230bb60360eca650e50/55_0_4246_3397/master/4246.jpg?width=1200&dpr=1&s=none&crop=none"

SKY_TRUMP_FINAL = "https://e2.365dm.com/26/12/1920x1080/skysports-judd-trump-uk-championship_7426668.jpg?20261206224709"
GUA_TRUMP_FINAL = "https://i.guim.co.uk/img/media/7bdab821ad4800799e88df2ee4fb0cafc23ed647/338_0_3126_2501/master/3126.jpg?width=1200&dpr=1&s=none&crop=none"

GUA_CHESS_10 = "https://i.guim.co.uk/img/media/10f0164011f2f0da84bf9531f6f7259f62b97393/486_0_4490_3592/master/4490.jpg?width=1200&dpr=1&s=none&crop=none"

GUA_BENAVIDEZ = "https://i.guim.co.uk/img/media/5ccb5a915c64b56e24dcfcf4bc39ec61917784c0/250_0_2500_2000/master/2500.jpg?width=1200&dpr=1&s=none&crop=none"
SKY_GOLF_SCHEFFLER = "https://e0.365dm.com/26/12/1920x1080/skysports-scottie-sheffler_7426669.jpg?20261206224858"
SKY_GOLF_WOODS = "https://e1.365dm.com/26/12/1920x1080/skysports-tiger-woods-hero-world-challenge_7426647.jpg?20261206215630"

# VN mới 06/12 -> 07/12
TN_CAHN_QH = "https://images2.thanhnien.vn/528068263637045248/2026/12/6/20a-online-179656879869795571505.jpg"
DT_CAHN_NB = "https://cdnphoto.dantri.com.vn/F3k9_Jisdd0GNkEs4TIDB8BoQqU=/thumb_w/1020/2026/12/06/94237454427088209228740915267825932348543352n-1796569258204.jpg"
TN_HN_HP = "https://images2.thanhnien.vn/528068263637045248/2026/12/6/hanoi-1-179656416207087633924.jpg"
VNE_HN_TOURNAIRE = "https://i1-thethao.vnecdn.net/2026/12/06/1796566127543c317c4c54cdd39905-2483-6537-1796570079.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=voTjdXiq-wRhHdLQxoLymw"
TT_VAN_TRUONG = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/6/base64-17965721364511199094988.jpeg"

DT_U17_AFC = "https://cdnphoto.dantri.com.vn/jWEmdgTN3UJ8hS_U3dsQoNOVm-0=/thumb_w/1020/2026/12/06/92192128623367284538157605075562656715891165n-17954526717951599403635-2-1796531912570.jpg"
DT_WC_HOST = "https://cdnphoto.dantri.com.vn/r0-miGEiaaqWLGfOG5hex-RAg1I=/thumb_w/1020/2026/12/06/images-18-1796558335559.jpg"
TN_MALAYSIA = "https://images2.thanhnien.vn/528068263637045248/2025/9/28/cau-thu-nhap-tich-malaysia-175902627647888701573.jpg"

TT_BXH_0612 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/6/bang-xep-hang-huy-chuong-2026-1-17965685940971298761169.png"
DT_QUANDOI_U21 = "https://cdnphoto.dantri.com.vn/hbQpNfWp9y8KY0388uNeaosLGjo=/thumb_w/1020/2026/12/07/doi-quan-doi-vo-dich-noi-dung-bong-da-nam-dai-hoi-the-thao-toan-quoc-1-edited-1796600055647.jpg"
TN_QUANDOI_DUCDUY = "https://images2.thanhnien.vn/528068263637045248/2026/12/6/quan-doi-ck-bd-nam-quan-doi-vs-cand-thanh-tuan-17965569445731718587478.jpg"

TN_PICKLE_PHUC = "https://images2.thanhnien.vn/528068263637045248/2026/12/6/9331221691221173163275236947893920294372518666n-1796540086095324330157.jpg"
TT_BASKET_3X3 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/6/anh-chup-man-hinh-2026-12-06-210404-1796565962776524424084.png"
DT_VOLLEY_HCM = "https://cdnphoto.dantri.com.vn/LbDtfh1Vs_PGvqpwr_rpHCEb5vw=/thumb_w/1020/2026/12/06/bongchuyennu1hvf6-12-26-1796573606790.jpeg"

VNE_PHAM_VAN_MACH = "https://i1-thethao.vnecdn.net/2026/12/06/pha-m-va-n-ma-ch-1796541904-1946-1796542788.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=x1KudJBH-7IydxZh2nIpOA"
DT_PHAM_VAN_MACH = "https://cdnphoto.dantri.com.vn/uPJYwQ-uQ9KGbUkOUc7QXheF-MU=/thumb_w/1020/2026/12/06/93244906217975591346351276547825668995603849n1-1796549623763.jpeg"
TN_MARATHON_HCM = "https://images2.thanhnien.vn/528068263637045248/2026/12/6/hang-nhat-nam-chung-cuoc-cu-ly-marathon-bekele-zebene-alemayehu-17965493857401012124396.jpg"
TT_MARATHON_HCM = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/6/giai-chay-marathon-techcombank-2-17965703469201391993430.jpg"

VNE_THOM_HAYE = "https://i1-thethao.vnecdn.net/2026/12/06/Thom-Haye-1796567385-1678-1796568260.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=o9kKst01Iuk4WdETs9Ic7Q"
TT_LAI_LY_HUYNH = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/7/lai-ly-huynh-edit-17966042381131767561908.jpg"


# ── PHẦN MỞ ĐẦU (INTRO ID 00 — Coverflow 3D & Open-Loop Hook, không lộ tỷ số) ──
INTRO_DATA: Dict[str, Any] = {
    "id": 0,
    "art_id": "art_00",
    "group": "MỞ ĐẦU BẢN TIN TUẦN",
    "title": "Thể thao tuần qua 30/11–06/12",
    "intro_mode": "coverflow_3d",
    "open_loop": True,
    "hide_title": True,
    "post_pause_sec": 0.75,
    "summary": (
        "Bảy ngày vừa qua chứng kiến hàng loạt biến động rung chuyển sân cỏ châu Âu, từ hồ sơ dài gần một nghìn trang phanh phui một đại gia nước Anh, "
        "tới làn sóng biểu tình suýt chặn đứng trận cầu tại Old Trafford. "
        "Cùng lúc đó, đường đua Công thức 1 khép lại bằng màn vượt mặt ở vòng áp chót, còn Madrid bùng nổ một trận cầu điên rồ chưa từng có. "
        "Ở đấu trường quốc nội, cục diện V-League lẫn bảng tổng sắp Đại hội Thể thao toàn quốc cũng xoay chiều chóng mặt. "
        "Ngay sau đây, mời quý vị cùng theo dõi toàn cảnh 25 tin thể thao nổi bật nhất tuần qua."
    ),
    "voice_segments": [
        {
            "voice_preset": "primary",
            "text": "Bảy ngày vừa qua chứng kiến hàng loạt biến động rung chuyển sân cỏ châu Âu, từ hồ sơ dài gần một nghìn trang phanh phui một đại gia nước Anh, tới làn sóng biểu tình suýt chặn đứng trận cầu tại Old Trafford.",
        },
        {
            "voice_preset": "secondary",
            "text": "Cùng lúc đó, đường đua Công thức 1 khép lại bằng màn vượt mặt ở vòng áp chót, còn Madrid bùng nổ một trận cầu điên rồ chưa từng có.",
        },
        {
            "voice_preset": "primary",
            "text": "Ở đấu trường quốc nội, cục diện V-League lẫn bảng tổng sắp Đại hội Thể thao toàn quốc cũng xoay chiều chóng mặt.",
        },
        {
            "voice_preset": "secondary",
            "is_bridge": True,
            "text": "Ngay sau đây, mời quý vị cùng theo dõi toàn cảnh 25 tin thể thao nổi bật nhất tuần qua.",
        },
    ],
    "source": "BBC Sport / The Guardian / Sky Sports / Thanh Niên / Tuổi Trẻ / VnExpress",
    "news_source": "ĐIỂM ĐỌC THỂ THAO",
    "credit": "Reuters / AP / Tuổi Trẻ",
    "voice_preset": "mixed",
    "stat_badges": {
        "1": {"label": "NGOẠI HẠNG ANH", "value": "BIẾN ĐỘNG DỮ DỘI"},
        "2": {"label": "THỂ THAO THẾ GIỚI", "value": "HẠ MÀN KỊCH TÍNH"},
        "3": {"label": "V-LEAGUE & ĐẠI HỘI", "value": "ĐẢO CHIỀU BẢNG VÀNG"},
        "4": {"label": "TUẦN 30.11–06.12", "value": "ĐIỂM ĐỌC THỂ THAO"},
    },
    "slots": [
        _slot("sentence", 1, [_url(VNE_MC_958), _local("06.12.2026/images/Tin_01_1.jpg")], "Reuters / AP", "Hồ sơ 958 trang Man City và làn sóng biểu tình Old Trafford"),
        _slot("sentence", 2, [_url(SKY_F1_MAX), _url(VNE_REAL_BILBAO)], "Sky Sports / AP", "Chặng hạ màn F1 Abu Dhabi và biến động bóng đá Tây Ban Nha"),
        _slot("sentence", 3, [_url(DT_CAHN_NB), _url(DT_QUANDOI_U21)], "Ninh Bình FC / Thể Công Viettel FC", "V-League vòng 10 và Đại hội Thể thao toàn quốc 2026"),
        _slot("sentence", 4, [_url(VNE_PHAM_VAN_MACH), _url(SKY_TRUMP_FINAL)], "WBPF / Sky Sports", "Toàn cảnh 25 tin thể thao nổi bật tuần 30/11–06/12"),
    ],
}


# ── 25 BẢN TIN CHÍNH ĐỘC LẬP + MỤC 26 CÁC TIN THỂ THAO KHÁC ──
NEWS_SPECS: List[Dict[str, Any]] = [
    # ═══════════════ CỤM 1: THẾ GIỚI & TIN NÓNG LÊN TRƯỚC (01–15) ═══════════════
    {
        "id": 1,
        "group": "NGOẠI HẠNG ANH",
        "title": "Hồ sơ 958 trang vụ Man City: Kết luận 114 vi phạm, kế hoạch 920 triệu bảng & nguy cơ trừ tới 60 điểm",
        "summary": (
            "Bóng đá Anh vừa rúng động sau khi Ngoại hạng Anh công bố toàn văn phán quyết độc lập dài 958 trang, về vụ 115 cáo buộc tài chính nhắm vào Manchester City. "
            "Tài liệu phanh phui kế hoạch tài trợ ngụy trang trị giá khoảng 920 triệu bảng từ giai đoạn 2009 đến 2018, bao gồm hơn 830 triệu bảng doanh thu thổi phồng và các khoản chi ẩn. "
            "Ủy ban độc lập kết luận đội chủ sân Etihad vi phạm 114 trên 115 cáo buộc, đồng thời cáo buộc một số lãnh đạo cấp cao thiếu trung thực với điều tra viên. "
            "Trước đó, thông tin rò rỉ cho biết nếu kháng cáo bất thành vào năm 2027, nhà cựu vô địch có thể đối diện án trừ từ 40 đến 60 điểm, dù Manchester City vẫn kiên quyết bác bỏ."
        ),
        "source": "BBC Sport / The Guardian / VnExpress",
        "news_source": "BBC SPORT / THE GUARDIAN",
        "credit": "Reuters / Getty Images",
        "voice_preset": "primary",
        "sentence_charts": {
            "2": {
                "kind": "hud_kpi_card",
                "badge": "HỒ SƠ ĐỘC LẬP 958 TRANG",
                "big_value": "114 / 115",
                "label": "Số cáo buộc tài chính bị kết luận vi phạm kèm kế hoạch tài trợ ngụy trang ~920 triệu bảng",
                "sub": "Man City đã kháng cáo, dự kiến phán quyết cuối cùng vào năm 2027",
                "exit_fx": "slide_left_blur",
            },
        },
        "slots": [
            _slot("title", 0, [_url(VNE_MC_958), _url(GUA_MC_958)], "Reuters / PA", "Toàn văn hồ sơ 958 trang về vụ 115 cáo buộc của Man City"),
            _slot("sentence", 1, [_url(GUA_MC_958), _local("05.12.2026/images/Tin_01_1.jpg")], "PA / Reuters", "Ngoại hạng Anh công bố tài liệu phán quyết độc lập"),
            _slot("sentence", 2, [_local("05.12.2026/images/Tin_01_2.jpg"), _local("05.12.2026/images/Tin_01_3.jpg")], "Getty Images", "Kế hoạch tài trợ ngụy trang trị giá gần 920 triệu bảng"),
            _slot("sentence", 3, [_local("05.12.2026/images/Tin_01_4.jpg"), _url(VNE_MC_958)], "Reuters", "Các lãnh đạo cấp cao bị kết luận trong hồ sơ"),
            _slot("sentence", 4, [_local("05.12.2026/images/Tin_01_3.jpg"), _local("05.12.2026/images/Tin_01_1.jpg")], "Getty Images / Reuters", "Nguy cơ án phạt trừ điểm nặng nếu kháng cáo thất bại"),
        ],
    },
    {
        "id": 2,
        "group": "NGOẠI HẠNG ANH",
        "title": "Tuần lễ bão tố của Man Utd: Kỷ lục tệ 105 năm, CĐV chặn xe 95 phút & chiến thắng trả giá đắt trước Coventry",
        "summary": (
            "Manchester United trải qua bảy ngày hỗn loạn bậc nhất lịch sử cận đại, khởi đầu bằng trận thua Newcastle 1-2 khiến Mauricio Pochettino lập kỷ lục khởi đầu tệ nhất 105 năm. "
            "Giữa tuần, câu lạc bộ sa thải giám đốc bóng đá Jason Wilcox, xuất hiện căng thẳng với đội trưởng Bruno Fernandes và bị siêu máy tính Opta cảnh báo 39,42 phần trăm nguy cơ rớt hạng. "
            "Đỉnh điểm cuối tuần, hơn 100 cổ động viên vây chặn xe buýt tại Carrington khiến trận gặp Coventry City hoãn tới 95 phút, trước khi Quỷ đỏ thắng 3-1 nhờ cú đúp của Matheus Cunha và bàn thắng lịch sử từ Bruno. "
            "Tuy nhiên, HLV Pochettino đã chỉ trích ban tổ chức vì đội chỉ có 21 phút khởi động gấp gáp, dẫn tới việc trung vệ trẻ Leny Yoro chấn thương ngay phút thứ tư còn Luke Shaw và Maguire cùng gặp vấn đề."
        ),
        "source": "BBC Sport / Sky Sports / Dân Trí / Thanh Niên",
        "news_source": "BBC SPORT / SKY SPORTS",
        "credit": "AP / Reuters / Getty Images",
        "voice_preset": "secondary",
        "sentence_charts": {
            "4": {
                "kind": "editorial_quote",
                "kicker": "PHẢN ỨNG GAY GẮT SAU TRẬN THẮNG COVENTRY",
                "title": "HLV Mauricio Pochettino chỉ trích lịch thi đấu gấp gáp",
                "quote": "Toàn đội chỉ có vỏn vẹn 21 phút khởi động sau hơn ba tiếng bị giữ trên xe buýt. Ép trận đấu diễn ra vội vàng khiến cầu thủ phải trả giá bằng chấn thương.",
                "author": "Mauricio Pochettino",
                "role": "HLV trưởng Manchester United",
                "source_tag": "TUỔI TRẺ / M.E.N",
                "is_portrait": False,
            },
        },
        "slots": [
            _slot("title", 0, [_local("06.12.2026/images/Tin_01_1.jpg"), _url(DT_MU_YORO)], "AP / Getty Images", "CĐV chặn xe buýt và biến động dồn dập ở Man Utd"),
            _slot("sentence", 1, [_local("03.12.2026/images/Tin_11_1.jpg"), _local("02.12.2026/images/Tin_12_1.jpg")], "Getty Images", "Kỷ lục khởi đầu tệ 105 năm và biến cố sa thải Jason Wilcox"),
            _slot("sentence", 2, [_local("04.12.2026/images/Tin_03_2.jpg"), _url(GUA_MU_LIMIT)], "The Guardian / VnExpress", "Căng thẳng nội bộ và nỗi lo rớt hạng bủa vây Old Trafford"),
            _slot("sentence", 3, [_url(TN_MU_COV), _local("06.12.2026/images/Tin_03_1.jpg")], "Reuters / AFP", "Man Utd thắng Coventry 3-1 trong ngày Bruno đạt mốc 76 bàn và 76 kiến tạo"),
            _slot("sentence", 4, [_url(DT_MU_YORO), _local("06.12.2026/images/Tin_02_4.jpg")], "Getty Images / AP", "Leny Yoro chấn thương ngay phút thứ 4 sau 21 phút khởi động"),
        ],
    },
    {
        "id": 3,
        "group": "NGOẠI HẠNG ANH",
        "title": "Arsenal hòa 4 trận liên tiếp nhưng vẫn dẫn đầu bảng, Man City tự bắn chân trước Brentford",
        "summary": (
            "Cuộc đua vô địch Ngoại hạng Anh tuần qua chững lại một cách kỳ lạ, khi hai đội dẫn đầu đều liên tiếp đánh rơi chiến thắng ở những thời khắc quyết định. "
            "Sau trận hòa Brentford 1-1 ở phút 88 hồi giữa tuần, Arsenal tiếp tục chia điểm 1-1 trước Tottenham tại derby Bắc London tối 6 tháng 12, dù Gabriel Magalhães đánh đầu gỡ hòa ở phút 74 sau siêu phẩm của Kudus. "
            "Đây đã là trận hòa thứ tư liên tiếp của Pháo thủ tại giải quốc nội, nhưng thầy trò Mikel Arteta vẫn giữ vững ngôi đầu nhờ đối thủ bám đuổi tự vấp ngã. "
            "Tối thứ Bảy, Manchester City dẫn trước nhờ phạt đền của Erling Haaland nhưng lại bị Brentford cầm hòa 1-1 ở phút 88, sau sai lầm phối hợp giữa Marc Guéhi và Rúben Dias ngay giữa lúc đội bóng vẫn đòi công khai băng VAR trận gặp Arsenal."
        ),
        "source": "Sky Sports / BBC Sport / VnExpress / Tuổi Trẻ",
        "news_source": "SKY SPORTS / BBC SPORT",
        "credit": "Sky Sports / AP / Reuters",
        "voice_preset": "primary",
        "sentence_charts": {
            "2": {
                "kind": "match_scoreboard",
                "league": "NGOẠI HẠNG ANH • DERBY BẮC LONDON",
                "home_name": "TOTTENHAM",
                "away_name": "ARSENAL",
                "home_score": 1,
                "away_score": 1,
                "home_sub": "Kudus (37')",
                "away_sub": "Gabriel (74')",
                "status": "HÒA THỨ 4 LIÊN TIẾP",
                "exit_fx": "collapse_down",
            },
        },
        "slots": [
            _slot("title", 0, [_url(SKY_ARS_GABRIEL), _local("06.12.2026/images/Tin_05_1.jpg")], "Sky Sports", "Gabriel cứu Arsenal ở derby và Man City đánh rơi chiến thắng"),
            _slot("sentence", 1, [_local("03.12.2026/images/Tin_14_1.jpg"), _url(VNE_ARS_SPURS)], "Reuters / AP", "Arsenal và Man City cùng chững lại trong cuộc đua vô địch"),
            _slot("sentence", 2, [_url(SKY_SPURS_KUDUS), _url(SKY_ARS_GABRIEL)], "Sky Sports", "Kudus mở tỷ số trước khi Gabriel gỡ hòa cho Arsenal"),
            _slot("sentence", 3, [_url(VNE_ARS_SPURS), _local("04.12.2026/images/Tin_06_1.jpg")], "AP / Reuters", "Bốn trận hòa liền vẫn chưa khiến Arsenal mất ngôi đầu"),
            _slot("sentence", 4, [_local("06.12.2026/images/Tin_05_2.jpg"), _local("05.12.2026/images/Tin_02_1.jpg")], "Sky Sports / PA", "Man City hòa Brentford phút 88 giữa bão tranh cãi VAR"),
        ],
    },
    {
        "id": 4,
        "group": "NGOẠI HẠNG ANH",
        "title": "Chelsea thắng Liverpool 3-0 sau 21 năm giải cứu Xabi Alonso, Sunderland hạ Newcastle ở derby Tyne-Wear",
        "summary": (
            "Chỉ trong ít ngày đầu tháng 12, huấn luyện viên Xabi Alonso đã xoay chuyển ngoạn mục chiếc ghế lung lay tại Chelsea bằng hai chiến thắng giàu cảm xúc. "
            "Sau màn lội ngược dòng hạ Crystal Palace 2-1 ở phút bù giờ giữa tuần, The Blues đè bẹp Liverpool 3-0 tại Stamford Bridge tối 5 tháng 12 nhờ bàn mở tỷ số của Caicedo, thẻ đỏ của Barcola cùng hai bàn muộn từ Emegha và Estêvão. "
            "Ở nhóm bám đuổi, Aston Villa tạo nên màn rượt đuổi không tưởng từ thế thua 0-3 để gỡ hòa Crystal Palace 3-3 vào phút 90 cộng 5, trong khi mạch 12 trận bất bại của Bournemouth chấm dứt sau thất bại 0-2 trước Hull City. "
            "Khép lại ngày Chủ Nhật 6 tháng 12, Sunderland giành thắng lợi lịch sử 1-0 ngay trên sân kình địch Newcastle nhờ phạt đền của Trai Hume sau thẻ đỏ của Amar Dedic, còn Everton hòa Fulham 2-2."
        ),
        "source": "The Guardian / BBC Sport / VnExpress",
        "news_source": "THE GUARDIAN / BBC SPORT",
        "credit": "Reuters / The Guardian / Getty Images",
        "voice_preset": "secondary",
        "sentence_charts": {
            "2": {
                "kind": "match_scoreboard",
                "league": "NGOẠI HẠNG ANH • VÒNG 14",
                "home_name": "CHELSEA",
                "away_name": "LIVERPOOL",
                "home_score": 3,
                "away_score": 0,
                "home_sub": "Caicedo 17', Emegha, Estêvão",
                "away_sub": "Barcola thẻ đỏ",
                "status": "SAU 21 NĂM CHỜ ĐỢI",
                "exit_fx": "clip_wipe_left",
            },
        },
        "slots": [
            _slot("title", 0, [_local("06.12.2026/images/Tin_04_1.jpg"), _url(GUA_SUN_NEW)], "Reuters / The Guardian", "Chelsea hạ Liverpool 3-0 và Sunderland thắng derby Tyne-Wear"),
            _slot("sentence", 1, [_local("03.12.2026/images/Tin_12_1.jpg"), _local("06.12.2026/images/Tin_04_2.jpg")], "Reuters", "Xabi Alonso xoay chuyển áp lực tại Stamford Bridge"),
            _slot("sentence", 2, [_local("06.12.2026/images/Tin_04_3.jpg"), _local("06.12.2026/images/Tin_04_4.jpg")], "Reuters / Getty Images", "Caicedo mở tỷ số và Barcola nhận thẻ đỏ trong trận thua 0-3"),
            _slot("sentence", 3, [_local("06.12.2026/images/Tin_06_1.jpg"), _local("06.12.2026/images/Tin_06_4.jpg")], "Sky Sports / Reuters", "Aston Villa ngược dòng 3-3 trước Crystal Palace"),
            _slot("sentence", 4, [_url(GUA_SUN_NEW), _ddgs("Everton Fulham Goodison Park December 2026")], "The Guardian / Getty Images", "Sunderland hạ Newcastle 1-0 ngay tại St James' Park"),
        ],
    },
    {
        "id": 5,
        "group": "LA LIGA",
        "title": "Real Madrid hòa thất vọng Athletic Club, bị Barcelona bỏ xa 8 điểm dù mất Lamine Yamal",
        "summary": (
            "Cuộc đua vô địch La Liga tiếp tục nghiêng mạnh về phía Barcelona, sau tuần thi đấu đầy sóng gió cho kình địch Real Madrid cả trong lẫn ngoài sân cỏ. "
            "Dù tổn thất nặng khi thần đồng Lamine Yamal chấn thương gân kheo nghỉ hết năm 2026, Barcelona vẫn đánh bại Atlético Madrid 2-1, rồi thắng đậm Celta Vigo 4-1 trong ngày Raphinha cán mốc 100 bàn cho câu lạc bộ. "
            "Ở chiều ngược lại, Real Madrid vừa chịu thiệt hại khi bị nền tảng phát sóng tại Trung Quốc cắt sóng sau phát ngôn của Mbappé, lại vừa sẩy chân tối 6 tháng 12 trên sân San Mamés. "
            "Tấm thẻ đỏ của Aurélien Tchouaméni ở phút 33 khiến thầy trò José Mourinho vất vả mới có trận hòa 1-1 trước Athletic Club, nhờ bàn gỡ của Dean Huijsen, qua đó bị Barcelona bỏ xa tới tám điểm."
        ),
        "source": "ESPN / VnExpress / Dân Trí / La Liga",
        "news_source": "ESPN / DÂN TRÍ",
        "credit": "AP / Reuters / AFP",
        "voice_preset": "primary",
        "sentence_charts": {
            "4": {
                "kind": "stat_bars",
                "title": "CỤC DIỆN CUỘC ĐUA LA LIGA SAU NGÀY 06/12",
                "subtitle": "Barcelona nới rộng cách biệt lên 8 điểm trước đại kình địch",
                "unit": "điểm",
                "items": [
                    {"label": "Barcelona (thắng Atlético & Celta Vigo)", "value": 8, "display": "+8 điểm dẫn đầu", "color": "#00E5FF"},
                    {"label": "Real Madrid (hòa Athletic Club 1-1)", "value": 4, "display": "Kém 8 điểm", "color": "#F59E0B"},
                ],
                "exit_fx": "fold_vertical",
            },
        },
        "slots": [
            _slot("title", 0, [_url(VNE_REAL_BILBAO), _local("06.12.2026/images/Tin_07_1.jpg")], "AP / AFP", "Real Madrid hòa Athletic Club, Barca bứt xa 8 điểm"),
            _slot("sentence", 1, [_local("04.12.2026/images/Tin_04_1.jpg"), _local("03.12.2026/images/Tin_17_1.jpg")], "Getty Images", "Barcelona mất Lamine Yamal đến hết năm 2026"),
            _slot("sentence", 2, [_local("06.12.2026/images/Tin_07_4.jpg"), _local("06.12.2026/images/Tin_07_3.jpg")], "AFP / Reuters", "Raphinha cán mốc 100 bàn trong chiến thắng 4-1 trước Celta Vigo"),
            _slot("sentence", 3, [_local("04.12.2026/images/Tin_09_1.jpg"), _url(DT_REAL_BILBAO)], "Getty Images / Reuters", "Real Madrid bị cắt sóng tại Trung Quốc và gặp khó trước Bilbao"),
            _slot("sentence", 4, [_url(VNE_REAL_BILBAO), _url(DT_REAL_BILBAO)], "AP / Reuters", "Tchouaméni nhận thẻ đỏ khiến Real mất điểm tại San Mamés"),
        ],
    },
    {
        "id": 6,
        "group": "LA LIGA",
        "title": "Trận cầu điên rồ 11 bàn thắng tại Madrid: Real Betis hạ Atlético Madrid 6-5 ở phút bù giờ thứ chín",
        "summary": (
            "Sân vận động Riyadh Air Metropolitano tối 6 tháng 12 vừa chứng kiến một màn rượt đuổi điên rồ nhất lịch sử La Liga, với tổng cộng 11 bàn thắng được ghi. "
            "Atlético Madrid khởi đầu thuận lợi và dẫn trước 2-0 sau các pha lập công của Marc Pubill và Giuliano Simeone, nhưng bất ngờ để Real Betis ghi liền bốn bàn trong vòng 16 phút để dẫn ngược 4-2. "
            "Kịch tính bùng nổ ở nửa cuối hiệp hai khi Álex Baena, Jonathan David và Alejandro Grimaldo giúp đội chủ nhà lấy lại lợi thế dẫn 5-4 ở phút 81. "
            "Thế nhưng bản lĩnh của đội khách đã lên tiếng đúng lúc, khi Troy Parrott gỡ hòa 5-5 ở phút 86, trước khi Abde Ezzalzouli hoàn tất cú đúp ở phút 90 cộng 9 mang về thắng lợi 6-5 không tưởng cho Real Betis."
        ),
        "source": "The Guardian / La Liga / ESPN",
        "news_source": "THE GUARDIAN / ESPN",
        "credit": "Getty Images / AFP",
        "voice_preset": "secondary",
        "sentence_charts": {
            "4": {
                "kind": "match_scoreboard",
                "league": "LA LIGA • ĐẠI TIỆC 11 BÀN THẮNG",
                "home_name": "ATLÉTICO MADRID",
                "away_name": "REAL BETIS",
                "home_score": 5,
                "away_score": 6,
                "home_sub": "Pubill, Simeone, Baena, David, Grimaldo",
                "away_sub": "Isco, Abde (46', 90+9'), Cucho, Deossa, Parrott",
                "status": "ẤN ĐỊNH PHÚT 90+9",
                "exit_fx": "zoom_dissolve",
            },
        },
        "slots": [
            _slot("title", 0, [_ddgs("Isco Real Betis La Liga"), _local("03.12.2026/images/Tin_17_3.jpg")], "AFP / UEFA", "Trận cầu 11 bàn thắng giữa Atlético Madrid và Real Betis"),
            _slot("sentence", 1, [_ddgs("Atletico Madrid Metropolitano stadium La Liga"), _ddgs("Giuliano Simeone Atletico Madrid")], "Getty Images", "Sân Metropolitano chứng kiến 11 bàn thắng nghẹt thở"),
            _slot("sentence", 2, [_ddgs("Isco Real Betis La Liga"), _ddgs("Cucho Hernandez Real Betis")], "AFP / Getty Images", "Isco và Cucho mở màn cơn mưa bàn thắng của Betis"),
            _slot("sentence", 3, [_local("03.12.2026/images/Tin_17_3.jpg"), _ddgs("Alex Baena Atletico Madrid")], "UEFA / Getty Images", "Atlético vùng lên dẫn lại 5-4 ở phút 81"),
            _slot("sentence", 4, [_ddgs("Alejandro Grimaldo Atletico Madrid"), _ddgs("Atletico Madrid Metropolitano stadium La Liga")], "Getty Images", "Betis ghi hai bàn cuối trận để thắng 6-5 ở phút 90+9"),
        ],
    },
    {
        "id": 7,
        "group": "SERIE A & BUNDESLIGA",
        "title": "Inter Milan thoát thua Frosinone 4-4, Napoli gục ngã; Dortmund đòi ngôi đầu từ Bayern Munich",
        "summary": (
            "Các giải vô địch quốc gia hàng đầu nước Ý và Đức tuần qua mang đến hàng loạt biến cố khó tin ở nhóm đầu bảng xếp hạng. "
            "Tại Serie A, Inter Milan thoát hiểm ngoạn mục khi bị Frosinone dẫn 4-1 sau hiệp một, nhưng ghi liền ba bàn nhờ cú đúp của Pio Esposito để giành trận hòa 4-4. "
            "Cùng vòng đấu, Napoli thua sốc Lecce 0-1 còn AS Roma đứt mạch bất bại trước Bologna, trong khi Juventus kịp thắng đậm Udinese 4-0 tối 6 tháng 12 và AC Milan hạ Parma 1-0 nhờ bàn thắng phút 83 của Jashari. "
            "Chuyển sang Bundesliga, Patrik Schick lập hat-trick chỉ trong 12 phút cuối đưa Leverkusen thắng Gladbach 3-1, còn Borussia Dortmund đánh bại đại kình địch Schalke 1-0 ở derby vùng Ruhr để tạm vượt mặt Bayern Munich lên ngôi đầu."
        ),
        "source": "The Guardian / beIN SPORTS / Football Italia",
        "news_source": "THE GUARDIAN / BEIN SPORTS",
        "credit": "Reuters / EPA / Getty Images",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_local("06.12.2026/images/Tin_08_1.jpg"), _local("06.12.2026/images/Tin_10_1.jpg")], "Reuters / EPA", "Inter hòa điên rồ 4-4 và Leverkusen thắng ngược cuối trận"),
            _slot("sentence", 1, [_local("05.12.2026/images/Tin_07_1.jpg"), _local("06.12.2026/images/Tin_09_1.jpg")], "EPA / Getty Images", "Roma đứt mạch bất bại và Napoli thua sốc trên sân nhà"),
            _slot("sentence", 2, [_local("06.12.2026/images/Tin_08_4.jpg"), _local("06.12.2026/images/Tin_09_3.jpg")], "Reuters / Getty Images", "Esposito cứu Inter Milan tại Frosinone, McTominay hỏng phạt đền"),
            _slot("sentence", 3, [_local("04.12.2026/images/Tin_08_1.jpg"), _ddgs("AC Milan San Siro Serie A 2026")], "Getty Images", "Juventus thắng Udinese 4-0 và AC Milan vượt qua Parma 1-0"),
            _slot("sentence", 4, [_local("06.12.2026/images/Tin_10_4.jpg"), _ddgs("Serhou Guirassy Borussia Dortmund celebration")], "EPA / Getty Images", "Schick lập hat-trick trong 12 phút, Dortmund thắng Schalke 1-0"),
        ],
    },
    {
        "id": 8,
        "group": "U17 WORLD CUP 2026",
        "title": "Xác định 4 cặp tứ kết rực lửa tại Qatar: Nhật Bản đối đầu Pháp, Ý đại chiến Brazil",
        "summary": (
            "Vòng chung kết FIFA U17 World Cup 2026 trên đất Qatar vừa khép lại vòng 16 đội đầy kịch tính, qua đó xác định tám cái tên xuất sắc nhất tiến vào tứ kết ngày 7 tháng 12. "
            "Bóng đá châu Á đặt trọn niềm tin vào lá cờ đầu U17 Nhật Bản, đội bóng vừa đánh bại Hàn Quốc 3-0 rồi phục thù Colombia 2-1 để giành quyền thách thức đối thủ sừng sỏ U17 Pháp. "
            "Ở ba cặp đấu còn lại, người hâm mộ sẽ chứng kiến những màn thư hùng kinh điển giữa U17 Ý gặp U17 Brazil và U17 Tây Ban Nha chạm trán U17 Argentina. "
            "Trong khi đó, đại diện từng chung bảng với Việt Nam là U17 Mali vẫn duy trì mạch toàn thắng năm trận từ đầu giải, sẵn sàng bước vào trận nội chiến châu Phi gặp U17 Senegal."
        ),
        "source": "FIFA / Thanh Niên / Dân Trí",
        "news_source": "FIFA / THANH NIÊN",
        "credit": "FIFA / Getty Images",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(TN_U17_JAPAN), _local("05.12.2026/images/Tin_04_1.jpg")], "FIFA", "Đủ 4 cặp tứ kết U17 World Cup 2026 tại Qatar"),
            _slot("sentence", 1, [_local("05.12.2026/images/Tin_04_2.jpg"), _url(DT_U17_QF)], "FIFA", "Tám đại diện ưu tú tranh vé bán kết ngày 7 tháng 12"),
            _slot("sentence", 2, [_url(TN_U17_JAPAN), _local("05.12.2026/images/Tin_04_3.jpg")], "FIFA / Getty Images", "U17 Nhật Bản giữ cờ cho châu Á trước thử thách U17 Pháp"),
            _slot("sentence", 3, [_local("04.12.2026/images/Tin_07_1.jpg"), _local("04.12.2026/images/Tin_07_2.jpg")], "FIFA", "Hai cặp tứ kết kinh điển Ý gặp Brazil và Tây Ban Nha gặp Argentina"),
            _slot("sentence", 4, [_local("05.12.2026/images/Tin_04_4.jpg"), _local("04.12.2026/images/Tin_07_4.jpg")], "FIFA", "U17 Mali toàn thắng 5 trận trước cuộc đấu U17 Senegal"),
        ],
    },
    {
        "id": 9,
        "group": "BÓNG ĐÁ QUỐC TẾ",
        "title": "Bốc thăm vòng loại Euro 2028 tại Belfast; tuyển nữ Anh và Cộng hòa Ireland dự World Cup 2027",
        "summary": (
            "Bóng đá cấp độ đội tuyển quốc gia châu Âu tuần qua đón nhận hai sự kiện lớn, hướng tới các giải đấu đỉnh cao trong hai năm tới. "
            "Tại lễ bốc thăm vòng loại Euro 2028 ở Belfast ngày 6 tháng 12, bốn đội đồng chủ nhà Anh, Scotland, Xứ Wales và Cộng hòa Ireland đều phải tham dự vòng loại với tối đa hai vé dự phòng cho chủ nhà. "
            "Theo kết quả bốc thăm, đội tuyển Anh của Thomas Tuchel sẽ vào bảng E gặp Thụy Điển nếu vượt qua Na Uy ở tứ kết Nations League, hoặc rơi xuống bảng D gặp Serbia nếu thất bại. "
            "Trước đó một ngày tại vòng loại World Cup nữ 2027, tuyển nữ Anh thắng Ukraine 3-0 để đi tiếp với tổng tỷ số 7-0, còn Cộng hòa Ireland thắng Ba Lan 2-0 trước 50549 khán giả kỷ lục."
        ),
        "source": "UEFA / BBC Sport / The Guardian / Sky Sports",
        "news_source": "UEFA / THE GUARDIAN",
        "credit": "The Guardian / Reuters / Sky Sports",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(GUA_EURO_TUCHEL), _local("06.12.2026/images/Tin_16_1.jpg")], "The Guardian / Reuters", "Bốc thăm Euro 2028 và vé World Cup nữ 2027"),
            _slot("sentence", 1, [_ddgs("UEFA Euro 2028 qualifying draw Belfast trophy"), _url(GUA_EURO_TUCHEL)], "Getty Images / The Guardian", "Lễ bốc thăm vòng loại Euro 2028 tại Belfast"),
            _slot("sentence", 2, [_url(GUA_EURO_TUCHEL), _ddgs("Thomas Tuchel England football manager")], "The Guardian", "HLV Thomas Tuchel và kịch bản bảng đấu của tuyển Anh"),
            _slot("sentence", 3, [_local("06.12.2026/images/Tin_16_3.jpg"), _local("06.12.2026/images/Tin_16_4.jpg")], "Reuters / Sky Sports", "Tuyển nữ Anh và Cộng hòa Ireland giành vé tới Brazil 2027"),
        ],
    },
    {
        "id": 10,
        "group": "SAUDI PRO LEAGUE",
        "title": "Cristiano Ronaldo chạm mốc 988 bàn thắng trong tuần lần đầu tập và tỏa sáng cùng con trai",
        "summary": (
            "Siêu sao người Bồ Đào Nha Cristiano Ronaldo vừa trải qua một tuần lễ giàu ý nghĩa, cả về cột mốc sự nghiệp lẫn khoảnh khắc gia đình tại Saudi Arabia. "
            "Sáng 30 tháng 11, tiền đạo trẻ 16 tuổi Cristiano Ronaldo Junior chính thức có buổi tập đầu tiên cùng đội một Al Nassr, dưới sự hướng dẫn trực tiếp của người cha lừng danh. "
            "Đội bóng Saudi Arabia thậm chí đã gửi đề nghị hợp đồng chuyên nghiệp ba năm, trị giá gần một triệu USD mỗi năm nhằm giữ chân viên ngọc trẻ này. "
            "Đến tối 4 tháng 12, trong ngày con trai ghi bàn cho đội trẻ trước đó ít giờ, chính Ronaldo bật cao đánh đầu ấn định thắng lợi 1-0 trước Al Qadsiah để chạm mốc 988 bàn thắng sự nghiệp."
        ),
        "source": "VnExpress / Reuters / Al Nassr",
        "news_source": "VNEXPRESS / REUTERS",
        "credit": "Reuters / Al Nassr",
        "voice_preset": "secondary",
        "sentence_charts": {
            "4": {
                "kind": "hud_kpi_card",
                "badge": "HÀNH TRÌNH TỚI CỘT MỐC 1000 BÀN",
                "big_value": "988 BÀN",
                "label": "Cristiano Ronaldo tiến thêm một bước tới kỷ lục lịch sử bóng đá thế giới",
                "sub": "Ghi bàn hạ Al Qadsiah 1-0 trong cùng ngày con trai lập công ở đội trẻ",
                "exit_fx": "slide_left_blur",
            },
        },
        "slots": [
            _slot("title", 0, [_local("05.12.2026/images/Tin_03_1.jpg"), _local("01.12.2026/images/Tin_21_2.jpg")], "Reuters / Al Nassr", "Cha con Ronaldo cùng tập luyện và ghi bàn trong tuần qua"),
            _slot("sentence", 1, [_local("01.12.2026/images/Tin_21_1.jpg"), _local("01.12.2026/images/Tin_21_2.jpg")], "Al Nassr", "Cristiano Junior lần đầu tập luyện cùng đội một Al Nassr"),
            _slot("sentence", 2, [_local("03.12.2026/images/Tin_19_1.jpg"), _local("01.12.2026/images/Tin_21_3.jpg")], "Al Nassr / VnExpress", "Al Nassr đề nghị hợp đồng ba năm cho con trai Ronaldo"),
            _slot("sentence", 3, [_local("05.12.2026/images/Tin_03_2.jpg"), _local("05.12.2026/images/Tin_03_4.jpg")], "Reuters", "CR7 đánh đầu hạ Al Qadsiah, nâng tổng thành tích lên 988 bàn"),
        ],
    },
    {
        "id": 11,
        "group": "FORMULA 1",
        "title": "F1 GP Abu Dhabi hạ màn mùa 2026: Verstappen thắng kịch tính vòng áp chót, Antonelli & Mercedes vô địch",
        "summary": (
            "Mùa giải Công thức 1 năm 2026 chính thức khép lại tại chặng đua Abu Dhabi tối 6 tháng 12, với màn rượt đuổi nghẹt thở tới những vòng cuối cùng. "
            "Dù tay đua trẻ Isack Hadjar gây bất ngờ lớn khi giành pole đầu tiên trong sự nghiệp, Max Verstappen vẫn thể hiện bản lĩnh để vượt mặt Oscar Piastri ở vòng áp chót và giành chiến thắng chung cuộc. "
            "Tân vương thế giới Kimi Antonelli cán đích thứ ba dưới ánh đèn Yas Marina, qua đó giúp đội đua Mercedes khép lại mùa giải thống trị với danh hiệu vô địch đội đua đạt 736 điểm. "
            "Kịch tính xảy ra phía sau khi án phạt năm giây dành cho Lando Norris đẩy McLaren xuống vị trí thứ tư với 484 điểm, kém đúng một điểm so với hạng ba chung cuộc của Red Bull Racing."
        ),
        "source": "Formula 1 / Sky Sports / The Guardian",
        "news_source": "FORMULA 1 / SKY SPORTS",
        "credit": "The Guardian / Sky Sports / Getty Images",
        "voice_preset": "primary",
        "sentence_charts": {
            "3": {
                "kind": "stat_bars",
                "title": "BXH ĐỘI ĐUA FORMULA 1 MÙA 2026 CHUNG CUỘC",
                "subtitle": "Red Bull vượt mặt McLaren đúng 1 điểm ở chặng hạ màn Abu Dhabi",
                "unit": "điểm",
                "items": [
                    {"label": "1. Mercedes (Vô địch đội đua)", "value": 736, "display": "736 điểm", "color": "#00E5FF"},
                    {"label": "2. Ferrari", "value": 545, "display": "545 điểm", "color": "#F59E0B"},
                    {"label": "3. Red Bull Racing", "value": 485, "display": "485 điểm", "color": "#38BDF8"},
                    {"label": "4. McLaren", "value": 484, "display": "484 điểm", "color": "#FB7185"},
                ],
                "exit_fx": "collapse_down",
            },
        },
        "slots": [
            _slot("title", 0, [_url(SKY_F1_MAX), _url(GUA_F1_MAX)], "Sky Sports / The Guardian", "Max Verstappen thắng chặng hạ màn F1 GP Abu Dhabi 2026"),
            _slot("sentence", 1, [_local("06.12.2026/images/Tin_11_1.jpg"), _url(GUA_F1_MAX)], "Reuters / The Guardian", "Isack Hadjar giành pole trước khi Verstappen bứt phá giành chiến thắng"),
            _slot("sentence", 2, [_local("30.11.2026/images/Tin_17_1.jpg"), _url(SKY_F1_HAM)], "Sky Sports / BBC Sport", "Kimi Antonelli về thứ ba, Mercedes khóa chặt ngôi vô địch đội đua"),
            _slot("sentence", 3, [_local("05.12.2026/images/Tin_14_1.jpg"), _url(SKY_F1_MAX)], "AFP / Sky Sports", "Án phạt 5 giây của Lando Norris khiến McLaren mất hạng ba đúng 1 điểm"),
        ],
    },
    {
        "id": 12,
        "group": "BƠI LỘI THẾ GIỚI",
        "title": "Giải Bơi ngắn Thế giới Bắc Kinh xô đổ 32 kỷ lục thế giới: Léon Marchand và Kate Douglass thống trị",
        "summary": (
            "Giải vô địch Bơi ngắn Thế giới 25 mét năm 2026 tại Cung thể thao dưới nước Bắc Kinh vừa bế mạc tối 6 tháng 12, trở thành kỳ giải thành công nhất lịch sử với tổng cộng 32 kỷ lục thế giới bị phá vỡ. "
            "Ở ngày thi đấu cuối cùng, năm kỷ lục thế giới mới tiếp tục ra đời, nâng chuỗi thâu tóm của đội tuyển Mỹ lên chín trên chín nội dung tiếp sức với 22 huy chương vàng toàn đoàn. "
            "Ngôi sao người Mỹ Kate Douglass xuất sắc nhận danh hiệu Nữ vận động viên xuất sắc nhất giải với tám huy chương vàng, trong đó có lần thứ ba tại giải cô phá kỷ lục thế giới cự ly 50 mét tự do đạt 22 giây 57. "
            "Ở bảng nam, siêu sao người Pháp Léon Marchand giành danh hiệu Nam vận động viên xuất sắc nhất sau bốn kỷ lục thế giới thiết lập xuyên suốt tuần qua, bên cạnh màn tỏa sáng của Lani Pallister và Cameron McEvoy."
        ),
        "source": "World Aquatics / The Guardian / SwimSwam",
        "news_source": "WORLD AQUATICS / THE GUARDIAN",
        "credit": "The Guardian / Getty Images / EPA",
        "voice_preset": "secondary",
        "sentence_charts": {
            "1": {
                "kind": "hud_kpi_card",
                "badge": "BƠI NGẮN THẾ GIỚI BẮC KINH 2026",
                "big_value": "32 KLTG",
                "label": "Phá sâu cột mốc 30 kỷ lục thế giới của giải Budapest 2024",
                "sub": "Mỹ dẫn đầu với 22 HCV & 9/9 HCV tiếp sức | Marchand & Douglass xuất sắc nhất",
                "exit_fx": "clip_wipe_left",
            },
        },
        "slots": [
            _slot("title", 0, [_url(GUA_SWIM_DOUGLASS), _local("06.12.2026/images/Tin_13_1.jpg")], "The Guardian / Getty Images", "Kate Douglass và Léon Marchand thống trị Giải Bơi ngắn Bắc Kinh"),
            _slot("sentence", 1, [_local("04.12.2026/images/Tin_12_1.jpg"), _url(GUA_SWIM_MCEVOY)], "EPA / The Guardian", "32 kỷ lục thế giới bị xô đổ tại Bắc Kinh sau 6 ngày thi đấu"),
            _slot("sentence", 2, [_url(GUA_SWIM_DOUGLASS), _local("04.12.2026/images/Tin_12_4.jpg")], "The Guardian / EPA", "Kate Douglass giành 8 HCV và lập kỷ lục 22 giây 57 ở cự ly 50m tự do"),
            _slot("sentence", 3, [_local("06.12.2026/images/Tin_13_2.jpg"), _local("05.12.2026/images/Tin_12_1.jpg")], "Getty Images / AFP", "Léon Marchand lập 4 kỷ lục thế giới, Lani Pallister giành danh hiệu thứ tư"),
        ],
    },
    {
        "id": 13,
        "group": "SNOOKER THẾ GIỚI",
        "title": "UK Championship 2026: Judd Trump hạ Wu Yize 10-6 vô địch lần thứ ba, cơ thủ Trung Quốc lên số 1 thế giới",
        "summary": (
            "Trận chung kết giải snooker danh giá UK Championship 2026 tại York khép lại tối 6 tháng 12, với chiến thắng bản lĩnh của ngôi sao kỳ cựu Judd Trump trước tài năng trẻ Wu Yize. "
            "Trước đó trên hành trình vào chung kết, giải đấu ghi nhận cột mốc lịch sử khi lần đầu tiên có ba cơ thủ Trung Quốc góp mặt ở bán kết một giải Triple Crown, còn Trump loại Ronnie O'Sullivan với tỷ số 6-4. "
            "Bước vào trận tranh cúp, dù bị Trump dẫn trước 6-2 rồi 8-3, tay cơ 23 tuổi Wu Yize vẫn vùng lên mạnh mẽ trước khi chấp nhận thất bại chung cuộc 6-10. "
            "Danh hiệu UK Championship thứ ba giúp Judd Trump san bằng thành tích sáu chức vô địch Triple Crown trong sự nghiệp, trong khi Wu Yize dù thua trận vẫn chính thức bước lên ngôi số một thế giới trẻ thứ ba lịch sử."
        ),
        "source": "BBC Sport / Sky Sports / The Guardian",
        "news_source": "BBC SPORT / SKY SPORTS",
        "credit": "Sky Sports / The Guardian / PA",
        "voice_preset": "primary",
        "sentence_charts": {
            "4": {
                "kind": "match_scoreboard",
                "league": "SNOOKER UK CHAMPIONSHIP 2026 • CHUNG KẾT",
                "home_name": "JUDD TRUMP",
                "away_name": "WU YIZE",
                "home_score": 10,
                "away_score": 6,
                "home_sub": "Danh hiệu UK thứ 3 • Triple Crown thứ 6",
                "away_sub": "Á quân • Tân số 1 thế giới trẻ thứ 3 lịch sử",
                "status": "CHUNG KẾT TẠI YORK",
                "exit_fx": "fold_vertical",
            },
        },
        "slots": [
            _slot("title", 0, [_url(SKY_TRUMP_FINAL), _local("06.12.2026/images/Tin_12_1.jpg")], "Sky Sports / PA", "Judd Trump vô địch UK Championship, Wu Yize lên số 1 thế giới"),
            _slot("sentence", 1, [_local("05.12.2026/images/Tin_13_1.jpg"), _local("05.12.2026/images/Tin_13_4.jpg")], "ProSports / Getty Images", "Ba cơ thủ Trung Quốc làm nên lịch sử tại bán kết Triple Crown"),
            _slot("sentence", 2, [_url(GUA_TRUMP_FINAL), _local("06.12.2026/images/Tin_12_2.jpg")], "The Guardian / Sky Sports", "Wu Yize bám đuổi quyết liệt trước bản lĩnh của Judd Trump"),
            _slot("sentence", 3, [_url(SKY_TRUMP_FINAL), _local("06.12.2026/images/Tin_12_3.jpg")], "Sky Sports / PA", "Trump nâng cúp lần thứ ba, Wu Yize bước lên đỉnh bảng xếp hạng thế giới"),
        ],
    },
    {
        "id": 14,
        "group": "CỜ VUA THẾ GIỚI",
        "title": "Trận Vua cờ 2026 căng như dây đàn sau 10 ván: Sindarov dẫn Gukesh 6-4 giữa bão kiện gần 4 tỷ USD",
        "summary": (
            "Trận chung kết tranh ngôi Vua cờ Thế giới 2026 tại Geneva đang bước vào giai đoạn quyết định, với lợi thế thuộc về kỳ thủ thách thức người Uzbekistan Javokhir Sindarov. "
            "Sau chiến thắng chớp nhoáng chỉ trong 25 nước ở ván sáu hồi đầu tuần, Sindarov giữ vững thế trận chắc chắn qua ba ván hòa liên tiếp trước đương kim vô địch Gukesh Dommaraju. "
            "Đến ván đấu thứ 10 tối 6 tháng 12, dù Gukesh táo bạo thí xe để tạo cơ hội chiến thắng quý giá, nhà vô địch Ấn Độ lại bỏ lỡ đòn kết liễu và để đối thủ cầm hòa sau 43 nước. "
            "Kết quả này giữ tỷ số 6-4 nghiêng về Sindarov trước bốn ván cuối, trong bối cảnh Chủ tịch FIDE Timur Turlov vừa bị Ủy ban Chứng khoán Mỹ kiện cáo buộc gian lận gần 4 tỷ USD."
        ),
        "source": "FIDE / The Guardian / Tuổi Trẻ",
        "news_source": "FIDE / THE GUARDIAN",
        "credit": "The Guardian / FIDE / AFP",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(GUA_CHESS_10), _local("05.12.2026/images/Tin_10_1.jpg")], "The Guardian / FIDE", "Sindarov duy trì khoảng cách 6-4 trước Gukesh sau 10 ván"),
            _slot("sentence", 1, [_local("01.12.2026/images/Tin_13_1.jpg"), _local("01.12.2026/images/Tin_13_2.jpg")], "FIDE / The Guardian", "Chiến thắng ván 6 chỉ sau 25 nước giúp Sindarov tạo bước ngoặt"),
            _slot("sentence", 2, [_url(GUA_CHESS_10), _local("05.12.2026/images/Tin_10_3.jpg")], "The Guardian / FIDE", "Gukesh bỏ lỡ cơ hội thắng ở ván 10 và chấp nhận hòa sau 43 nước"),
            _slot("sentence", 3, [_local("05.12.2026/images/Tin_11_1.jpg"), _local("05.12.2026/images/Tin_11_2.jpg")], "FIDE", "Chủ tịch FIDE Timur Turlov đối mặt vụ kiện gian lận gần 4 tỷ USD"),
        ],
    },
    {
        "id": 15,
        "group": "VÕ THUẬT, BOXING & GOLF",
        "title": "Adesanya thua trận thứ 5 liên tiếp ở UFC Riyadh; Benavidez thống nhất 3 đai & Scheffler vô địch giải Tiger Woods",
        "summary": (
            "Thể thao đối kháng và golf thế giới tuần qua chứng kiến nhiều cột mốc trái ngược, từ UFC Riyadh tới sân đấu quyền anh tại Mỹ và giải golf tại Bahamas. "
            "Trên sàn UFC Fight Night tối 5 tháng 12, võ sĩ Nga Roman Kopylov dù nhận kèo thay thế gấp vẫn thắng điểm đồng thuận trước Israel Adesanya, đẩy cựu vương hạng trung xuống chuỗi năm thất bại liên tiếp. "
            "Tại Mỹ, tay đấm bất bại David Benavidez hạ knock-out kỹ thuật Michal Cieślak ở hiệp ba để thống nhất cả ba đai WBA, WBO và WBC hạng cruiserweight, trước khi gửi lời thách đấu tới Jai Opetaia vào tháng năm năm 2027. "
            "Trên sân golf Hero World Challenge tối 6 tháng 12, số một thế giới Scottie Scheffler đánh 64 gậy vòng cuối để lần thứ ba vô địch giải đấu của Tiger Woods, người đánh dấu màn tái xuất sau 867 ngày nhưng đứng cuối bảng. "
            "Trong khi đó, cộng đồng võ thuật thế giới cũng bàng hoàng tiếc thương hai võ sĩ Janusz Magdon và Sho Sekihara qua đời sau tai nạn sàn đấu."
        ),
        "source": "UFC / The Guardian / Sky Sports / BBC Sport",
        "news_source": "THE GUARDIAN / SKY SPORTS",
        "credit": "UFC / The Guardian / Sky Sports",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(GUA_BENAVIDEZ), _url(SKY_GOLF_SCHEFFLER)], "The Guardian / Sky Sports", "Benavidez thống nhất 3 đai boxing và Scheffler vô địch Hero World Challenge"),
            _slot("sentence", 1, [_local("06.12.2026/images/Tin_14_1.jpg"), _local("06.12.2026/images/Tin_14_4.jpg")], "UFC / Getty Images", "Roman Kopylov đánh bại Israel Adesanya tại UFC Riyadh"),
            _slot("sentence", 2, [_url(GUA_BENAVIDEZ), _local("05.12.2026/images/Tin_15_1.jpg")], "The Guardian / Sky Sports", "David Benavidez thống nhất 3 đai thế giới hạng cruiserweight"),
            _slot("sentence", 3, [_url(SKY_GOLF_SCHEFFLER), _url(SKY_GOLF_WOODS)], "Sky Sports", "Scheffler vô địch Hero World Challenge trong ngày Tiger Woods tái xuất"),
        ],
    },

    # ═══════════════ CỤM 2: VIỆT NAM & KHU VỰC THEO SAU (16–25) ═══════════════
    {
        "id": 16,
        "group": "V-LEAGUE 2026–2027",
        "title": "Vòng 10 V-League: CAHN thắng Ninh Bình nhưng Quang Hải chấn thương, Hà Nội FC hạ Hải Phòng & Thể Công xuống đáy bảng",
        "summary": (
            "Vòng 10 V-League 2026-2027 tính đến hết ngày 6 tháng 12, chứng kiến sự bứt phá mạnh mẽ của hai đại diện Thủ đô và cú đảo chiều ở nhóm cuối bảng. "
            "Trên sân khách tối 6 tháng 12, Công an Hà Nội thắng Ninh Bình 1-0 nhờ đường kiến tạo của Quang Hải cho Leo Artur ghi bàn phút 66. "
            "Tuy nhiên, đội trưởng của họ lại dính chấn thương ở phút 86 và phải rời sân bằng cáng đi chụp phim. "
            "Cùng giờ tại Hàng Đẫy, Hà Nội FC hạ Hải Phòng 2-0 nhờ Văn Tùng cùng ngoại binh Việt kiều Aymeric Faurand-Tournaire, đồng thời đón tin vui khi Nguyễn Văn Trường tái xuất sau hơn một năm đứt dây chằng. "
            "Trước đó, Thép Xanh Nam Định hòa Công an TP.HCM 1-1 ngày ra mắt HLV Phùng Thanh Phương, tân binh Bắc Ninh thắng Hà Tĩnh 3-1, còn Đồng Nai thắng sốc HAGL 2-0 đẩy Thể Công Viettel xuống chót bảng."
        ),
        "source": "Thanh Niên / VnExpress / Tuổi Trẻ / Dân Trí",
        "news_source": "THANH NIÊN / VNEXPRESS",
        "credit": "Minh Tú / Ninh Bình FC / Tuổi Trẻ",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(DT_CAHN_NB), _url(TN_HN_HP)], "Ninh Bình FC / Minh Tú", "CAHN thắng Ninh Bình và Hà Nội FC hạ Hải Phòng ở vòng 10"),
            _slot("sentence", 1, [_url(TN_CAHN_QH), _url(DT_CAHN_NB)], "Minh Tú / Ninh Bình FC", "Quang Hải kiến tạo bàn duy nhất trước khi rời sân bằng cáng"),
            _slot("sentence", 2, [_url(VNE_HN_TOURNAIRE), _url(TT_VAN_TRUONG)], "Hoàng Huynh / Minh Đỗ", "Hà Nội FC thắng Hải Phòng 2-0 và đón Văn Trường tái xuất"),
            _slot("sentence", 3, [_local("05.12.2026/images/Tin_18_1.jpg"), _local("06.12.2026/images/Tin_18_1.jpg")], "Khả Hòa / Đồng Nai FC", "Nam Định hòa CA TP.HCM và Đồng Nai thắng HAGL đẩy Thể Công xuống cuối bảng"),
        ],
    },
    {
        "id": 17,
        "group": "ĐẤU TRƯỜNG CHÂU Á",
        "title": "Bóng đá Việt Nam báo động nguy cơ mất suất AFC Champions League Elite sau thất bại của CAHN và Thể Công Viettel",
        "summary": (
            "Trái ngược với niềm vui ở giải quốc nội, bóng đá câu lạc bộ Việt Nam vừa trải qua một tuần đầy giông bão tại đấu trường châu lục khi cả hai đại diện đều trắng tay. "
            "Tại AFC Champions League Elite tối 1 tháng 12, Công an Hà Nội sớm mất người từ phút 21 vì thẻ đỏ của Hoàng Văn Toản, rồi chịu thất bại nặng nề 0-5 trên sân Kashiwa Reysol của Nhật Bản. "
            "Thất bại này đẩy thầy trò HLV Mano Polking vào thế buộc phải thắng cả hai lượt cuối mới có vé dự vòng 1/8, đồng thời khiến Việt Nam đối diện nguy cơ mất suất trực tiếp dự giải đấu số một châu Á hai mùa liên tiếp. "
            "Ở Cúp C2 châu Á, Thể Công Viettel thua Persib Bandung 0-1 kéo dài chuỗi 14 trận không thắng và sớm chia tay giải, trong khi đại diện Campuchia Phnom Penh Crown làm nên lịch sử khi giành vé vào vòng 16 đội."
        ),
        "source": "Thanh Niên / Tuổi Trẻ / VnExpress / AFC",
        "news_source": "THANH NIÊN / TUỔI TRẺ",
        "credit": "AFC / VnExpress / Thanh Niên",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_local("02.12.2026/images/Tin_01_1.jpg"), _local("03.12.2026/images/Tin_01_1.jpg")], "AFC / VnExpress", "CAHN thua Kashiwa 0-5 và Thể Công Viettel chia tay Cúp C2"),
            _slot("sentence", 1, [_local("02.12.2026/images/Tin_01_4.jpg"), _local("03.12.2026/images/Tin_02_1.jpg")], "AFC / Thanh Niên", "Thẻ đỏ phút 21 khiến CAHN vỡ trận tại Nhật Bản"),
            _slot("sentence", 2, [_local("05.12.2026/images/Tin_20_1.jpg"), _local("05.12.2026/images/Tin_20_3.jpg")], "Minh Đỗ / AFC", "Điểm số của Việt Nam bị đe dọa trên bảng xếp hạng câu lạc bộ AFC"),
            _slot("sentence", 3, [_local("03.12.2026/images/Tin_01_2.jpg"), _local("04.12.2026/images/Tin_17_1.jpg")], "Tuổi Trẻ / AFC", "Thể Công Viettel thua Persib 0-1 còn Phnom Penh Crown vào vòng 1/8"),
        ],
    },
    {
        "id": 18,
        "group": "BÓNG ĐÁ VIỆT NAM & KHU VỰC",
        "title": "FIFA và AFC mở rộng cơ hội cho U17 Việt Nam, tiết lộ kế hoạch đồng đăng cai World Cup & diễn biến vụ Malaysia",
        "summary": (
            "Bóng đá Việt Nam tuần qua đón nhiều thông tin đáng chú ý, ở tầm hoạch định chiến lược từ Liên đoàn Bóng đá Thế giới và châu Á. "
            "Sau khi khen ngợi siêu phẩm của Lê Sỹ Bách và ghi nhận hai tuyển thủ U17 Việt Nam đạt tốc độ 33,8 ki-lô-mét mỗi giờ, Chủ tịch FIFA đồng ý nghiên cứu đầu tư học viện trẻ. "
            "Cùng lúc đó, AFC quyết định chia vòng loại U17 châu Á về các khu vực từ năm 2028, giúp Đông Nam Á có bốn suất đi tiếp. "
            "Ở bình diện quốc tế, cựu Tổng giám đốc Liên đoàn Bóng đá Úc James Johnson tiết lộ từng lên kế hoạch mời Việt Nam cùng năm nước châu Á Thái Bình Dương, chạy đua đồng đăng cai World Cup 2034 trước khi FIFA chốt cho Saudi Arabia. "
            "Trong khi đó, liên quan đến vụ bảy cầu thủ nhập tịch trái phép khiến Malaysia từng bị xử thua Việt Nam và Nepal, FIFA tiếp tục mở rộng điều tra cá nhân với khả năng chuyển hồ sơ xử lý hình sự."
        ),
        "source": "Thanh Niên / Dân Trí / Tuổi Trẻ",
        "news_source": "THANH NIÊN / DÂN TRÍ",
        "credit": "VFF / Tiến Tuấn / Ngọc Linh",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(DT_U17_AFC), _url(DT_WC_HOST)], "VFF / Tiến Tuấn", "Cơ hội mới cho U17 Việt Nam và tiết lộ đồng đăng cai World Cup"),
            _slot("sentence", 1, [_local("03.12.2026/images/Tin_03_1.jpg"), _local("04.12.2026/images/Tin_18_1.jpg")], "VFF / FIFA", "Chủ tịch FIFA đánh giá cao lứa U17 Việt Nam tại Qatar"),
            _slot("sentence", 2, [_url(DT_U17_AFC), _url(DT_WC_HOST)], "VFF / Tiến Tuấn", "AFC cải tổ vòng loại U17 và tiết lộ từ cựu CEO LĐBĐ Úc"),
            _slot("sentence", 3, [_url(TN_MALAYSIA), _local("05.12.2026/images/Tin_21_1.jpg")], "Ngọc Linh / VFF", "FIFA mở rộng điều tra vụ hồ sơ nhập tịch Malaysia"),
        ],
    },
    {
        "id": 19,
        "group": "ĐẠI HỘI TDTT TOÀN QUỐC 2026",
        "title": "Bảng tổng sắp Đại hội đến hết ngày 06/12: Đoàn TP.HCM chạm mốc 172 HCV, Hà Nội đạt 142 HCV",
        "summary": (
            "Sau tuần thi đấu sôi động với hàng loạt kỷ lục quốc gia mới ở điền kinh, bơi lội, bắn súng và các môn võ, bảng tổng sắp Đại hội Thể thao toàn quốc 2026 chứng kiến sự bứt phá mạnh ở nhóm dẫn đầu. "
            "Tính đến hết ngày thi đấu 6 tháng 12, đoàn chủ nhà TP.HCM vững vàng giữ ngôi số một toàn đoàn với tổng cộng 478 huy chương, trong đó có 172 huy chương vàng, 129 huy chương bạc và 177 huy chương đồng. "
            "Xếp ở vị trí thứ hai, đoàn Hà Nội duy trì nhịp độ bám đuổi quyết liệt với 142 huy chương vàng cùng 119 huy chương bạc và 112 huy chương đồng, tạm kém đội dẫn đầu 30 huy chương vàng. "
            "Đứng thứ ba là đoàn Quân Đội với 69 huy chương vàng trong tổng số 234 huy chương, bám sát phía sau lần lượt là Hải Phòng và Công an Nhân dân."
        ),
        "source": "Tuổi Trẻ / Thanh Niên / Dân Trí",
        "news_source": "TUỔI TRẺ / THANH NIÊN",
        "credit": "Tuổi Trẻ / Quang Định / Tuấn Long",
        "voice_preset": "primary",
        "sentence_charts": {
            "2": {
                "kind": "stat_bars",
                "title": "BẢNG TỔNG SẮP ĐẠI HỘI TDTT TOÀN QUỐC (HẾT 06/12)",
                "subtitle": "Ba đoàn dẫn đầu bỏ xa phần còn lại trong tuần nước rút",
                "unit": "HCV",
                "items": [
                    {"label": "1. TP. Hồ Chí Minh (Tổng 478 HC)", "value": 172, "display": "172 HCV", "color": "#00E5FF"},
                    {"label": "2. Hà Nội (Tổng 373 HC)", "value": 142, "display": "142 HCV", "color": "#F59E0B"},
                    {"label": "3. Quân Đội (Tổng 234 HC)", "value": 69, "display": "69 HCV", "color": "#38BDF8"},
                ],
                "exit_fx": "slide_left_blur",
            },
        },
        "slots": [
            _slot("title", 0, [_url(TT_BXH_0612), _local("05.12.2026/images/Tin_22_1.jpg")], "Tuổi Trẻ", "Bảng tổng sắp huy chương Đại hội Thể thao toàn quốc hết 06/12"),
            _slot("sentence", 1, [_local("02.12.2026/images/Tin_05_1.jpg"), _local("04.12.2026/images/Tin_20_2.jpg")], "Quý Lượng / Tuổi Trẻ", "Nhiều kỷ lục mới giúp bảng tổng sắp tăng nhiệt từng ngày"),
            _slot("sentence", 2, [_url(TT_BXH_0612), _local("03.12.2026/images/Tin_05_1.jpg")], "Tuổi Trẻ", "Đoàn TP.HCM chạm mốc 172 HCV, hơn Hà Nội 30 HCV"),
            _slot("sentence", 3, [_local("05.12.2026/images/Tin_22_4.jpg"), _url(DT_QUANDOI_U21)], "Tuổi Trẻ / Thể Công Viettel FC", "Đoàn Quân Đội giữ vững hạng ba với 69 HCV"),
        ],
    },
    {
        "id": 20,
        "group": "BÓNG ĐÁ ĐẠI HỘI 2026",
        "title": "Thủ môn Đức Duy cản 4 quả luân lưu đưa U21 Quân Đội giành HCV; Huỳnh Như giúp nữ TP.HCM lập cú ăn ba",
        "summary": (
            "Hai tấm huy chương vàng danh giá nhất của môn bóng đá, tại Đại hội Thể thao toàn quốc 2026 vừa chính thức tìm được chủ nhân sau hai trận chung kết nghẹt thở. "
            "Chiều 6 tháng 12 trên sân Đông Hòa, đội U21 Quân Đội và U21 Công an Nhân dân cống hiến màn rượt đuổi tỷ số hòa 2-2 trong 90 phút chính thức. "
            "Bước vào loạt sút luân lưu cân não, thủ môn Nguyễn Đức Duy hóa người hùng khi cản phá thành công bốn cú sút, giúp Quân Đội thắng 3-1 để bước lên bục cao nhất. "
            "Trước đó ở nội dung bóng đá nữ, thủ thành Kim Thanh và đội trưởng Huỳnh Như cùng tỏa sáng trên chấm 11 mét đánh bại Thái Nguyên, qua đó giúp nữ TP.HCM hoàn tất cú ăn ba lịch sử trong năm 2026."
        ),
        "source": "Thanh Niên / Dân Trí / Tuổi Trẻ",
        "news_source": "THANH NIÊN / DÂN TRÍ",
        "credit": "Thể Công Viettel FC / Thanh Niên / Tuổi Trẻ",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(DT_QUANDOI_U21), _local("02.12.2026/images/Tin_03_1.jpg")], "Thể Công Viettel FC / Thanh Niên", "U21 Quân Đội và nữ TP.HCM giành HCV bóng đá Đại hội 2026"),
            _slot("sentence", 1, [_local("05.12.2026/images/Tin_23_3.jpg"), _local("05.12.2026/images/Tin_23_4.jpg")], "CAHCMFC / TCVT", "Chung kết bóng đá nam giữa Quân Đội và Công an Nhân dân"),
            _slot("sentence", 2, [_url(TN_QUANDOI_DUCDUY), _local("05.12.2026/images/Tin_23_1.jpg")], "Thanh Niên / CAHCMFC", "Thủ môn Đức Duy cản 4 quả penalty đưa Quân Đội lên ngôi vô địch"),
            _slot("sentence", 3, [_local("02.12.2026/images/Tin_03_2.jpg"), _local("02.12.2026/images/Tin_03_4.jpg")], "Tuấn Trần / Khôi Nguyên", "Huỳnh Như và Kim Thanh giúp bóng đá nữ TP.HCM lập cú ăn ba"),
        ],
    },
    {
        "id": 21,
        "group": "ĐẠI HỘI 2026 — PICKLEBALL & ĐIỀN KINH",
        "title": "Phúc Huỳnh thắng ngược Lý Hoàng Nam giành HCV Pickleball lịch sử; Quách Thị Lan giải nghệ sau 16 năm",
        "summary": (
            "Bên cạnh bóng đá, các môn thi đấu cá nhân tại Đại hội tuần qua cũng chứng kiến nhiều cột mốc lịch sử và khoảnh khắc chia tay đầy xúc động. "
            "Ở môn pickleball lần đầu tiên được đưa vào chương trình thi đấu chính thức của Đại hội, trận chung kết đơn nam sáng 6 tháng 12 diễn ra kịch tính giữa Phúc Huỳnh của TP.HCM và Lý Hoàng Nam của Công an Nhân dân. "
            "Dù Hoàng Nam cứu liền năm điểm quyết định ở set ba để rút ngắn xuống 8-10, Phúc Huỳnh vẫn giành chiến thắng 2-1, qua đó mang về tấm huy chương vàng đơn nam pickleball đầu tiên trong lịch sử Đại hội. "
            "Trên sân điền kinh, tuần qua chứng kiến Nguyễn Thị Oanh lập hat-trick vàng, còn Lê Thị Cẩm Tú phá kỷ lục 16 năm ở cự ly 200 mét. "
            "Cũng tại giải, tượng đài Quách Thị Lan chính thức khép lại 16 năm sự nghiệp đỉnh cao để chuyển sang công tác huấn luyện."
        ),
        "source": "Thanh Niên / Tuổi Trẻ / Lao Động",
        "news_source": "THANH NIÊN / TUỔI TRẺ",
        "credit": "Liên đoàn Pickleball VN / Đức Đồng / Quý Lượng",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(TN_PICKLE_PHUC), _local("04.12.2026/images/Tin_22_1.jpg")], "Liên đoàn Pickleball VN / Đức Đồng", "Phúc Huỳnh giành HCV Pickleball lịch sử và Quách Thị Lan giải nghệ"),
            _slot("sentence", 1, [_local("05.12.2026/images/Tin_26_1.jpg"), _local("02.12.2026/images/Tin_07_2.jpg")], "FBNV / Dân Trí", "Môn pickleball lần đầu tiên tranh tài chính thức tại Đại hội 2026"),
            _slot("sentence", 2, [_url(TN_PICKLE_PHUC), _local("05.12.2026/images/Tin_26_4.jpg")], "Liên đoàn Pickleball VN / FBNV", "Phúc Huỳnh thắng Lý Hoàng Nam 2-1 sau ván ba nghẹt thở"),
            _slot("sentence", 3, [_local("04.12.2026/images/Tin_22_1.jpg"), _local("02.12.2026/images/Tin_05_1.jpg")], "Đức Đồng / Quý Lượng", "Quách Thị Lan chia tay đường chạy bên cạnh kỳ tích của Oanh và Cẩm Tú"),
        ],
    },
    {
        "id": 22,
        "group": "ĐẠI HỘI 2026 — BÓNG RỔ & BÓNG CHUYỀN",
        "title": "Thảo My và Thảo Vy lập cú đúp vàng bóng rổ nữ TP.HCM; bóng chuyền nữ TP.HCM lần đầu vào bán kết",
        "summary": (
            "Hai môn bóng rổ và bóng chuyền trong nhà tại Đại hội 2026, tuần qua tiếp tục tôn vinh sức mạnh của các đội tuyển thành phố mang tên Bác. "
            "Ở môn bóng rổ, sau khi giúp đội nữ TP.HCM lần thứ tư liên tiếp vô địch nội dung 5x5, cặp chị em song sinh Việt kiều Trương Thảo My và Trương Thảo Vy tỏa sáng rực rỡ. "
            "Họ đánh bại Hà Nội 19-16 ở chung kết 3x3 tối 6 tháng 12 để hoàn tất cú đúp vàng, trong khi Cần Thơ thắng Hà Nội 21-16 ở nội dung 3x3 nam. "
            "Chuyển sang vòng tứ kết môn bóng chuyền chiều 6 tháng 12, đội nữ TP.HCM thắng Quảng Ninh 3-0 để lần đầu tiên vào bán kết, còn đội nam thắng ngược Vĩnh Long 3-1 trước cặp đấu giữa Tây Ninh và Ninh Bình ngày 7 tháng 12."
        ),
        "source": "Tuổi Trẻ / Thanh Niên / HTV / Dân Trí",
        "news_source": "TUỔI TRẺ / THANH NIÊN",
        "credit": "Đức Khuê / HVF / Độc Lập",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(TT_BASKET_3X3), _url(DT_VOLLEY_HCM)], "Đức Khuê / HVF", "Bóng rổ nữ TP.HCM lập cú đúp HCV và bóng chuyền vào bán kết"),
            _slot("sentence", 1, [_local("01.12.2026/images/Tin_07_1.jpg"), _url(TT_BASKET_3X3)], "Độc Lập / Đức Khuê", "Thảo My và Thảo Vy dẫn dắt bóng rổ nữ TP.HCM vô địch cả 5x5 lẫn 3x3"),
            _slot("sentence", 2, [_local("01.12.2026/images/Tin_07_3.jpg"), _url(TT_BASKET_3X3)], "VnExpress / Đức Khuê", "Các trận chung kết bóng rổ tại nhà thi đấu Lãnh Binh Thăng"),
            _slot("sentence", 3, [_url(DT_VOLLEY_HCM), _local("01.12.2026/images/Tin_08_1.jpg")], "HVF / Huy Vũ", "Bóng chuyền nữ TP.HCM vào bán kết, chờ cặp Tây Ninh gặp Ninh Bình"),
        ],
    },
    {
        "id": 23,
        "group": "ĐẠI HỘI 2026 — MMA & BẮN SÚNG",
        "title": "Khép lại 10 trận chung kết MMA lịch sử đầu tiên tại Đại hội; Phạm Quang Huy cán mốc 5 HCV bắn súng",
        "summary": (
            "Đại hội Thể thao toàn quốc 2026 ghi dấu ấn đặc biệt, khi lần đầu đưa võ thuật tổng hợp MMA vào tranh tài chính thức bên cạnh các môn Olympic mũi nhọn. "
            "Chiều 5 tháng 12 tại nhà thi đấu Quân khu 7, 10 trận chung kết kịch tính đã khép lại với ngôi nhất toàn đoàn thuộc về Hà Nội giành ba huy chương vàng. "
            "Trong khi đó, chủ nhà TP.HCM của HLV Nguyễn Trần Duy Nhất đạt hai huy chương vàng và có 100 phần trăm võ sĩ giành huy chương. "
            "Khoảnh khắc lắng đọng nhất diễn ra ở hạng 71 ki-lô-gam nam hiện đại, khi Quàng Văn Minh thắng đàn anh Nghiêm Văn Ý trước lúc tay đấm kỳ cựu của Hà Nội đặt găng giải nghệ. "
            "Trên trường bắn, cựu vương ASIAD Phạm Quang Huy khẳng định đẳng cấp khi chạm mốc năm huy chương vàng cho Hải Phòng, còn cung thủ Lộc Thị Đào lập công với bốn huy chương vàng bắn cung."
        ),
        "source": "Thanh Niên / Dân Trí / Tuổi Trẻ",
        "news_source": "THANH NIÊN / DÂN TRÍ",
        "credit": "Thanh Định / Quang Vũ / NVCC",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_local("06.12.2026/images/Tin_22_1.jpg"), _local("02.12.2026/images/Tin_06_1.jpg")], "Thanh Niên / Quang Vũ", "Chung kết MMA lịch sử và 5 HCV bắn súng của Phạm Quang Huy"),
            _slot("sentence", 1, [_local("04.12.2026/images/Tin_23_1.jpg"), _local("06.12.2026/images/Tin_22_2.jpg")], "Thanh Định / Thanh Niên", "MMA Việt Nam lần đầu tranh 10 bộ huy chương tại Đại hội"),
            _slot("sentence", 2, [_local("06.12.2026/images/Tin_22_3.jpg"), _local("06.12.2026/images/Tin_22_4.jpg")], "Dân Trí / Thanh Niên", "Nghiêm Văn Ý giải nghệ sau chung kết, đoàn TP.HCM thắng lớn"),
            _slot("sentence", 3, [_local("02.12.2026/images/Tin_06_2.jpg"), _local("01.12.2026/images/Tin_10_1.jpg")], "Quang Vũ / NVCC", "Phạm Quang Huy giành 5 HCV bắn súng và Lộc Thị Đào đoạt 4 HCV bắn cung"),
        ],
    },
    {
        "id": 24,
        "group": "THỂ HÌNH & MARATHON",
        "title": "Kỳ tích tuổi 50: Lực sĩ Phạm Văn Mách lần thứ 8 vô địch thế giới; Hoàng Nguyên Thanh lọt top 5 Marathon TP.HCM",
        "summary": (
            "Thể thao Việt Nam sáng 6 tháng 12 đón nhận niềm tự hào đặc biệt, từ đấu trường thế giới mang tên lực sĩ kỳ cựu Phạm Văn Mách. "
            "Tại Giải vô địch thể hình và fitness thế giới lần thứ 17 ở Vientiane nước Lào, vận động viên sinh năm 1976 chọn thi đấu cùng nhóm trưởng thành thay vì hệ Masters, và xuất sắc đoạt huy chương vàng hạng 55 ki-lô-gam nam. "
            "Chiến thắng ở tuổi 50 nâng tổng thành tích của anh lên tám lần vô địch thế giới, đánh dấu cột mốc tròn 25 năm từ lần đầu đăng quang năm 2001 và là màn trả lời ngọt ngào sau tấm huy chương bạc Đại hội. "
            "Cùng buổi sáng tại TP.HCM, Giải Marathon Quốc tế Techcombank 2026 quy tụ hơn 25000 vận động viên chứng kiến dàn chân chạy châu Phi chiếm lĩnh top đầu. "
            "Hoàng Nguyên Thanh đạt thông số 2 giờ 35 phút 24 giây, qua đó trở thành vận động viên Việt Nam duy nhất lọt top 5 chung cuộc."
        ),
        "source": "Tuổi Trẻ / VnExpress / Thanh Niên / Dân Trí",
        "news_source": "TUỔI TRẺ / VNEXPRESS",
        "credit": "WBPF Vietnam / BTC / Techcombank",
        "voice_preset": "secondary",
        "sentence_charts": {
            "3": {
                "kind": "hud_kpi_card",
                "badge": "KỲ TÍCH THỂ HÌNH THẾ GIỚI 2026",
                "big_value": "8 LẦN VÔ ĐỊCH",
                "label": "Phạm Văn Mách vô địch thế giới hạng 55kg nam ở tuổi 50 tại Lào",
                "sub": "Đánh dấu đúng 25 năm từ ngôi vô địch thế giới đầu tiên năm 2001",
                "exit_fx": "zoom_dissolve",
            },
        },
        "slots": [
            _slot("title", 0, [_url(VNE_PHAM_VAN_MACH), _url(TN_MARATHON_HCM)], "WBPF Vietnam / BTC", "Phạm Văn Mách vô địch thế giới lần 8 và Marathon Quốc tế TP.HCM"),
            _slot("sentence", 1, [_url(DT_PHAM_VAN_MACH), _url(VNE_PHAM_VAN_MACH)], "WBPF Vietnam", "Phạm Văn Mách giành HCV hạng 55kg nam tại Vientiane"),
            _slot("sentence", 2, [_url(TT_MARATHON_HCM), _url(DT_PHAM_VAN_MACH)], "Techcombank / WBPF Vietnam", "Giải Marathon Quốc tế TP.HCM và cột mốc 25 năm của Phạm Văn Mách"),
            _slot("sentence", 3, [_url(TN_MARATHON_HCM), _url(TT_MARATHON_HCM)], "BTC / Techcombank", "Hơn 25000 VĐV dự Marathon TP.HCM, Hoàng Nguyên Thanh lọt top 5"),
        ],
    },
    {
        "id": 25,
        "group": "ESPORTS, CỜ VUA & TAEKWONDO",
        "title": "Team Flash vào chung kết PUBG Mobile thế giới 3 triệu USD; Lê Quang Liêm trở lại Top 15 & Taekwondo thay tướng",
        "summary": (
            "Tuần qua cũng ghi nhận những bước chuyển quan trọng của thể thao Việt Nam ở nhóm môn trí tuệ, võ thuật đối kháng và thể thao điện tử quốc tế. "
            "Tại Giải vô địch thế giới PUBG Mobile 2026, đại diện Việt Nam Team Flash bùng nổ dẫn đầu bảng Green với 119 điểm, bỏ xa đội nhì bảng 20 điểm để giành vé thẳng tới chung kết tổng trị giá ba triệu USD tại Istanbul. "
            "Trên bảng xếp hạng cờ vua thế giới FIDE đầu tháng 12, đại kiện tướng Lê Quang Liêm tích lũy thêm điểm số đạt Elo 2731 để chính thức quay trở lại nhóm 15 kỳ thủ mạnh nhất hành tinh. "
            "Ở chiều ngược lại, đội tuyển đối kháng taekwondo Việt Nam quyết định chia tay chuyên gia Hàn Quốc Kim Kil Tae sau 10 năm gắn bó, để giao quyền cho chuyên gia Iran Mohammad Khanloo Amirhossein. "
            "Còn tại giải billiards World Cup ở Ai Cập, Trần Quyết Chiến cùng sáu cơ thủ Việt Nam đã lên đường săn danh hiệu cuối năm."
        ),
        "source": "Tuổi Trẻ / Thanh Niên",
        "news_source": "TUỔI TRẺ / THANH NIÊN",
        "credit": "Tuổi Trẻ / FIDE / Thanh Niên",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_local("06.12.2026/images/Tin_25_1.jpg"), _local("02.12.2026/images/Tin_10_1.jpg")], "Tuổi Trẻ / FIDE", "Team Flash vào chung kết thế giới và Lê Quang Liêm trở lại Top 15"),
            _slot("sentence", 1, [_local("06.12.2026/images/Tin_25_3.jpg"), _local("06.12.2026/images/Tin_25_2.jpg")], "Krafton / Tuổi Trẻ", "Team Flash dẫn đầu bảng Green tiến tới Istanbul tranh thưởng 3 triệu USD"),
            _slot("sentence", 2, [_local("02.12.2026/images/Tin_10_1.jpg"), _local("02.12.2026/images/Tin_10_2.jpg")], "FIDE / Tuổi Trẻ", "Lê Quang Liêm đạt hệ số Elo 2731 trở lại Top 15 thế giới"),
            _slot("sentence", 3, [_local("06.12.2026/images/Tin_26_1.jpg"), _local("02.12.2026/images/Tin_11_1.jpg")], "Tuổi Trẻ / Thanh Niên", "Taekwondo Việt Nam thay chuyên gia trưởng và dàn cơ thủ dự World Cup Ai Cập"),
        ],
    },

    # ═══════════════ MỤC 26: CÁC TIN THỂ THAO KHÁC (CÂU LIÊN KẾT GIỌNG NAM -> GIỌNG NỮ ĐỌC TIN) ═══════════════
    {
        "id": 26,
        "group": "CÁC TIN THỂ THAO KHÁC",
        "title": "Điểm nhanh các tin thể thao đáng chú ý khác",
        "title_voice_preset": "primary",
        "spoken_title": "Đó là 25 tin thể thao nổi bật nhất của tuần qua. Tiếp theo đây, mời quý vị cùng điểm nhanh các tin thể thao bên lề đáng chú ý khác.",
        "summary": (
            "Tại đấu trường châu Á, FIFA và AFC đang xem xét phương án dời lịch Asian Cup 2027 sang cuối năm, trong khi đội tuyển Hàn Quốc chính thức bổ nhiệm huấn luyện viên Roberto Moreno làm đối thủ cùng bảng của tuyển Việt Nam. "
            "Ở khu vực Đông Nam Á, giải vô địch Indonesia tối 6 tháng 12 rúng động, vì vụ tuyển thủ Thom Haye của Persib Bandung tố bị ngoại binh đối phương đánh lén trong đường hầm sau trận thắng Persebaya 3-1. "
            "Chuyển sang bóng đá châu Mỹ, siêu sao Lionel Messi cùng Inter Miami sớm dừng bước ở vòng một MLS Cup Playoffs trước Columbus Crew, còn Neymar vượt cột mốc 500 bàn thắng sự nghiệp trong màu áo câu lạc bộ Santos. "
            "Tại giải bóng chày nhà nghề Mỹ MLB, giới chủ chính thức kích hoạt lệnh đình công toàn giải từ đầu tháng 12 vì bất đồng trần lương, đóng băng toàn bộ thị trường chuyển nhượng. "
            "Trên sàn võ thuật và bóng bầu dục, huyền thoại MMA Mirko Cro Cop thông báo tái xuất ở tuổi 52 sau gần tám năm kể từ cơn đột quỵ, trong khi cựu ngôi sao vô địch Super Bowl Haloti Ngata đột ngột qua đời ở tuổi 42. "
            "Quay về bóng đá quốc nội, vòng 11 giải hạng nhất chứng kiến Hưng Yên giữ vững ngôi đầu với 26 điểm, còn Becamex TP.HCM giành thắng lợi trong ngày vinh danh Việt Cường và Minh Khoa cán mốc hơn 100 trận ra sân. "
            "Trong khi đó, làng cờ tướng đỉnh cao chuẩn bị thử nghiệm thể thức hòa đen thắng, vốn có lợi cho quân đi hậu của các kỳ thủ Việt Nam như Lại Lý Huynh. "
            "Khép lại bản tin, tài năng trẻ 19 tuổi Đậu Nguyễn Quỳnh Anh quyết định chia tay bóng đá nữ TP.HCM để tập trung cho con đường học vấn."
        ),
        "source": "BBC Sport / The Guardian / ESPN / VnExpress / Tuổi Trẻ / Thanh Niên",
        "news_source": "TỔNG HỢP QUỐC TẾ & VIỆT NAM",
        "credit": "FIFA / Getty Images / Tuổi Trẻ / VnExpress",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_local("03.12.2026/images/Tin_04_1.jpg"), _url(VNE_THOM_HAYE)], "FIFA / VnExpress", "Tổng hợp các tin thể thao đáng chú ý khác trong tuần"),
            _slot("sentence", 1, [_local("04.12.2026/images/Tin_19_1.jpg"), _local("03.12.2026/images/Tin_04_2.jpg")], "Yonhap / FIFA", "Hàn Quốc bổ nhiệm HLV Roberto Moreno và đề xuất dời Asian Cup 2027"),
            _slot("sentence", 2, [_url(VNE_THOM_HAYE), _ddgs("Persib Bandung Indonesia football stadium")], "VnExpress", "Tuyển thủ Indonesia Thom Haye bị tấn công trong đường hầm tối 06/12"),
            _slot("sentence", 3, [_local("01.12.2026/images/Tin_19_1.jpg"), _local("01.12.2026/images/Tin_15_1.jpg")], "The Guardian / Getty Images", "Messi dừng bước sớm ở MLS Cup và Neymar vượt mốc 500 bàn"),
            _slot("sentence", 4, [_local("02.12.2026/images/Tin_20_1.jpg"), _local("02.12.2026/images/Tin_20_2.jpg")], "ESPN", "Giải bóng chày nhà nghề Mỹ MLB chính thức đình công toàn giải"),
            _slot("sentence", 5, [_local("03.12.2026/images/Tin_25_1.jpg"), _local("02.12.2026/images/Tin_23_1.jpg")], "BBC Sport / ESPN", "Mirko Cro Cop tái xuất ở tuổi 52 và tưởng niệm Haloti Ngata"),
            _slot("sentence", 6, [_local("06.12.2026/images/Tin_20_1.jpg"), _ddgs("Becamex Binh Duong V-League Vietnam football")], "VPF / Tuổi Trẻ", "Hưng Yên dẫn đầu giải hạng nhất, Becamex TP.HCM vinh danh Việt Cường và Minh Khoa"),
            _slot("sentence", 7, [_url(TT_LAI_LY_HUYNH), _local("02.12.2026/images/Tin_09_1.jpg")], "YCWB / Tuổi Trẻ", "Làng cờ tướng thử nghiệm thể thức mới và Quỳnh Anh chia tay bóng đá nữ"),
        ],
    },
]
