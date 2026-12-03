# -*- coding: utf-8 -*-
"""
prepare_doc_mu_pochettino.py — Tạo kịch bản & kiểm chuẩn dữ liệu cho Video Chuyên Đề 16:9 (~10 phút)
"Dù MU đang khủng hoảng 105 năm dưới thời Pochettino, nhưng quá khứ huy hoàng ra sao?"
Lưu đầu ra tại: outputs/Orther/03.12.2026_MU_Pochettino/
"""

from __future__ import annotations

import json
import os
import re
import shutil
import sys
from pathlib import Path

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "core"))

DAY_STR = "03.12.2026_MU_Pochettino"
OUT_DIR = ROOT / "outputs" / "Orther" / DAY_STR
IMAGES_DIR = OUT_DIR / "images"
QA_DIR = OUT_DIR / "qa"

# Xóa 2 ảnh độ phân giải thấp không sử dụng
for small_fn in ("ryan_giggs.jpg", "david_beckham.jpg"):
    sp = IMAGES_DIR / small_fn
    if sp.exists():
        trash = Path.home() / ".Trash" / f"{small_fn}_lowres"
        shutil.move(str(sp), str(trash))

# Bảng màu Dark Mode đã được validate bằng `.agents/skills/dataviz/scripts/validate_palette.js`
# Pass 5/5 checks trên surface #070B14 (OKLab CVD ΔE >= 8.4, Normal ΔE >= 19.7)
BAR_RACE_SERIES = [
    {
        "name": "Man Utd",
        "color": "#e66767",
        "values": [
            {"year": 1950, "val": 2}, {"year": 1957, "val": 5}, {"year": 1967, "val": 7},
            {"year": 1992, "val": 7}, {"year": 1996, "val": 10}, {"year": 2001, "val": 14},
            {"year": 2009, "val": 18}, {"year": 2011, "val": 19}, {"year": 2013, "val": 20},
            {"year": 2026, "val": 20},
        ],
    },
    {
        "name": "Liverpool",
        "color": "#199e70",
        "values": [
            {"year": 1950, "val": 5}, {"year": 1966, "val": 7}, {"year": 1979, "val": 11},
            {"year": 1984, "val": 15}, {"year": 1990, "val": 18}, {"year": 2019, "val": 18},
            {"year": 2020, "val": 19}, {"year": 2025, "val": 20}, {"year": 2026, "val": 20},
        ],
    },
    {
        "name": "Arsenal",
        "color": "#c98500",
        "values": [
            {"year": 1950, "val": 6}, {"year": 1953, "val": 7}, {"year": 1971, "val": 8},
            {"year": 1991, "val": 10}, {"year": 1998, "val": 11}, {"year": 2004, "val": 13},
            {"year": 2026, "val": 13},
        ],
    },
    {
        "name": "Man City",
        "color": "#3987e5",
        "values": [
            {"year": 1950, "val": 1}, {"year": 1968, "val": 2}, {"year": 2012, "val": 3},
            {"year": 2019, "val": 6}, {"year": 2024, "val": 10}, {"year": 2026, "val": 10},
        ],
    },
    {
        "name": "Everton",
        "color": "#9085e9",
        "values": [
            {"year": 1950, "val": 5}, {"year": 1963, "val": 6}, {"year": 1970, "val": 7},
            {"year": 1987, "val": 9}, {"year": 2026, "val": 9},
        ],
    },
    {
        "name": "Aston Villa",
        "color": "#d55181",
        "values": [
            {"year": 1950, "val": 6}, {"year": 1981, "val": 7}, {"year": 2026, "val": 7},
        ],
    },
]

DOCUMENTARY_SPEC = {
    "day": DAY_STR,
    "out_video_name": "MU-Di-San-Huy-Hoang-Va-Ky-Luc-105-Nam-Pochettino-3.mp4",
    "bgm": "bgm_editorial_4_investigative.mp3",
    "append_outro": True,
    "seo": {
        "titles_abc": [
            "MU chạm đáy 105 năm cùng Pochettino: Nhìn lại đế chế 20 lần vô địch Anh",
            "Từ cú ăn ba 1999 đến hạng 19: Vì sao Pochettino bất lực tại Man Utd?",
            "Di sản huy hoàng của Man Utd & bài toán sống còn cho Pochettino",
        ],
        "intro_paragraphs": [
            "Thất bại 1-2 trên sân Newcastle United rạng sáng 3 tháng 12 năm 2026 đẩy Manchester United xuống vị trí thứ 19 trên bảng xếp hạng Ngoại hạng Anh, đồng thời đưa Mauricio Pochettino chạm cột mốc buồn 105 năm.",
            "Nhưng trước khi chìm trong khủng hoảng hiện tại, Quỷ đỏ từng là một trong những thế lực vĩ đại bậc nhất bóng đá thế giới. Hãy cùng Điểm Đọc nhìn lại toàn bộ di sản danh hiệu, các biểu đồ kỷ lục lịch sử, hồ sơ năng lực thực sự của Pochettino và phản ứng từ giới chuyên môn Anh.",
        ],
        "highlight_bullets": [
            "Bối cảnh cú rơi xuống hạng 19 và cột mốc 105 năm từ thời John Chapman năm 1921",
            "Biểu đồ cuộc đua 20 chức vô địch Anh và kỷ nguyên vàng 38 danh hiệu của Sir Alex Ferguson",
            "Từ bộ ba Holy Trinity, cú ăn ba 1999 tới kỷ lục của Rooney, Giggs và Cristiano Ronaldo",
            "Hồ sơ năng lực Mauricio Pochettino qua Tottenham, PSG, Chelsea, tuyển Mỹ và nghịch lý tại Old Trafford",
            "Góc nhìn thẳng thắn từ Gary Neville, Roy Keane, Rio Ferdinand và truyền thông Anh",
        ],
        "sources_line": "📰 Nguồn tham khảo: BBC Sport, Sky Sports, The Guardian, Premier League Archives, FIFA.",
        "hashtags": [
            "#DiemDoc",
            "#DiemDocTheThao",
            "#ManUtd",
            "#ManchesterUnited",
            "#Pochettino",
            "#NgoaiHangAnh",
            "#SirAlexFerguson",
            "#BongDaAnh",
        ],
    },
    "scenes": [
        # ══════════════════════════════════════════════════════════════════════
        # MỞ ĐẦU (~7.5% — ~165 từ)
        # ══════════════════════════════════════════════════════════════════════
        {
            "scene_id": 0,
            "chapter_title": "MỞ ĐẦU • TƯƠNG PHẢN LỊCH SỬ",
            "chapter_tag": "KỶ LỤC 105 NĂM & ĐẾ CHẾ CŨ",
            "chapter_label": "Mở đầu: Từ đáy hạng 19 nhìn về đỉnh cao huy hoàng",
            "beats": [
                {
                    "type": "split_contrast",
                    "center_badge": "1921 VS 1999",
                    "sfx": "sub_drop_boom.mp3",
                    "left": {
                        "image": "images/mu_newcastle_1.jpg",
                        "credit": "SKY SPORTS",
                        "obj_pos": "center 20%",
                        "kicker": "HIỆN TẠI • THÁNG 12/2026",
                        "stat": "105 NĂM",
                        "sub": "Hạng 19 Ngoại hạng Anh • 11 trận liên tiếp không thắng",
                    },
                    "right": {
                        "image": "images/treble_1999.jpg",
                        "credit": "WIKIMEDIA ARCHIVE",
                        "obj_pos": "center 30%",
                        "kicker": "DI SẢN • ĐẾ CHẾ QUỶ ĐỎ",
                        "stat": "20 VĐQG",
                        "sub": "Cú ăn ba 1999 • 3 Champions League • 68 danh hiệu lớn",
                    },
                },
                {
                    "type": "archival_spotlight",
                    "image": "images/mu_newcastle_2.jpg",
                    "credit": "SKY SPORTS",
                    "obj_pos": "center 20%",
                    "zoom_dir": 1,
                    "icon": "alert",
                    "slides": [
                        {"image": "images/mu_newcastle_2.jpg", "credit": "SKY SPORTS", "obj_pos": "center 20%", "zoom_dir": 1},
                        {"image": "images/st_james_park.jpg", "credit": "WIKIMEDIA COMMONS", "obj_pos": "center 35%", "zoom_dir": -1},
                        {"image": "images/mu_newcastle_3.jpg", "credit": "SKY SPORTS", "obj_pos": "center 20%", "zoom_dir": 1},
                    ],
                    "kicker": "ĐÊM ST JAMES' PARK",
                    "title": "Thất bại trước Newcastle và dấu hỏi lớn tại Old Trafford",
                    "stat_big": "1 - 2",
                    "stat_label": "Trận thua thứ 3 liên tiếp mở màn triều đại Pochettino",
                },
            ],
            "segments": [
                {
                    "beat": 0,
                    "speaker": "primary",
                    "text": "Dù MU đang trong giai đoạn đen tối bậc nhất lịch sử hiện đại, nhưng đây cũng là một trong những đội bóng huy hoàng và giàu thành tích nhất thế giới.",
                },
                {
                    "beat": 0,
                    "speaker": "primary",
                    "text": "Rạng sáng 3 tháng 12 năm 2026, thất bại 1-2 trước Newcastle United đã xô đẩy Quỷ đỏ xuống vị trí thứ 19, nối dài chuỗi 11 trận liên tiếp không biết mùi chiến thắng.",
                },
                {
                    "beat": 1,
                    "speaker": "primary",
                    "text": "Với 3 trận toàn thua đầu tiên tại Ngoại hạng Anh, Mauricio Pochettino trở thành huấn luyện viên đầu tiên của câu lạc bộ, sau 105 năm chạm kỷ lục buồn này.",
                },
                {
                    "beat": 1,
                    "speaker": "primary",
                    "text": "Lần gần nhất một thuyền trưởng Manchester United thua cả ba trận mở màn giải vô địch quốc gia, là từ thời John Chapman vào năm 1921.",
                },
                {
                    "beat": 1,
                    "speaker": "primary",
                    "text": "Để hiểu vì sao cú trượt dốc ấy gây chấn động khắp thế giới, chúng ta hãy đặt thực tại khắc nghiệt hôm nay cạnh những trang sử vàng mà câu lạc bộ từng viết nên.",
                },
                {
                    "beat": 1,
                    "speaker": "primary",
                    "text": "Bởi đằng sau vị trí áp chót đáng báo động lúc này, là cả một gia tài danh hiệu đồ sộ hiếm có trong lịch sử bóng đá châu Âu.",
                },
            ],
        },
        # ══════════════════════════════════════════════════════════════════════
        # CHƯƠNG 1 (~14% — ~310 từ): TỪ TRO TÀN MUNICH ĐẾN ĐỈNH CHÂU ÂU
        # ══════════════════════════════════════════════════════════════════════
        {
            "scene_id": 1,
            "chapter_title": "CHƯƠNG 01 • NỀN MÓNG BUSBY",
            "chapter_tag": "NỀN MÓNG DI SẢN",
            "chapter_label": "Chương 1: Từ thảm họa Munich đến đỉnh cao châu Âu 1968",
            "beats": [
                {
                    "type": "era_timeline",
                    "eyebrow": "NHỮNG CỘT MỐC KHAI PHÁ",
                    "title": "Kỷ nguyên Sir Matt Busby & bản sắc bất diệt",
                    "image": "images/munich_clock.jpg",
                    "credit": "WIKIMEDIA COMMONS",
                    "obj_pos": "center center",
                    "slides": [
                        {"image": "images/munich_clock.jpg", "credit": "WIKIMEDIA COMMONS", "obj_pos": "center center", "zoom_dir": 1},
                        {"image": "images/stretford_end.jpg", "credit": "WIKIMEDIA COMMONS", "obj_pos": "center 40%", "zoom_dir": -1},
                    ],
                    "nodes": [
                        {"year": "1945", "label": "Sir Matt Busby tiếp quản, xây dựng triết lý trẻ hóa và tấn công"},
                        {"year": "1958", "label": "Thảm họa hàng không Munich cướp đi thế hệ Busby Babes"},
                        {"year": "1968", "label": "Đội bóng Anh đầu tiên vô địch Cúp C1 châu Âu tại Wembley"},
                        {"year": "1937–2026", "label": "Chuỗi hơn 4000 trận liên tiếp dùng cầu thủ trưởng thành từ học viện"},
                    ],
                    "cards": [
                        {"stat": "1968", "title": "Vô địch Cúp C1", "detail": "Thắng Benfica 4-1 sau hiệp phụ", "icon": "trophy"},
                        {"stat": "3 QBV", "title": "Holy Trinity", "detail": "Law 1964 • Charlton 1966 • Best 1968", "icon": "award"},
                        {"stat": "4000+", "title": "Trận học viện", "detail": "Di sản trẻ không CLB nào sánh kịp", "icon": "flame"},
                    ],
                },
                {
                    "type": "archival_spotlight",
                    "image": "images/sir_matt_busby_statue.jpg",
                    "credit": "WIKIMEDIA COMMONS",
                    "obj_pos": "center 20%",
                    "zoom_dir": 1,
                    "icon": "shield",
                    "slides": [
                        {"image": "images/sir_matt_busby_statue.jpg", "credit": "WIKIMEDIA COMMONS", "obj_pos": "center 20%", "zoom_dir": 1},
                        {"image": "images/wembley_stadium.jpg", "credit": "WIKIMEDIA COMMONS", "obj_pos": "center 35%", "zoom_dir": -1},
                    ],
                    "kicker": "KIẾN TRÚC SƯ VĨ ĐẠI ĐẦU TIÊN",
                    "title": "Sir Matt Busby và phép màu hồi sinh sau thảm kịch Munich",
                    "stat_big": "10 NĂM",
                    "stat_label": "Thời gian tái thiết để chạm tay vào chiếc cúp C1 đầu tiên của nước Anh",
                },
                {
                    "type": "archival_spotlight",
                    "image": "images/holy_trinity_statue.jpg",
                    "credit": "WIKIMEDIA COMMONS",
                    "obj_pos": "center 25%",
                    "zoom_dir": -1,
                    "icon": "star",
                    "slides": [
                        {"image": "images/holy_trinity_statue.jpg", "credit": "WIKIMEDIA COMMONS", "obj_pos": "center 25%", "zoom_dir": -1},
                        {"image": "images/george_best.jpg", "credit": "WIKIMEDIA ARCHIVE", "obj_pos": "center 18%", "zoom_dir": 1, "is_portrait": True},
                        {"image": "images/sir_matt_busby_statue.jpg", "credit": "WIKIMEDIA COMMONS", "obj_pos": "center 20%", "zoom_dir": -1},
                    ],
                    "kicker": "BỘ BA THÁNH THẦN",
                    "title": "George Best, Denis Law và Sir Bobby Charlton",
                    "stat_big": "665",
                    "stat_label": "Tổng số bàn thắng của bộ ba Quả bóng vàng trong màu áo đỏ",
                },
            ],
            "segments": [
                {
                    "beat": 0,
                    "speaker": "primary",
                    "text": "Hành trình vĩ đại của Manchester United không bắt đầu từ những hợp đồng bom tấn, mà từ ý chí hồi sinh phi thường của huấn luyện viên huyền thoại Sir Matt Busby.",
                },
                {
                    "beat": 0,
                    "speaker": "primary",
                    "text": "Tiếp quản đội bóng từ năm 1945, ông kiên định xây dựng bản sắc tấn công cống hiến, đặt niềm tin tuyệt đối vào những cầu thủ trẻ do chính câu lạc bộ đào tạo.",
                },
                {
                    "beat": 0,
                    "speaker": "secondary",
                    "text": "Tính từ năm 1937 tới tận cuối năm 2026, Manchester United vẫn duy trì chuỗi hơn 4000 trận liên tiếp luôn có cầu thủ trưởng thành từ học viện trong danh sách thi đấu.",
                },
                {
                    "beat": 1,
                    "speaker": "primary",
                    "text": "Thử thách tàn khốc nhất giáng xuống vào tháng 2 năm 1958, khi thảm họa hàng không Munich cướp đi sinh mạng tám cầu thủ tài hoa thuộc thế hệ Busby Babes.",
                },
                {
                    "beat": 1,
                    "speaker": "primary",
                    "text": "Giữa đống tro tàn và nỗi đau tưởng chừng không thể gượng dậy, Sir Matt Busby thoát khỏi cửa tử, rồi từng bước xây lại đội bóng từ con số không.",
                },
                {
                    "beat": 1,
                    "speaker": "primary",
                    "text": "Đúng mười năm sau bi kịch, vào năm 1968, Quỷ đỏ đánh bại Benfica 4-1 sau hiệp phụ tại Wembley, trở thành đội bóng Anh đầu tiên vô địch Cúp C1 châu Âu.",
                },
                {
                    "beat": 2,
                    "speaker": "primary",
                    "text": "Đứng sau chiến tích lịch sử ấy là bộ ba biểu tượng đứng sừng sững trước khán đài Old Trafford hôm nay, Sir Bobby Charlton, Denis Law và George Best.",
                },
                {
                    "beat": 2,
                    "speaker": "primary",
                    "text": "Cả ba huyền thoại đều giành Quả bóng vàng châu Âu trong thập niên 1960, đóng góp tổng cộng 665 bàn thắng trong màu áo đỏ cho Manchester United.",
                },
                {
                    "beat": 2,
                    "speaker": "primary",
                    "text": "Di sản ấy định hình trọn vẹn DNA của câu lạc bộ, đó là lối chơi phóng khoáng, tinh thần không bỏ cuộc và niềm tự hào về lò đào tạo trẻ.",
                },
                {
                    "beat": 2,
                    "speaker": "primary",
                    "text": "Từ Nobby Stiles đến Duncan Edwards, từng thế hệ Busby Babes đã gieo vào lòng người hâm mộ niềm tin rằng, Quỷ đỏ luôn biết cách đứng dậy từ vực sâu.",
                },
                {
                    "beat": 2,
                    "speaker": "primary",
                    "text": "Và chính nền tảng tinh thần bất khuất từ thập niên 1960 đó, đã trở thành điểm tựa để câu lạc bộ bước vào kỷ nguyên rực rỡ nhất cuối thế kỷ 20.",
                },
            ],
        },
        # ══════════════════════════════════════════════════════════════════════
        # CHƯƠNG 2 (~16% — ~340 từ): BAR CHART RACE & ĐẾ CHẾ SIR ALEX FERGUSON
        # ══════════════════════════════════════════════════════════════════════
        {
            "scene_id": 2,
            "chapter_title": "CHƯƠNG 02 • ĐẾ CHẾ SIR ALEX",
            "chapter_tag": "KỶ NGUYÊN VÀNG",
            "chapter_label": "Chương 2: Biểu đồ cuộc đua 20 danh hiệu Anh & triều đại Ferguson",
            "beats": [
                {
                    "type": "bar_chart_race",
                    "title": "Cuộc đua Vô địch Quốc gia Anh (1950 – 2026)",
                    "subtitle": "Cú bứt tốc vĩ đại đưa Manchester United vượt qua mọi đối thủ truyền kiếp",
                    "start_year": 1950,
                    "end_year": 2026,
                    "unit": "Chức vô địch",
                    "note": "Thống kê tổng hợp First Division và kỷ nguyên Premier League tới năm 2026",
                    "credit": "PREMIER LEAGUE ARCHIVES",
                    "sfx": "bell_ping_highlight.mp3",
                    "series": BAR_RACE_SERIES,
                },
                {
                    "type": "archival_spotlight",
                    "image": "images/sir_alex_ferguson.jpg",
                    "credit": "WIKIMEDIA COMMONS",
                    "obj_pos": "center 18%",
                    "zoom_dir": 1,
                    "icon": "trophy",
                    "slides": [
                        {"image": "images/sir_alex_ferguson.jpg", "credit": "WIKIMEDIA COMMONS", "obj_pos": "center 18%", "zoom_dir": 1, "is_portrait": True},
                        {"image": "images/sir_alex_statue_ot.jpg", "credit": "WIKIMEDIA COMMONS", "obj_pos": "center 20%", "zoom_dir": -1, "is_portrait": True},
                        {"image": "images/old_trafford_gold.jpg", "credit": "WIKIMEDIA COMMONS", "obj_pos": "center 40%", "zoom_dir": 1},
                    ],
                    "kicker": "HUẤN LUYỆN VIÊN VĨ ĐẠI NHẤT",
                    "title": "Sir Alex Ferguson: 26 năm biến nỗi ám ảnh thành ngôi vương",
                    "stat_big": "38 CÚP",
                    "stat_label": "13 Premier League • 2 Champions League • 5 FA Cup dưới thời Ông",
                },
                {
                    "type": "archival_spotlight",
                    "image": "images/old_trafford_gold.jpg",
                    "credit": "WIKIMEDIA COMMONS",
                    "obj_pos": "center 40%",
                    "zoom_dir": -1,
                    "icon": "star",
                    "slides": [
                        {"image": "images/paul_scholes.jpg", "credit": "WIKIMEDIA COMMONS", "obj_pos": "center 15%", "zoom_dir": 1, "is_portrait": True},
                        {"image": "images/stretford_end.jpg", "credit": "WIKIMEDIA COMMONS", "obj_pos": "center 40%", "zoom_dir": -1},
                        {"image": "images/old_trafford_gold.jpg", "credit": "WIKIMEDIA COMMONS", "obj_pos": "center 40%", "zoom_dir": 1},
                    ],
                    "kicker": "NHỮNG NGƯỜI ĐẶT VIÊN GẠCH",
                    "title": "Từ chất xúc tác Eric Cantona đến Thế hệ vàng 1992",
                    "stat_big": "1992",
                    "stat_label": "Giggs, Scholes, Beckham, anh em nhà Neville và thủ lĩnh Roy Keane",
                },
            ],
            "segments": [
                {
                    "beat": 0,
                    "speaker": "primary",
                    "text": "Hãy nhìn vào biểu đồ cuộc đua danh hiệu vô địch quốc gia Anh suốt hơn bảy thập kỷ, nơi từng chứng kiến cách biệt tưởng như không thể san lấp.",
                },
                {
                    "beat": 0,
                    "speaker": "primary",
                    "text": "Vào năm 1990, Liverpool đứng vững ở đỉnh cao với 18 lần đăng quang, trong khi Manchester United mới có vỏn vẹn 7 chiếc cúp sau 26 năm trắng tay.",
                },
                {
                    "beat": 0,
                    "speaker": "primary",
                    "text": "Khi kỷ nguyên Ngoại hạng Anh ra đời năm 1992, ít ai tin đội bóng áo đỏ có thể lật đổ thế độc tôn của kình địch vùng Merseyside.",
                },
                {
                    "beat": 0,
                    "speaker": "primary",
                    "text": "Nhưng chỉ trong hai thập niên dưới bàn tay Sir Alex Ferguson, đường đua đảo chiều ngoạn mục, khi Quỷ đỏ gom thêm 13 chức vô địch Ngoại hạng Anh.",
                },
                {
                    "beat": 1,
                    "speaker": "primary",
                    "text": "Con số 20 lần vô địch nước Anh chính thức đưa đội chủ sân Old Trafford vượt mặt Liverpool năm 2011, và tiếp tục củng cố ngôi vương năm 2013.",
                },
                {
                    "beat": 1,
                    "speaker": "primary",
                    "text": "Tổng cộng 38 danh hiệu lớn nhỏ trong 26 năm cầm quân, giúp Sir Alex Ferguson trở thành chuẩn mực bất khả xâm phạm của bóng đá hiện đại.",
                },
                {
                    "beat": 1,
                    "speaker": "primary",
                    "text": "Ông không chỉ xây một đội hình mạnh, mà còn tái thiết tới bốn thế hệ cầu thủ chiến thắng liên tiếp mà vẫn giữ nguyên khát khao.",
                },
                {
                    "beat": 2,
                    "speaker": "primary",
                    "text": "Để làm nên cuộc lật đổ ấy, bước ngoặt đầu tiên đến từ bản hợp đồng mang tên Eric Cantona, ngôi sao thổi bùng sự tự tin ở Old Trafford.",
                },
                {
                    "beat": 2,
                    "speaker": "primary",
                    "text": "Song hành cùng chất nghệ sĩ của Cantona là tinh thần thép không khoan nhượng nơi thủ quân Roy Keane, kết hợp với thế hệ vàng 1992.",
                },
                {
                    "beat": 2,
                    "speaker": "primary",
                    "text": "Những cái tên như Ryan Giggs, Paul Scholes, David Beckham, Gary Neville và Nicky Butt trở thành xương sống, giúp câu lạc bộ thống trị suốt nhiều năm.",
                },
                {
                    "beat": 2,
                    "speaker": "primary",
                    "text": "Không dừng lại ở giải quốc nội, sự kết hợp giữa kinh nghiệm và sức trẻ ấy đã biến Old Trafford thành pháo đài bất khả chiến bại, nơi mọi đối thủ lớn đều phải e dè.",
                },
                {
                    "beat": 2,
                    "speaker": "primary",
                    "text": "Từ mùa giải 1992-1993 mở màn cho kỷ nguyên mới, Manchester United liên tiếp thiết lập những tiêu chuẩn mới về tốc độ, bản lĩnh và chiều sâu đội hình.",
                },
            ],
        },
        # ══════════════════════════════════════════════════════════════════════
        # CHƯƠNG 3 (~15% — ~320 từ): CÚ ĂN BA 1999 & TỦ CÚP ĐỒ SỘ
        # ══════════════════════════════════════════════════════════════════════
        {
            "scene_id": 3,
            "chapter_title": "CHƯƠNG 03 • CÚ ĂN BA & TỦ CÚP",
            "chapter_tag": "ĐỈNH CAO CHÂU ÂU",
            "chapter_label": "Chương 3: Đêm Camp Nou 1999 và bộ sưu tập 68 danh hiệu",
            "beats": [
                {
                    "type": "archival_spotlight",
                    "image": "images/treble_1999.jpg",
                    "credit": "WIKIMEDIA ARCHIVE",
                    "obj_pos": "center 35%",
                    "zoom_dir": 1,
                    "icon": "trophy",
                    "slides": [
                        {"image": "images/treble_1999.jpg", "credit": "WIKIMEDIA ARCHIVE", "obj_pos": "center 35%", "zoom_dir": 1},
                        {"image": "images/camp_nou_stadium.jpg", "credit": "WIKIMEDIA COMMONS", "obj_pos": "center 40%", "zoom_dir": -1},
                        {"image": "images/ucl_trophy_hands.jpg", "credit": "WIKIMEDIA COMMONS", "obj_pos": "center 25%", "zoom_dir": 1, "is_portrait": True},
                    ],
                    "kicker": "ĐỈNH CAO CAMP NOU • 26/05/1999",
                    "title": "102 giây điên rồ hoàn tất Cú ăn ba vĩ đại nhất lịch sử",
                    "stat_big": "90+1' & 90+3'",
                    "stat_label": "Sheringham và Solskjær ngược dòng hạ Bayern Munich 2-1",
                },
                {
                    "type": "trophy_cabinet",
                    "image": "images/premier_league_trophy.jpg",
                    "credit": "WIKIMEDIA COMMONS",
                    "obj_pos": "center 20%",
                    "sfx": "chimes_reveal.mp3",
                    "slides": [
                        {"image": "images/premier_league_trophy.jpg", "credit": "WIKIMEDIA COMMONS", "obj_pos": "center 20%", "zoom_dir": 1},
                        {"image": "images/ucl_trophy_hands.jpg", "credit": "WIKIMEDIA COMMONS", "obj_pos": "center 25%", "zoom_dir": -1, "is_portrait": True},
                        {"image": "images/wembley_stadium.jpg", "credit": "WIKIMEDIA COMMONS", "obj_pos": "center 35%", "zoom_dir": 1},
                    ],
                    "spotlight": {
                        "badge": "ĐẾ CHẾ DANH HIỆU",
                        "title": "Tủ cúp đồ sộ bậc nhất xứ sở sương mù",
                        "desc": "Hơn nửa thế kỷ duy trì vị thế ông lớn giàu thành tích hàng đầu nước Anh",
                    },
                    "items": [
                        {"count": 20, "suffix": "", "label": "Vô địch nước Anh", "sub": "Đồng kỷ lục mọi thời đại"},
                        {"count": 13, "suffix": "", "label": "Premier League", "sub": "Kỷ lục vô đối từ 1992"},
                        {"count": 3, "suffix": "", "label": "Champions League", "sub": "1968 • 1999 • 2008"},
                        {"count": 13, "suffix": "", "label": "FA Cup", "sub": "Truyền thống lâu đời"},
                        {"count": 6, "suffix": "", "label": "Cúp Liên đoàn", "sub": "Bản lĩnh đấu cúp"},
                        {"count": 21, "suffix": "", "label": "Siêu cúp Anh", "sub": "Nhiều nhất lịch sử"},
                    ],
                },
            ],
            "segments": [
                {
                    "beat": 0,
                    "speaker": "primary",
                    "text": "Nhắc tới bản sắc không bao giờ bỏ cuộc của Quỷ đỏ, cả thế giới vẫn rùng mình mỗi khi nhớ lại đêm chung kết Champions League năm 1999.",
                },
                {
                    "beat": 0,
                    "speaker": "primary",
                    "text": "Tại sân Camp Nou hôm đó, Manchester United chơi lép vế và bị Bayern Munich dẫn bàn suốt từ phút thứ 6 cho đến tận phút thứ 90.",
                },
                {
                    "beat": 0,
                    "speaker": "primary",
                    "text": "Nhưng chỉ trong 102 giây bù giờ điên rồ, hai cầu thủ dự bị là Teddy Sheringham và Ole Gunnar Solskjær lần lượt ghi bàn để đảo ngược hoàn toàn cục diện.",
                },
                {
                    "beat": 0,
                    "speaker": "primary",
                    "text": "Chiến thắng 2-1 biến Manchester United thành câu lạc bộ Anh đầu tiên đoạt cú ăn ba trong một mùa giải, gồm Ngoại hạng Anh, FA Cup và Champions League.",
                },
                {
                    "beat": 1,
                    "speaker": "primary",
                    "text": "Khoảnh khắc ấy không phải phép màu ngẫu nhiên, mà là kết tinh của cả một cỗ máy chinh phục danh hiệu đồ sộ nhất xứ sở sương mù.",
                },
                {
                    "beat": 1,
                    "speaker": "secondary",
                    "text": "Nhìn toàn cảnh tủ cúp truyền thống, Quỷ đỏ sở hữu 20 lần vô địch Anh, 13 Premier League, 3 Champions League, 13 FA Cup, 6 Cúp Liên đoàn và 21 Siêu cúp Anh.",
                },
                {
                    "beat": 1,
                    "speaker": "primary",
                    "text": "Tính thêm Europa League, UEFA Cup Winners' Cup và FIFA Club World Cup, đội bóng này đã mang về hơn 68 danh hiệu chính thức lớn nhỏ.",
                },
                {
                    "beat": 1,
                    "speaker": "primary",
                    "text": "Từ những danh hiệu ấy, hàng loạt trận ngược dòng phút cuối mang thương hiệu Fergie Time, trở thành nỗi ám ảnh thường trực với mọi đối thủ châu Âu.",
                },
                {
                    "beat": 1,
                    "speaker": "primary",
                    "text": "Không chỉ thống trị sân cỏ, Manchester United còn vươn mình thành thương hiệu thể thao toàn cầu, dẫn đầu doanh thu thương mại thế giới suốt nhiều thập kỷ.",
                },
                {
                    "beat": 1,
                    "speaker": "primary",
                    "text": "Mỗi bước chạy tại Old Trafford khi ấy đều mang sức nặng của kỳ vọng vô địch, chứ chưa bao giờ tồn tại khái niệm hài lòng với nửa dưới bảng xếp hạng.",
                },
                {
                    "beat": 1,
                    "speaker": "primary",
                    "text": "Trong giai đoạn rực rỡ đó, hàng tiền đạo với Dwight Yorke, Andy Cole, Ruud van Nistelrooy rồi Robin van Persie thay nhau bùng nổ, ghi dấu những mùa giải huyền thoại.",
                },
                {
                    "beat": 1,
                    "speaker": "primary",
                    "text": "Bất cứ danh hiệu nào tại nước Anh hay châu Âu, Manchester United khi ấy đều bước vào với tâm thế của kẻ chinh phục số một.",
                },
            ],
        },
        # ══════════════════════════════════════════════════════════════════════
        # CHƯƠNG 4 (~15% — ~320 từ): CỘT MỐC CÁ NHÂN & ĐỈNH CAO MOSCOW 2008
        # ══════════════════════════════════════════════════════════════════════
        {
            "scene_id": 4,
            "chapter_title": "CHƯƠNG 04 • CỘT MỐC CÁ NHÂN",
            "chapter_tag": "BIỂU TƯỢNG LỊCH SỬ",
            "chapter_label": "Chương 4: Rooney, Giggs, Ronaldo và đỉnh cao Moscow 2008",
            "beats": [
                {
                    "type": "milestone_bars",
                    "title": "Những tượng đài định hình kỷ lục câu lạc bộ",
                    "subtitle": "Thống kê ghi bàn lịch sử và những kỷ lục cá nhân khó phá vỡ tại Old Trafford",
                    "image": "images/wayne_rooney.jpg",
                    "credit": "WIKIMEDIA COMMONS",
                    "obj_pos": "center 12%",
                    "slides": [
                        {"image": "images/wayne_rooney.jpg", "credit": "WIKIMEDIA COMMONS", "obj_pos": "center 12%", "zoom_dir": 1},
                        {"image": "images/paul_scholes.jpg", "credit": "WIKIMEDIA COMMONS", "obj_pos": "center 15%", "zoom_dir": -1, "is_portrait": True},
                        {"image": "images/george_best.jpg", "credit": "WIKIMEDIA ARCHIVE", "obj_pos": "center 18%", "zoom_dir": 1, "is_portrait": True},
                    ],
                    "bars": [
                        {"name": "Wayne Rooney", "meta": "(2004–2017 • Chân sút số 1)", "value": 253, "max": 265, "color": "#e66767", "display": "253 bàn"},
                        {"name": "Sir Bobby Charlton", "meta": "(1956–1973 • Biểu tượng)", "value": 249, "max": 265, "color": "#c98500", "display": "249 bàn"},
                        {"name": "Denis Law", "meta": "(1962–1973 • Vua dội bom)", "value": 237, "max": 265, "color": "#3987e5", "display": "237 bàn"},
                        {"name": "Jack Rowley", "meta": "(1937–1955 • Tiền bối)", "value": 211, "max": 265, "color": "#199e70", "display": "211 bàn"},
                        {"name": "Cristiano Ronaldo", "meta": "(Hai giai đoạn tại CLB)", "value": 145, "max": 265, "color": "#9085e9", "display": "145 bàn"},
                    ],
                    "spotlight_cards": [
                        {"kicker": "KỶ LỤC RA SÂN", "value": "963 TRẬN", "desc": "Ryan Giggs • Cống hiến trọn sự nghiệp 24 mùa giải"},
                        {"kicker": "ĐỈNH CAO 2007–08", "value": "42 BÀN", "desc": "Cristiano Ronaldo đoạt Quả bóng vàng 2008 tại MU"},
                    ],
                },
                {
                    "type": "archival_spotlight",
                    "image": "images/cristiano_ronaldo_2008.jpg",
                    "credit": "WIKIMEDIA COMMONS",
                    "obj_pos": "center 20%",
                    "zoom_dir": 1,
                    "icon": "award",
                    "slides": [
                        {"image": "images/cristiano_ronaldo_2008.jpg", "credit": "WIKIMEDIA COMMONS", "obj_pos": "center 20%", "zoom_dir": 1},
                        {"image": "images/ucl_2008_moscow.jpg", "credit": "WIKIMEDIA COMMONS", "obj_pos": "center 40%", "zoom_dir": -1},
                    ],
                    "kicker": "CHUNG KẾT MOSCOW 2008",
                    "title": "Thế hệ thống trị châu Âu giai đoạn 2007 – 2011",
                    "stat_big": "3 CK C1",
                    "stat_label": "Góp mặt ở 3 trận chung kết Champions League chỉ trong 4 năm",
                },
                {
                    "type": "archival_spotlight",
                    "image": "images/ucl_2008_moscow.jpg",
                    "credit": "WIKIMEDIA COMMONS",
                    "obj_pos": "center 40%",
                    "zoom_dir": -1,
                    "icon": "shield",
                    "slides": [
                        {"image": "images/rio_ferdinand.jpg", "credit": "WIKIMEDIA ARCHIVE", "obj_pos": "center 18%", "zoom_dir": 1, "is_portrait": True},
                        {"image": "images/old_trafford_aerial.jpg", "credit": "WIKIMEDIA COMMONS", "obj_pos": "center 35%", "zoom_dir": -1},
                        {"image": "images/stretford_end.jpg", "credit": "WIKIMEDIA COMMONS", "obj_pos": "center 40%", "zoom_dir": 1},
                    ],
                    "kicker": "KHÔNG CHỈ LÀ BÀN THẮNG",
                    "title": "Bệ phóng phòng ngự thép từ Ferdinand, Vidic và Van der Sar",
                    "stat_big": "1311'",
                    "stat_label": "Kỷ lục giữ sạch lưới liên tiếp tại Ngoại hạng Anh mùa 2008–09",
                },
            ],
            "segments": [
                {
                    "beat": 0,
                    "speaker": "primary",
                    "text": "Đằng sau những chiếc cúp bạc là các siêu sao, những người biến tên tuổi mình thành thước đo vĩnh cửu tại Nhà hát của những giấc mơ.",
                },
                {
                    "beat": 0,
                    "speaker": "secondary",
                    "text": "Trên bảng vàng ghi bàn mọi thời đại, Wayne Rooney dẫn đầu với 253 pha lập công, xếp ngay trên Sir Bobby Charlton 249 bàn và Denis Law 237 bàn.",
                },
                {
                    "beat": 0,
                    "speaker": "secondary",
                    "text": "Ở cột mốc bền bỉ, Ryan Giggs chạm ngưỡng không tưởng 963 lần ra sân, còn Cristiano Ronaldo bùng nổ 42 bàn mùa 2007-2008 để giành Quả bóng vàng.",
                },
                {
                    "beat": 0,
                    "speaker": "primary",
                    "text": "Đó là thế hệ cầu thủ vừa sở hữu phẩm chất thiên tài cá nhân, vừa đặt lợi ích tập thể lên trên cái tôi trong phòng thay đồ.",
                },
                {
                    "beat": 1,
                    "speaker": "primary",
                    "text": "Giai đoạn 2007 tới 2011 đánh dấu đỉnh cao toàn cầu của Manchester United, với ba chức vô địch Ngoại hạng Anh liên tiếp và ba trận chung kết C1 trong bốn năm.",
                },
                {
                    "beat": 1,
                    "speaker": "primary",
                    "text": "Tại chung kết Champions League năm 2008 ở Moscow, Cristiano Ronaldo đánh đầu mở tỷ số trước Chelsea, rồi cùng Quỷ đỏ bước lên ngôi vô địch sau loạt luân lưu.",
                },
                {
                    "beat": 1,
                    "speaker": "primary",
                    "text": "Bên cạnh Ronaldo là cặp tiền đạo Wayne Rooney và Carlos Tevez bùng nổ, cùng nhạc trưởng Paul Scholes điều tiết nhịp độ bằng những đường chuyền dài chuẩn xác.",
                },
                {
                    "beat": 2,
                    "speaker": "primary",
                    "text": "Không thể bỏ qua bộ đôi trung vệ Rio Ferdinand và Nemanja Vidic cùng thủ môn Edwin van der Sar, tạo nên kỷ lục 1311 phút giữ sạch lưới liên tiếp.",
                },
                {
                    "beat": 2,
                    "speaker": "primary",
                    "text": "Trong hơn một nghìn ba trăm phút ấy, hàng thủ áo đỏ biến mọi sân đấu tại xứ sương mù thành pháo đài vững chắc, khép lại bằng chức vô địch thuyết phục.",
                },
                {
                    "beat": 2,
                    "speaker": "primary",
                    "text": "Những con số biết nói ấy chính là lý do khiến người hâm mộ toàn cầu càng đau lòng, khi chứng kiến đội bóng trượt dài suốt nhiều năm hậu kỷ nguyên Ferguson.",
                },
                {
                    "beat": 2,
                    "speaker": "primary",
                    "text": "Trong khung gỗ, những huyền thoại như Peter Schmeichel rồi Edwin van der Sar, đều góp phần tạo nên hai thế hệ vô địch châu Âu cách nhau gần một thập kỷ.",
                },
                {
                    "beat": 2,
                    "speaker": "primary",
                    "text": "Chính sự kế thừa liên tục từ huấn luyện viên tới các thủ lĩnh trên sân cỏ, mới giữ cho cỗ máy chiến thắng ấy vận hành trơn tru suốt hơn hai mươi năm.",
                },
            ],
        },
        # ══════════════════════════════════════════════════════════════════════
        # CHƯƠNG 5 (~20% — ~430 từ): HỒ SƠ MAURICIO POCHETTINO
        # ══════════════════════════════════════════════════════════════════════
        {
            "scene_id": 5,
            "chapter_title": "CHƯƠNG 05 • HỒ SƠ POCHETTINO",
            "chapter_tag": "HỒ SƠ HUẤN LUYỆN VIÊN",
            "chapter_label": "Chương 5: Tài năng thực sự của Pochettino và cú rơi tại Old Trafford",
            "beats": [
                {
                    "type": "career_trajectory",
                    "title": "Quỹ đạo sự nghiệp Mauricio Pochettino (2014 – 2026)",
                    "subtitle": "Năng lực đã được kiểm chứng từ Ngoại hạng Anh, PSG tới World Cup 2026 trước khi rơi tự do",
                    "credit": "TRẠM DỪNG SỰ NGHIỆP",
                    "sfx": "whoosh_cinematic_1.mp3",
                    "benchmark": {"value": "105 NĂM", "label": "Kỷ lục buồn John Chapman 1921"},
                    "stops": [
                        {"club": "Tottenham", "period": "2014–2019", "win_pct": 54.3, "note": "Á quân NHA 2016–17 • Chung kết C1 2019"},
                        {"club": "PSG", "period": "2021–2022", "win_pct": 65.5, "note": "Vô địch Ligue 1, Cúp QG & Siêu cúp Pháp"},
                        {"club": "Chelsea", "period": "2023–2024", "win_pct": 51.0, "note": "Tái thiết đội trẻ • CK Cúp Liên đoàn 2024"},
                        {"club": "Tuyển Mỹ", "period": "2024–2026", "win_pct": 61.1, "note": "Thắng 22/36 trận • Vòng 1/8 WC 2026"},
                        {"club": "Man Utd", "period": "11/2026–nay", "win_pct": 0.0, "note": "Toàn thua 3 trận đầu • Rớt hạng 19", "is_crisis": True},
                    ],
                },
                {
                    "type": "archival_spotlight",
                    "image": "images/tottenham_stadium.jpg",
                    "credit": "WIKIMEDIA COMMONS",
                    "obj_pos": "center 40%",
                    "zoom_dir": 1,
                    "icon": "chart",
                    "slides": [
                        {"image": "images/tottenham_stadium.jpg", "credit": "WIKIMEDIA COMMONS", "obj_pos": "center 40%", "zoom_dir": 1},
                        {"image": "images/parc_des_princes.jpg", "credit": "WIKIMEDIA COMMONS", "obj_pos": "center 35%", "zoom_dir": -1},
                        {"image": "images/stamford_bridge.jpg", "credit": "WIKIMEDIA COMMONS", "obj_pos": "center 35%", "zoom_dir": 1},
                        {"image": "images/metlife_stadium.jpg", "credit": "WIKIMEDIA COMMONS", "obj_pos": "center 35%", "zoom_dir": -1},
                    ],
                    "kicker": "DẤU ẤN TOTTENHAM, PSG & TUYỂN MỸ",
                    "title": "Xây dựng tập thể trẻ giàu năng lượng và 3 danh hiệu tại Pháp",
                    "stat_big": "65,5%",
                    "stat_label": "Tỷ lệ thắng cùng PSG và bệ phóng nâng tầm Kane, Son Heung-min",
                },
                {
                    "type": "archival_spotlight",
                    "image": "images/poch_tactics.jpg",
                    "credit": "SKY SPORTS",
                    "obj_pos": "center 20%",
                    "zoom_dir": -1,
                    "icon": "alert",
                    "slides": [
                        {"image": "images/poch_tactics.jpg", "credit": "SKY SPORTS", "obj_pos": "center 20%", "zoom_dir": -1},
                        {"image": "images/poch_match.jpg", "credit": "SKY SPORTS", "obj_pos": "center 18%", "zoom_dir": 1, "is_portrait": True},
                        {"image": "images/mu_newcastle_6.jpg", "credit": "SKY SPORTS", "obj_pos": "center 25%", "zoom_dir": -1},
                    ],
                    "kicker": "ĐIỂM NGHẼN TẠI OLD TRAFFORD",
                    "title": "Triết lý pressing cường độ cao đụng phải đội hình rệu rã giữa mùa",
                    "stat_big": "0 / 9",
                    "stat_label": "Điểm số sau 3 trận gặp Liverpool, Brentford và Newcastle",
                },
            ],
            "segments": [
                {
                    "beat": 0,
                    "speaker": "primary",
                    "text": "Đặt vào bức tranh khủng hoảng hiện tại, Mauricio Pochettino hoàn toàn không phải một nhà cầm quân thiếu thực lực, khi bước chân vào Old Trafford tháng 11 năm 2026.",
                },
                {
                    "beat": 0,
                    "speaker": "primary",
                    "text": "Nhìn lại hồ sơ sự nghiệp hơn một thập kỷ qua, ông từng chứng minh năng lực ở những môi trường khắc nghiệt nhất từ Ngoại hạng Anh, Ligue 1 tới đấu trường World Cup.",
                },
                {
                    "beat": 1,
                    "speaker": "secondary",
                    "text": "Tại Tottenham giai đoạn 2014 đến 2019, ông biến đội bóng tầm trung thành thế lực Top 4, giành ngôi á quân Ngoại hạng Anh và vào chung kết C1 năm 2019.",
                },
                {
                    "beat": 1,
                    "speaker": "primary",
                    "text": "Không sở hữu ngân sách chuyển nhượng khổng lồ, Pochettino vẫn tự tay nhào nặn Harry Kane, Son Heung-min hay Dele Alli thành những ngôi sao đẳng cấp thế giới.",
                },
                {
                    "beat": 1,
                    "speaker": "secondary",
                    "text": "Sang Paris Saint-Germain, nhà cầm quân người Argentina đoạt ba danh hiệu quốc nội với tỷ lệ thắng 65,5 phần trăm, và tiến vào tới bán kết Champions League 2021.",
                },
                {
                    "beat": 1,
                    "speaker": "primary",
                    "text": "Đến Chelsea trong giai đoạn tái thiết đầy hỗn loạn mùa 2023-2024, ông vẫn giúp dàn cầu thủ trẻ bứt phá cuối mùa, giành vé dự cúp châu Âu và vào chung kết Cúp Liên đoàn.",
                },
                {
                    "beat": 0,
                    "speaker": "primary",
                    "text": "Ngay trước khi trở lại Anh, ông dẫn dắt đội tuyển Mỹ thắng 22 trong 36 trận, tiến vào vòng 1/8 World Cup 2026 và lập kỷ lục huấn luyện viên thắng nhiều nhất lịch sử đội tuyển tại giải.",
                },
                {
                    "beat": 2,
                    "speaker": "primary",
                    "text": "Chính vì bảng thành tích ấn tượng ấy, ban lãnh đạo Manchester United đã chấp nhận chi khoản tiền phá vỡ hợp đồng để đưa ông thay thế Michael Carrick giữa cơn bão.",
                },
                {
                    "beat": 2,
                    "speaker": "primary",
                    "text": "Vậy tại sao năng lực ấy lại vỡ vụn ngay lập tức? Thứ bóng đá pressing tầm cao của Pochettino, đòi hỏi nền tảng thể lực sung mãn và sự đồng bộ kỷ luật tuyệt đối.",
                },
                {
                    "beat": 2,
                    "speaker": "primary",
                    "text": "Thứ bóng đá ấy cần cả một giai đoạn tiền mùa giải để rèn thể lực, gắn kết cự ly đội hình và loại bỏ những mắt xích không phù hợp.",
                },
                {
                    "beat": 2,
                    "speaker": "primary",
                    "text": "Khi tiếp quản giữa mùa một đội hình rệu rã sau chuỗi trận sa sút, việc thúc ép dâng cao đội hình lập tức lộ ra khoảng trống chết người.",
                },
                {
                    "beat": 2,
                    "speaker": "primary",
                    "text": "Ba thất bại liên tiếp trước Liverpool, Brentford rồi Newcastle là lời cảnh báo tàn nhẫn rằng, một triết lý tốt không thể vận hành trên đôi chân đã kiệt quệ tâm lý.",
                },
                {
                    "beat": 2,
                    "speaker": "primary",
                    "text": "Dẫu vậy, giới chuyên môn vẫn ghi nhận sự kiên định của Pochettino trong phòng thay đồ, khi ông thẳng thắn yêu cầu các học trò nâng chuẩn kỷ luật tập luyện.",
                },
                {
                    "beat": 2,
                    "speaker": "primary",
                    "text": "Câu hỏi lớn nhất bây giờ không nằm ở việc ông có đủ giỏi hay không, mà là liệu Old Trafford có đủ kiên nhẫn để chờ triết lý ấy kịp bén rễ.",
                },
            ],
        },
        # ══════════════════════════════════════════════════════════════════════
        # CHƯƠNG 6 (~20% — ~430 từ): BÌNH LUẬN BÁO CHÍ, DANH THỦ & KẾT MỞ
        # ══════════════════════════════════════════════════════════════════════
        {
            "scene_id": 6,
            "chapter_title": "CHƯƠNG 06 • BÁO CHÍ & DANH THỦ",
            "chapter_tag": "GÓC NHÌN CHUYÊN MÔN",
            "chapter_label": "Chương 6: Tiếng nói từ Gary Neville, Roy Keane, báo Anh & kết mở",
            "beats": [
                {
                    "type": "editorial_quote",
                    "image": "images/gary_neville.jpg",
                    "credit": "WIKIMEDIA COMMONS",
                    "obj_pos": "center 18%",
                    "source": "SKY SPORTS",
                    "stance_tag": "PHÊ BÌNH HỆ THỐNG PHÒNG NGỰ",
                    "speaker": "GARY NEVILLE",
                    "role": "Cựu đội trưởng Man Utd • Bình luận viên Sky Sports",
                    "quote": "Nhìn cách họ sập bẫy việt vị trước Newcastle, đó thực sự là một màn trình diễn thảm họa. Ngôn ngữ cơ thể rệu rã và những sai lầm cá nhân cứ lặp đi lặp lại không hồi kết.",
                    "highlights": ["một màn trình diễn thảm họa", "sai lầm cá nhân"],
                    "context": "Bình luận trực tiếp bàn mở tỷ số của Harvey Barnes tại St James' Park",
                },
                {
                    "type": "editorial_quote",
                    "image": "images/roy_keane.jpg",
                    "credit": "WIKIMEDIA COMMONS",
                    "obj_pos": "center 15%",
                    "source": "THE OVERLAP / SKY SPORTS",
                    "stance_tag": "CHẤN ĐỘNG TÂM LÝ",
                    "speaker": "ROY KEANE",
                    "role": "Huyền thoại thủ quân Man Utd",
                    "quote": "Điều đáng sợ nhất tại Old Trafford lúc này là thất bại nặng nề và vị trí ở nhóm cuối bảng đang dần trở thành chuyện bình thường với chính cầu thủ và ban lãnh đạo.",
                    "highlights": ["trở thành chuyện bình thường", "nhóm cuối bảng"],
                    "context": "Phản ứng trước chuỗi 11 trận không thắng và các trận thua 0-4",
                },
                {
                    "type": "editorial_quote",
                    "image": "images/rio_ferdinand.jpg",
                    "credit": "WIKIMEDIA ARCHIVE",
                    "obj_pos": "center 18%",
                    "source": "BBC SPORT & THE GUARDIAN",
                    "stance_tag": "CUỘC TRANH LUẬN THAY TƯỚNG",
                    "speaker": "RIO FERDINAND & BÁO CHÍ ANH",
                    "role": "Cựu trung vệ Man Utd cùng giới phân tích xứ sương mù",
                    "quote": "Thay huấn luyện viên hết lần này đến lần khác mà không sửa cấu trúc vận hành chỉ tạo thêm hỗn loạn. Lần đầu sau hơn nửa thế kỷ, nguy cơ rớt hạng đang hiện hữu thật sự.",
                    "highlights": ["không sửa cấu trúc vận hành", "nguy cơ rớt hạng"],
                    "context": "Tổng hợp góc nhìn từ BBC Sport, The Guardian và các cựu danh thủ Anh",
                },
                {
                    "type": "archival_spotlight",
                    "image": "images/old_trafford_aerial.jpg",
                    "credit": "WIKIMEDIA COMMONS",
                    "obj_pos": "center 35%",
                    "zoom_dir": 1,
                    "icon": "flame",
                    "slides": [
                        {"image": "images/old_trafford_aerial.jpg", "credit": "WIKIMEDIA COMMONS", "obj_pos": "center 35%", "zoom_dir": 1},
                        {"image": "images/old_trafford_gold.jpg", "credit": "WIKIMEDIA COMMONS", "obj_pos": "center 40%", "zoom_dir": -1},
                        {"image": "images/st_james_park.jpg", "credit": "WIKIMEDIA COMMONS", "obj_pos": "center 35%", "zoom_dir": 1},
                    ],
                    "kicker": "CÂU HỎI DÀNH CHO NGƯỜI HÂM MỘ",
                    "title": "Kiên nhẫn tái thiết cùng Pochettino hay lỗi nằm ở cấu trúc Old Trafford?",
                    "stat_big": "20 → 19",
                    "stat_label": "Từ biểu tượng 20 chức vô địch Anh đến thực tại hạng 19 đầy báo động",
                },
            ],
            "segments": [
                {
                    "beat": 0,
                    "speaker": "primary",
                    "text": "Trước chuỗi phong độ chạm đáy 105 năm, làn sóng chỉ trích từ truyền thông Anh và chính các huyền thoại sân Old Trafford lập tức bùng nổ dữ dội.",
                },
                {
                    "beat": 0,
                    "speaker": "secondary",
                    "text": "Trên sóng Sky Sports, Gary Neville thẳng thắn gọi pha sập bẫy việt vị dẫn đến bàn thua trước Newcastle là một màn trình diễn thảm họa, phản ánh sự rệu rã toàn diện.",
                },
                {
                    "beat": 0,
                    "speaker": "primary",
                    "text": "Theo cựu đội trưởng Quỷ đỏ, ngôn ngữ cơ thể thiếu sức sống, cùng những sai lầm cá nhân lặp đi lặp lại đang bóp nghẹt mọi nỗ lực chỉnh đốn chiến thuật.",
                },
                {
                    "beat": 1,
                    "speaker": "secondary",
                    "text": "Trong khi đó, cựu thủ quân Roy Keane bày tỏ nỗi phẫn nộ khi văn hóa bình thường hóa thất bại đang bủa vây, khiến những trận thua 0-4 không còn gây sốc.",
                },
                {
                    "beat": 1,
                    "speaker": "primary",
                    "text": "Ông thẳng thừng chất vấn tâm lý thi đấu của nhiều trụ cột, đồng thời cảnh báo rằng danh tiếng câu lạc bộ không còn đủ sức che chắn cho sự yếu kém.",
                },
                {
                    "beat": 2,
                    "speaker": "primary",
                    "text": "Ở chiều ngược lại, Rio Ferdinand, Jamie Carragher cùng các cây bút của BBC Sport và The Guardian, đặt vấn đề sâu hơn về cấu trúc điều hành suốt hơn một thập kỷ qua.",
                },
                {
                    "beat": 2,
                    "speaker": "primary",
                    "text": "Họ chỉ ra rằng Manchester United đã liên tục thay đổi từ Moyes, Van Gaal, Mourinho, Ten Hag tới Carrick và nay là Pochettino, nhưng kết cục hỗn loạn vẫn lặp lại.",
                },
                {
                    "beat": 2,
                    "speaker": "primary",
                    "text": "Giới chuyên môn xứ sương mù nhận định, không một nhà cầm quân đơn lẻ nào có thể hóa giải khủng hoảng, nếu phòng thay đồ và bộ máy tuyển dụng tiếp tục rạn nứt.",
                },
                {
                    "beat": 2,
                    "speaker": "primary",
                    "text": "Truyền thông Anh cảnh báo đây là lần đầu tiên sau hơn nửa thế kỷ, Manchester United thực sự đứng trước áp lực sinh tồn của một cuộc đua trụ hạng.",
                },
                {
                    "beat": 2,
                    "speaker": "primary",
                    "text": "Nhiều cây bút kỳ cựu tại Sky Sports cũng nhấn mạnh, người hâm mộ sẵn sàng tha thứ cho thất bại về tỷ số, nếu thấy tập thể ấy chiến đấu vì danh dự màu áo.",
                },
                {
                    "beat": 3,
                    "speaker": "primary",
                    "text": "Từ đỉnh cao 20 chức vô địch Anh tới thực tại hạng 19 đầy báo động, khoảng cách ấy là bài học đắt giá cho bất kỳ đế chế bóng đá nào.",
                },
                {
                    "beat": 3,
                    "speaker": "primary",
                    "text": "Chiếc áo đỏ mang nặng lịch sử không thể tự cứu đội bóng giữa cơn bão dữ dội hiện tại, mọi sự hồi sinh đều phải bắt đầu từ thay đổi thật sự bên trong.",
                },
                {
                    "beat": 3,
                    "speaker": "primary",
                    "text": "Theo bạn, Mauricio Pochettino xứng đáng có thêm thời gian thanh lọc đội hình, hay bản thân cấu trúc tại Old Trafford mới là nút thắt lớn nhất? Hãy để lại bình luận nhé.",
                },
            ],
        },
    ],
}

THUMBNAILS_PLAN = [
    {
        "suffix": "A",
        "style": "cyber_split",
        "image_file": "images/mu_newcastle_1.jpg",
        "kicker": "HỒ SƠ DỮ LIỆU • MANCHESTER UNITED",
        "headline": "MU CHẠM ĐÁY<br>105 NĂM",
        "subtitle": "NHÌN LẠI ĐẾ CHẾ 20 LẦN VÔ ĐỊCH ANH & POCHETTINO",
        "badge": "CHUYÊN ĐỀ",
        "tag_a": "DI SẢN 1999 • 2008",
        "tag_b": "KHỦNG HOẢNG 2026",
        "obj_pos": "center 20%",
    },
    {
        "suffix": "B",
        "style": "magazine_bento",
        "image_file": "images/sir_alex_ferguson.jpg",
        "cards": [
            {"file": "images/sir_alex_ferguson.jpg", "tag": "SIR ALEX 38 CÚP", "pos": "center 18%"},
            {"file": "images/poch_match.jpg", "tag": "POCHETTINO 0/3", "pos": "center 18%"},
            {"file": "images/gary_neville.jpg", "tag": "NEVILLE LÊN TIẾNG", "pos": "center 15%"},
        ],
        "kicker": "TỪ CÚ ĂN BA 1999 ĐẾN HẠNG 19 NHA",
        "headline": "ĐẾ CHẾ VÀNG<br>SA LẦY",
        "line1": "ĐẾ CHẾ 20 VĐQG",
        "line2": "VÌ SAO SA LẦY?",
        "subtitle": "BIỂU ĐỒ KỶ LỤC • POCHETTINO • BÁO CHÍ ANH",
        "badge": "PHÂN TÍCH SÂU",
        "tag_a": "DI SẢN QUỶ ĐỎ",
        "tag_b": "ĐIỂM ĐỌC",
        "obj_pos": "center 18%",
    },
    {
        "suffix": "C",
        "style": "clash_diagonal",
        "image_file": "images/sir_alex_ferguson.jpg",
        "right_image": "images/poch_tactics.jpg",
        "kicker": "QUÁ KHỨ HUY HOÀNG VS THỰC TẠI KHẮC NGHIỆT",
        "headline": "20 VĐQG ANH<br>VS KỶ LỤC 105 NĂM",
        "line1": "20 LẦN VÔ ĐỊCH",
        "line2": "ĐÁY 105 NĂM",
        "subtitle": "CHUYÊN ĐỀ MAN UTD & MAURICIO POCHETTINO",
        "badge": "ĐỐI CHIẾU",
        "tag_a": "SIR ALEX • BUSBY",
        "tag_b": "POCHETTINO",
        "left_pos": "center 18%",
        "right_pos": "center 20%",
    },
]


def validate_documentary(spec: dict, thumbs: list) -> None:
    from diemdoc.publisher import format_long_title_with_suffix
    from diemdoc.tts_text import prepare
    from qa_precheck import BAD_THOUSANDS_RE, BANNED_PUBLIC_RE

    total_words = 0
    speaker_words = {"primary": 0, "secondary": 0}
    chapter_words = []

    for sc in spec["scenes"]:
        sc_w = 0
        # Kiểm tra toàn bộ file ảnh trong scene (bao gồm cả slides đa ảnh)
        for b in sc["beats"]:
            imgs_to_chk = []
            if b.get("image"):
                imgs_to_chk.append(b["image"])
            if b.get("left") and b["left"].get("image"):
                imgs_to_chk.append(b["left"]["image"])
            if b.get("right") and b["right"].get("image"):
                imgs_to_chk.append(b["right"]["image"])
            for sl in (b.get("slides") or []):
                if sl.get("image"):
                    imgs_to_chk.append(sl["image"])
            for rel in imgs_to_chk:
                p = OUT_DIR / rel
                assert p.exists(), f"Scene {sc['scene_id']} thiếu ảnh: {p}"

        for seg in sc["segments"]:
            txt = seg["text"].strip()
            if BAD_THOUSANDS_RE.search(txt):
                raise AssertionError(f"Scene {sc['scene_id']} có dấu chấm hàng nghìn: {txt}")
            m_ban = BANNED_PUBLIC_RE.search(txt)
            if m_ban:
                raise AssertionError(f"Scene {sc['scene_id']} chứa từ cấm '{m_ban.group(0)}': {txt}")
            for cl in re.split(r"[,;.:—?!]+", txt):
                cw = len(cl.split())
                if cw > 26:
                    raise AssertionError(f"Scene {sc['scene_id']} mệnh đề dài {cw}w > 26w: '{cl}'")
            prepare(txt)
            wc = len(txt.split())
            sc_w += wc
            total_words += wc
            spk = seg.get("speaker", "primary")
            speaker_words[spk] = speaker_words.get(spk, 0) + wc

        chapter_words.append((sc["scene_id"], sc["chapter_title"], sc_w))

    # Kiểm tra ảnh Thumbnail 16:9
    for t in thumbs:
        assert (OUT_DIR / t["image_file"]).exists(), f"Thiếu ảnh thumbnail: {t['image_file']}"
        if t.get("right_image"):
            assert (OUT_DIR / t["right_image"]).exists(), f"Thiếu right_image: {t['right_image']}"
        for c in (t.get("cards") or []):
            assert (OUT_DIR / c["file"]).exists(), f"Thiếu card image: {c['file']}"

    # Kiểm tra SEO Titles (thematic_long -> | Điểm Đọc <= 100 ký tự)
    for idx, raw_t in enumerate(spec["seo"]["titles_abc"], 1):
        full_t = format_long_title_with_suffix(raw_t, video_type="thematic_long")
        assert len(full_t) <= 100, f"Title #{idx} dài {len(full_t)} > 100: {full_t}"
        print(f"  Title {idx} ({len(full_t):2d} chars): {full_t}")

    est_sec = total_words / 4.22 + 12.0  # Dựa trên tốc độ đo thực tế ViTTS Cloud + pauses + Outro
    prim_pct = (speaker_words["primary"] / max(1, total_words)) * 100.0
    print(f"\nTổng từ: {total_words} (Nam={speaker_words['primary']}w [{prim_pct:.1f}%], Nữ={speaker_words['secondary']}w [{100-prim_pct:.1f}%])")
    print(f"Ước lượng thời lượng: ~{est_sec:.1f}s (~{est_sec/60:.2f} phút)")
    for sid, title, w in chapter_words:
        pct = (w / max(1, total_words)) * 100
        print(f"  - Scene {sid}: {w:4d} từ ({pct:4.1f}%) | {title}")
    assert 2400 <= total_words <= 2750, f"Tổng từ {total_words} nằm ngoài ngưỡng ~10 phút (2400..2750)"
    assert prim_pct >= 80.0, f"Tỷ lệ giọng Nam {prim_pct:.1f}% < 80% (chỉ dùng giọng Nữ ở điểm nhấn số liệu & trích dẫn)"


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    IMAGES_DIR.mkdir(parents=True, exist_ok=True)
    QA_DIR.mkdir(parents=True, exist_ok=True)

    validate_documentary(DOCUMENTARY_SPEC, THUMBNAILS_PLAN)

    (OUT_DIR / "documentary_spec.json").write_text(
        json.dumps(DOCUMENTARY_SPEC, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (OUT_DIR / "thumbnails_plan.json").write_text(
        json.dumps(THUMBNAILS_PLAN, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"[ok] Đã xuất documentary_spec.json & thumbnails_plan.json vào {OUT_DIR}")


if __name__ == "__main__":
    main()
