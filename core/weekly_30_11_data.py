#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
core/weekly_30_11_data.py — Dữ Liệu Kịch Bản Tổng Hợp Tuần (23.11 – 29.11.2026)
=================================================================================
Tổng hợp chọn lọc 21 chuyên đề nóng nhất tuần qua từ 6 bản tin ngày (23/11–28/11)
cùng các diễn biến bổ sung ngày 28/11 và 29/11/2026 (V-League vòng 9, Đại hội Thể thao
toàn quốc 2026, Real Madrid 1-2 Alavés, Man Utd 0-4 Brentford, Arsenal 2-2 Man City,
F1 Qatar GP, Davis Cup 2026, Rugby Nations Championship và Quyền anh hạng nặng).
"""

from __future__ import annotations

import os
import sys

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

from typing import Any, Dict, List


# ==============================================================================
# 00. INTRO HOOK — SONG GIỌNG NỮ & NAM + CÂU DẪN LIÊN KẾT & KHOẢNG NGHỈ 0.75S
# ==============================================================================
INTRO_DATA: Dict[str, Any] = {
    "id": 0,
    "group": "ĐIỂM ĐỌC • TỔNG HỢP TUẦN 23–29.11.2026",
    "title": "Tổng hợp thể thao tuần qua: Real Madrid thua sốc Alavés, Man Utd thảm bại Brentford 0-4 và Đại hội Toàn quốc bứt phá 120 HCV",
    "source": "Thanh Niên / VnExpress / Tuổi Trẻ / Dân Trí / BBC Sport / Sky Sports / The Guardian",
    "news_source": "VIỆT NAM & THẾ GIỚI",
    "post_pause_sec": 0.75,
    "voice_segments": [
        {
            "voice_preset": "secondary",
            "text": "Chào mừng quý vị đến với Điểm Đọc trong bản tin tổng hợp thể thao tuần từ ngày 23 đến ngày 29 tháng 11 năm 2026, nhìn lại trọn vẹn những diễn biến sôi động nhất của thể thao Việt Nam và thế giới.",
        },
        {
            "voice_preset": "primary",
            "text": "Ở đấu trường trong nước, V-League vòng chín chứng kiến hàng loạt màn ngược dòng khó tin của Hoàng Anh Gia Lai, Hà Nội FC và Hải Phòng, U17 Việt Nam khép lại hành trình lịch sử tại Qatar, trong khi TP.HCM chạm mốc 120 huy chương vàng dẫn đầu Đại hội Thể thao toàn quốc 2026.",
        },
        {
            "voice_preset": "secondary",
            "text": "Trên sân cỏ châu Âu, Manchester United thảm bại Brentford 0-4 ngay tại Old Trafford giữa tuần bão táp, Arsenal gỡ hòa kịch tính Manchester City 2-2 trong tâm bão VAR, còn Real Madrid thua sốc Alavés 1-2 giúp Barcelona bỏ xa sáu điểm tại La Liga.",
        },
        {
            "voice_preset": "primary",
            "text": "Bên cạnh đó là bước ngoặt giải nghệ gây chấn động của Marc Márquez, chức vô địch F1 Qatar của Kimi Antonelli, kỳ tích Davis Cup bốn năm liền của Italy, chấn thương lỡ hẹn Úc Mở rộng của Jannik Sinner và siêu đại chiến Fury gặp Joshua trị giá 200 triệu USD. Ngay sau đây, mời quý vị cùng đến với thông tin chi tiết từng diễn biến đáng chú ý.",
        },
    ],
    "segment_sources": [
        [("30.11.2026", 10), ("30.11.2026", 1), ("28.11.2026", 9), ("EXTRA", 4)],
        [("EXTRA", 1), ("EXTRA", 2), ("27.11.2026", 1), ("30.11.2026", 5)],
        [("EXTRA", 3), ("30.11.2026", 10), ("EXTRA", 4), ("30.11.2026", 15)],
        [("28.11.2026", 17), ("30.11.2026", 17), ("30.11.2026", 18), ("30.11.2026", 21)],
    ],
}


# ==============================================================================
# 21 CHUYÊN ĐỀ TUẦN (10 VN & KHU VỰC + 10 QUỐC TẾ + 1 MỤC TIN KHÁC)
# ==============================================================================
WEEKLY_ITEMS: List[Dict[str, Any]] = [
    # --------------------------------------------------------------------------
    # TUYẾN 1: THỂ THAO VIỆT NAM & KHU VỰC (01 - 10)
    # --------------------------------------------------------------------------
    {
        "id": 1,
        "group": "TÂM ĐIỂM V-LEAGUE VÒNG 9",
        "title": "Vòng 9 V-League 2026-2027 rực lửa: HAGL và Hà Nội FC ngược dòng ngoạn mục, Hải Phòng đẩy Viettel chìm sâu",
        "source": "VnExpress / Thanh Niên / Tuổi Trẻ / Dân Trí",
        "news_source": "VNEXPRESS / TUỔI TRẺ / THANH NIÊN",
        "summary": (
            "Vòng chín V-League 2026-2027 tuần qua khép lại với những kịch bản ngược dòng đầy cảm xúc ở cả nhóm đầu lẫn nhóm cuối bảng xếp hạng. "
            "Ở trận đấu sớm, Thép Xanh Nam Định hòa không bàn thắng trước Công an Hà Nội để giữ ngôi đầu với 20 điểm, còn Sông Lam Nghệ An đánh bại Ninh Bình 1-0 nhằm nối dài mạch chín trận bất bại. "
            "Tâm điểm tối 28 tháng 11 chứng kiến Hoàng Anh Gia Lai dù bị Công an TP.HCM dẫn hai bàn vẫn bùng nổ thắng ngược 4-2 ngay trên sân khách nhờ hai bàn bù giờ hiệp một cùng các pha lập công của Thanh Long và Minh Tâm. "
            "Cùng ngày trên sân Hàng Đẫy, Hà Nội FC rơi vào thế thiếu người sau thẻ đỏ của Adriel Silva nhưng tiền đạo Hồ Thanh Minh lập cú đúp chớp nhoáng ở phút 83 và 86 để hạ Hồng Lĩnh Hà Tĩnh 2-1. "
            "Sang ngày Chủ Nhật 29 tháng 11, Hải Phòng thắng ngược Thể Công Viettel 3-2 tại Lạch Tray khiến đội bóng áo lính nối dài 13 trận không thắng, trong khi Đông Á Thanh Hóa vượt qua Đồng Nai 1-0 nhờ bàn thắng của Saliou Guindo."
        ),
        "stat_badges": {
            "2": {"label": "ĐỈNH BẢNG V-LEAGUE", "value": "NAM ĐỊNH: 20 ĐIỂM", "sub": "SLNA bám sát với 17 điểm sau mạch 9 trận bất bại"},
            "3": {"label": "ĐỊA CHẤN TỐI 28/11", "value": "HAGL THẮNG NGƯỢC 4-2", "sub": "Lội dòng dù bị Công an TP.HCM dẫn 2 bàn"},
            "5": {"label": "LẠCH TRAY 29/11", "value": "HẢI PHÒNG 3-2 VIETTEL", "sub": "Thể Công Viettel chạm mốc 13 trận không thắng"},
        },
        "source_refs": [
            ("28.11.2026", 1), ("28.11.2026", 3), ("EXTRA", 1),
            ("EXTRA", 2), ("30.11.2026", 1), ("30.11.2026", 2),
        ],
        "sentence_refs": {
            1: [("EXTRA", 1), ("30.11.2026", 1)],
            2: [("28.11.2026", 1), ("28.11.2026", 3)],
            3: [("EXTRA", 1)],
            4: [("EXTRA", 2)],
            5: [("30.11.2026", 1), ("30.11.2026", 2)],
        },
    },
    {
        "id": 2,
        "group": "FIFA U17 WORLD CUP 2026",
        "title": "U17 Việt Nam hòa nghẹt thở New Zealand 3-3 và khép lại hành trình lịch sử trước Mali",
        "source": "Thanh Niên / VnExpress / Tuổi Trẻ / FIFA",
        "news_source": "THANH NIÊN / VNEXPRESS / FIFA",
        "summary": (
            "Tại vòng chung kết FIFA U17 World Cup 2026 trên đất Qatar, đội tuyển U17 Việt Nam trải qua một tuần thi đấu giàu cảm xúc và đầy tự hào trước các đối thủ mạnh. "
            "Ở lượt trận thứ hai ngày 23 tháng 11, đoàn quân của huấn luyện viên Cristiano Roland tạo màn rượt đuổi tỷ số ngoạn mục hòa U17 New Zealand 3-3 với bàn gỡ quý giá ở phút bù giờ 90 cộng 2 của Duy Khang. "
            "Tuy nhiên đến lượt cuối quyết định trước U17 Mali, đội tuyển trẻ Việt Nam chịu thất bại 0-2 và chính thức dừng bước ở vòng bảng dù nhận được sự khen ngợi rộng khắp từ truyền thông Đông Nam Á. "
            "Bù lại cho nỗi buồn bị loại, dấu ấn cá nhân của các tài năng trẻ Việt Nam vẫn tỏa sáng rực rỡ trên bản đồ bóng đá trẻ thế giới. "
            "Siêu phẩm đánh gót vào lưới U17 Bỉ của Lê Sỹ Bách được FIFA đề cử danh hiệu Bàn thắng đẹp nhất giải, trong khi tiền vệ Chu Ngọc Nguyễn Lực dẫn đầu châu Á về số pha rê bóng qua người thành công và bứt tốc tại Qatar."
        ),
        "stat_badges": {
            "2": {"label": "ĐIỂM SỐ LỊCH SỬ", "value": "VIỆT NAM 3-3 NEW ZEALAND", "sub": "Duy Khang ghi bàn gỡ hòa quý giá phút 90+2"},
            "3": {"label": "DỪNG BƯỚC TỰ HÀO", "value": "U17 VIỆT NAM 0-2 MALI", "sub": "Khép lại vòng bảng U17 World Cup tại Qatar"},
            "5": {"label": "TOP CHÂU Á", "value": "NGUYỄN LỰC & SỸ BÁCH", "sub": "Đề cử FIFA Puskas trẻ & dẫn đầu rê bóng châu Á"},
        },
        "source_refs": [
            ("24.11.2026", 1), ("24.11.2026", 2), ("26.11.2026", 3),
            ("27.11.2026", 1), ("27.11.2026", 2), ("28.11.2026", 6), ("30.11.2026", 4),
        ],
        "sentence_refs": {
            1: [("24.11.2026", 2), ("28.11.2026", 6)],
            2: [("24.11.2026", 1)],
            3: [("27.11.2026", 1), ("27.11.2026", 2)],
            4: [("28.11.2026", 6), ("27.11.2026", 2)],
            5: [("26.11.2026", 3), ("30.11.2026", 4)],
        },
    },
    {
        "id": 3,
        "group": "ĐẤU TRƯỜNG CHÂU Á",
        "title": "CAHN quật ngã Vissel Kobe 3-1, gom hơn 27 tỷ đồng & áp sát Singapore trên BXH AFC",
        "source": "Thanh Niên / VnExpress / Tuổi Trẻ",
        "news_source": "THANH NIÊN / VNEXPRESS / AFC",
        "summary": (
            "Bóng đá câu lạc bộ Việt Nam ghi nhận bước tiến mạnh mẽ tại đấu trường châu lục trong tuần qua với đầu tàu mang tên Công an Hà Nội. "
            "Trên sân Hàng Đẫy tối 24 tháng 11, thầy trò huấn luyện viên Alexandre Polking xuất sắc quật ngã đội đầu bảng Nhật Bản Vissel Kobe với tỷ số thuyết phục 3-1 tại AFC Champions League Elite. "
            "Chiến thắng giúp đại diện Thủ đô mở toang cánh cửa vào vòng 16 đội, đồng thời nâng tổng tiền thưởng tích lũy từ đầu giải lên mốc 1,05 triệu USD tương đương hơn 27 tỷ đồng. "
            "Chuỗi điểm số ấn tượng này còn đưa bóng đá Việt Nam vươn lên áp sát vị trí thứ bảy của Singapore trên bảng xếp hạng cấp câu lạc bộ châu Á với khoảng cách chỉ còn 0,013 điểm. "
            "Ở chiều ngược lại, Thể Công Viettel gây thất vọng khi hòa Melbourne Victory 0-0 và chính thức bị loại sớm ở Cúp C2 châu Á, còn đội bóng Thái Lan Buriram United tiếp tục khủng hoảng khi sa thải huấn luyện viên lần thứ ba chỉ trong 81 ngày."
        ),
        "stat_badges": {
            "2": {"label": "CÚ SỐC HÀNG ĐẪY", "value": "CAHN 3-1 VISSEL KOBE", "sub": "Đánh bại đội đầu bảng Nhật Bản tại ACL Elite"},
            "3": {"label": "TIỀN THƯỞNG CHÂU Á", "value": "1,05 TRIỆU USD", "sub": "Hơn 27 tỷ đồng tiền thưởng tích lũy của CAHN"},
            "4": {"label": "BẢNG XẾP HẠNG AFC", "value": "KÉM SINGAPORE 0,013 ĐIỂM", "sub": "Cơ hội vượt mặt giành thêm suất dự cúp châu Á"},
        },
        "source_refs": [
            ("25.11.2026", 1), ("25.11.2026", 2), ("25.11.2026", 3),
            ("26.11.2026", 4), ("26.11.2026", 5), ("30.11.2026", 3),
        ],
        "sentence_refs": {
            1: [("25.11.2026", 1), ("30.11.2026", 3)],
            2: [("25.11.2026", 1), ("25.11.2026", 2)],
            3: [("30.11.2026", 3), ("25.11.2026", 1)],
            4: [("30.11.2026", 3), ("25.11.2026", 3)],
            5: [("26.11.2026", 4), ("26.11.2026", 5)],
        },
    },
    {
        "id": 4,
        "group": "ĐỘI TUYỂN VIỆT NAM",
        "title": "Làm rõ tin đồn Quang Hải chia tay tuyển Việt Nam & Nguyễn Xuân Son được đề cử châu Á",
        "source": "Thanh Niên / VnExpress / Dân Trí",
        "news_source": "THANH NIÊN / VNEXPRESS",
        "summary": (
            "Chuyện nhân sự ở đội tuyển quốc gia Việt Nam tuần qua thu hút sự quan tâm lớn từ người hâm mộ cả nước xoay quanh những gương mặt trụ cột. "
            "Giữa lúc xuất hiện thông tin tiền vệ đội trưởng Nguyễn Quang Hải cân nhắc giã từ màu áo đội tuyển khiến huấn luyện viên Kim Sang-sik chưa đồng ý, huấn luyện viên Alexandre Polking tại câu lạc bộ chủ quản đã lên tiếng phủ nhận tin đồn này là giả mạo. "
            "Theo chiến lược gia người Đức gốc Brazil, Quang Hải vẫn giữ khát khao cống hiến cao nhất cho cả Công an Hà Nội lẫn đội tuyển quốc gia trong các giải đấu sắp tới. "
            "Ở một diễn biến đáng tự hào khác, tiền đạo nhập tịch Nguyễn Xuân Son chính thức góp mặt trong danh sách đề cử Quả bóng vàng châu Á 2026 cùng nhiều ngôi sao hàng đầu khu vực như Son Heung-min. "
            "Sự ghi nhận ở cấp độ châu lục trở thành cú hích tinh thần quan trọng cho hàng công tuyển Việt Nam sau biến cố chấn thương của chân sút trẻ Đình Bắc."
        ),
        "stat_badges": {
            "2": {"label": "TIẾNG NÓI CHÍNH THỨC", "value": "POLKING BÁC TIN ĐỒN", "sub": "Khẳng định Quang Hải không chia tay tuyển Việt Nam"},
            "4": {"label": "ĐỀ CỬ CHÂU LỤC", "value": "NGUYỄN XUÂN SON", "sub": "Sánh vai cùng Son Heung-min ở QBV châu Á 2026"},
        },
        "source_refs": [
            ("27.11.2026", 4), ("28.11.2026", 2), ("24.11.2026", 13),
        ],
        "sentence_refs": {
            1: [("27.11.2026", 4), ("28.11.2026", 2)],
            2: [("28.11.2026", 2), ("27.11.2026", 4)],
            3: [("28.11.2026", 2)],
            4: [("24.11.2026", 13)],
            5: [("24.11.2026", 13), ("27.11.2026", 4)],
        },
    },
    {
        "id": 5,
        "group": "ĐẠI HỘI THỂ THAO TOÀN QUỐC 2026",
        "title": "Bảng tổng sắp đến hết 29/11: TP.HCM chạm mốc 120 HCV, Hà Nội bứt phá cán mốc 105 HCV",
        "source": "Tuổi Trẻ / Thanh Niên / VnExpress",
        "news_source": "TUỔI TRẺ / THANH NIÊN",
        "summary": (
            "Cuộc đua trên bảng tổng sắp huy chương Đại hội Thể thao toàn quốc lần thứ 10 năm 2026 đang bước vào giai đoạn nước rút đầy gay cấn giữa hai trung tâm thể thao lớn nhất cả nước. "
            "Từ cột mốc dẫn đầu 109 huy chương hồi đầu tuần rồi vượt 96 huy chương vàng vào thứ Bảy, đoàn chủ nhà TP.HCM chính thức chạm mốc 120 huy chương vàng cùng 98 huy chương bạc và 124 huy chương đồng tính đến tối 29 tháng 11. "
            "Ở vị trí bám đuổi, đoàn Hà Nội tăng tốc mạnh mẽ trong hai ngày cuối tuần nhờ thành tích ấn tượng ở các môn Wushu, đấu kiếm và rowing để nâng tổng thành tích lên 105 huy chương vàng. "
            "Xếp ngay phía sau là đoàn Quân đội với 49 huy chương vàng, tiếp theo lần lượt là Công an nhân dân, Hải Phòng, Đà Nẵng và Vĩnh Long. "
            "Với quỹ huy chương ở nhiều môn trọng điểm còn lại trong tuần tới, cuộc so kè ngôi nhất toàn đoàn giữa TP.HCM và Hà Nội hứa hẹn vẫn còn nhiều biến số hấp dẫn."
        ),
        "stat_badges": {
            "2": {"label": "NHẤT TOÀN ĐOÀN (29/11)", "value": "TP.HCM: 120 HCV", "sub": "98 HCB • 124 HCĐ (tổng 342 huy chương)"},
            "3": {"label": "BÁM ĐUỔI QUYẾT LIỆT", "value": "HÀ NỘI: 105 HCV", "sub": "Thu hẹp cách biệt nhờ Wushu, Đấu kiếm, Rowing"},
            "4": {"label": "HẠNG BA TOÀN ĐOÀN", "value": "QUÂN ĐỘI: 49 HCV", "sub": "Vượt mặt Công an nhân dân và Hải Phòng"},
        },
        "source_refs": [
            ("23.11.2026", 2), ("24.11.2026", 7), ("28.11.2026", 9), ("30.11.2026", 5),
        ],
        "sentence_refs": {
            1: [("24.11.2026", 7), ("30.11.2026", 5)],
            2: [("30.11.2026", 5), ("28.11.2026", 9)],
            3: [("30.11.2026", 5), ("24.11.2026", 7)],
            4: [("25.11.2026", 8), ("23.11.2026", 2)],
            5: [("30.11.2026", 5), ("28.11.2026", 9)],
        },
    },
    {
        "id": 6,
        "group": "ĐƯỜNG ĐUA XANH DẬY SÓNG",
        "title": "Ánh Viên giành 7 HCV tái xuất, Võ Thị Mỹ Tiên thống trị 8 HCV & Thúy Hiền 5 kỷ lục",
        "source": "Tuổi Trẻ / VnExpress / Thanh Niên / Dân Trí",
        "news_source": "TUỔI TRẺ / VNEXPRESS / DÂN TRÍ",
        "summary": (
            "Môn bơi lội tại Đại hội Thể thao toàn quốc 2026 khép lại như một tuần lễ lịch sử của đường đua xanh Việt Nam với màn chuyển giao thế hệ đầy ấn tượng. "
            "Kình ngư Nguyễn Thị Ánh Viên có màn tái xuất khó tin sau 1437 ngày tuyên bố giải nghệ khi giành trọn bảy huy chương vàng, trong đó có cú nước rút nghẹt thở chỉ nhanh hơn đối thủ 0,03 giây. "
            "Dẫu vậy, ngôi sao rực sáng nhất trên đường đua xanh lại gọi tên kình ngư quê Tây Ninh Võ Thị Mỹ Tiên với hai lần đánh bại đàn chị Ánh Viên và chạm mốc tám huy chương vàng cá nhân. "
            "Ở nhóm vận động viên trẻ, tài năng 17 tuổi Nguyễn Thúy Hiền bứt phá ngoạn mục khi thâu tóm sáu huy chương vàng cùng năm lần xô đổ kỷ lục quốc gia lẫn Đại hội. "
            "Bên cạnh đó, nam kình ngư Phạm Thanh Bảo tiếp tục khẳng định vị thế số một nội dung 100 mét bơi ếch với tấm huy chương vàng kèm kỷ lục mới, còn vận động viên Lê Hoàng Phúc cũng đóng góp thêm những thông số chuyên môn chất lượng cho đội tuyển quốc gia."
        ),
        "stat_badges": {
            "2": {"label": "MÀN TÁI XUẤT KINH NGẠC", "value": "ÁNH VIÊN: 7 HCV", "sub": "Trở lại ngoạn mục sau 1437 ngày giải nghệ"},
            "3": {"label": "NỮ HOÀNG ĐƯỜNG ĐUA XANH", "value": "MỸ TIÊN: 8 HCV CÁ NHÂN", "sub": "Hai lần đánh bại trực tiếp đàn chị Ánh Viên"},
            "4": {"label": "TÀI NĂNG TUỔI 17", "value": "THÚY HIỀN: 6 HCV • 5 KL", "sub": "Phá 5 kỷ lục ở đường đua xanh Đại hội 2026"},
        },
        "source_refs": [
            ("23.11.2026", 1), ("24.11.2026", 4), ("24.11.2026", 5),
            ("24.11.2026", 6), ("25.11.2026", 7), ("26.11.2026", 7),
            ("26.11.2026", 8), ("27.11.2026", 6), ("28.11.2026", 7),
        ],
        "sentence_refs": {
            1: [("23.11.2026", 1), ("28.11.2026", 7)],
            2: [("24.11.2026", 5), ("26.11.2026", 8), ("28.11.2026", 7)],
            3: [("27.11.2026", 6), ("26.11.2026", 7)],
            4: [("24.11.2026", 4), ("25.11.2026", 8)],
            5: [("24.11.2026", 6), ("23.11.2026", 1)],
        },
    },
    {
        "id": 7,
        "group": "BẮN SÚNG & CẦU LÔNG ĐẠI HỘI",
        "title": "Phạm Quang Huy chạm mốc 4 HCV bắn súng, Thùy Dung gây sốc & Thùy Linh lập hat-trick",
        "source": "Tuổi Trẻ / Thanh Niên / Thể Thao Văn Hóa",
        "news_source": "TUỔI TRẺ / THANH NIÊN",
        "summary": (
            "Các môn bắn súng và cầu lông tại Đại hội Thể thao toàn quốc 2026 chứng kiến nhiều cuộc so tài đỉnh cao cùng những bất ngờ thú vị suốt tuần qua. "
            "Ở trường bắn, nhà vô địch ASIAD Phạm Quang Huy thể hiện bản lĩnh thép khi thắng loạt bắn thêm nghẹt thở hồi giữa tuần và giành thêm huy chương vàng súng ngắn hỗn hợp ngày 29 tháng 11 cùng Trần Thùy Ninh để nâng thành tích cá nhân lên bốn huy chương vàng. "
            "Bất ngờ lớn nhất thuộc về nội dung của nữ khi xạ thủ kỳ cựu 37 tuổi Nguyễn Thùy Dung xuất sắc đánh bại đương kim á quân thế giới Trịnh Thu Vinh để bước lên bục cao nhất. "
            "Trên sân cầu lông, tay vợt số một Việt Nam Nguyễn Thùy Linh không gặp nhiều trở ngại khi đánh bại đàn chị Vũ Thị Trang 2-0 ở chung kết tối 25 tháng 11. "
            "Chiến thắng thuyết phục giúp Thùy Linh hoàn tất cú hat-trick ba kỳ Đại hội liên tiếp thống trị ngôi hậu nội dung đơn nữ."
        ),
        "stat_badges": {
            "2": {"label": "TRƯỜNG BẮN ĐỈNH CAO", "value": "PHẠM QUANG HUY: 4 HCV", "sub": "Vô địch tiếp 10m súng ngắn đồng đội ngày 29/11"},
            "3": {"label": "ĐỊA CHẤN BẮN SÚNG", "value": "THÙY DUNG HẠ THU VINH", "sub": "Xạ thủ 37 tuổi vượt qua á quân thế giới"},
            "5": {"label": "KỲ TÍCH CẦU LÔNG", "value": "THÙY LINH: HAT-TRICK HCV", "sub": "Thắng Vũ Thị Trang 2-0 ở chung kết đơn nữ"},
        },
        "source_refs": [
            ("25.11.2026", 9), ("25.11.2026", 10), ("26.11.2026", 6), ("26.11.2026", 9),
        ],
        "sentence_refs": {
            1: [("26.11.2026", 9), ("26.11.2026", 6)],
            2: [("26.11.2026", 9)],
            3: [("25.11.2026", 9)],
            4: [("25.11.2026", 10), ("26.11.2026", 6)],
            5: [("26.11.2026", 6)],
        },
    },
    {
        "id": 8,
        "group": "ĐIỀN KINH, TAEKWONDO & XE ĐẠP",
        "title": "Châu Tuyết Vân giành HCV thứ 5, Lê Ngọc Sơn té xe vẫn vô địch & cú sốc Ngần Ngọc Nghĩa",
        "source": "Tuổi Trẻ / VnExpress / Thanh Niên",
        "news_source": "TUỔI TRẺ / VNEXPRESS",
        "summary": (
            "Sân vận động điền kinh, nhà thi đấu Taekwondo và cung đường đua xe đạp Đại hội tuần qua mang đến đủ mọi cung bậc từ vỡ òa vinh quang đến tiếc nuối khôn nguôi. "
            "Ở môn Taekwondo vừa hạ màn ngày 29 tháng 11, hoa khôi quyền thuật Châu Tuyết Vân cùng các đồng đội xuất sắc giành tấm huy chương vàng thứ năm liên tiếp tại các kỳ Đại hội, góp phần giúp TP.HCM đứng nhất khối địa phương còn Vĩnh Long dẫn đầu toàn đoàn môn này với 10 huy chương vàng. "
            "Trên đường đua xe đạp đường trường, cua-rơ Lê Ngọc Sơn dù gặp tai nạn té xe giữa lộ trình vẫn nén đau bám tốp và cán đích giành huy chương vàng đầy quả cảm bên cạnh tấm huy chương vàng quen thuộc của Nguyễn Thị Thật. "
            "Đáng chú ý ở đội Đồng Nai xuất hiện tình huống hy hữu khi một tay đua phanh gấp sát vạch đích nhường đồng đội chiến thắng nhưng không thành công do đối thủ lao lên quá nhanh. "
            "Trong khi đó trên đường chạy điền kinh bùng nổ nhiều kỷ lục mới, nhà vô địch tốc độ Ngần Ngọc Nghĩa bất ngờ nhận thẻ đỏ bị truất quyền thi đấu ngay vạch xuất phát vì lỗi phạm quy hai lần liên tiếp."
        ),
        "stat_badges": {
            "2": {"label": "TAEKWONDO ĐẠI HỘI", "value": "CHÂU TUYẾT VÂN: 5 KỲ HCV", "sub": "TP.HCM nhất địa phương • Vĩnh Long 10 HCV"},
            "3": {"label": "TINH THẦN THÉP", "value": "LÊ NGỌC SƠN & NGUYỄN THẬT", "sub": "Té xe giữa đường vẫn giành HCV xe đạp"},
            "5": {"label": "CÚ SỐC ĐIỀN KINH", "value": "NGẦN NGỌC NGHĨA THẺ ĐỎ", "sub": "Bị loại ngay ở đợt xuất phát đường chạy tốc độ"},
        },
        "source_refs": [
            ("24.11.2026", 11), ("25.11.2026", 12), ("26.11.2026", 10),
            ("28.11.2026", 8), ("28.11.2026", 9),
        ],
        "sentence_refs": {
            1: [("28.11.2026", 8), ("26.11.2026", 10)],
            2: [("26.11.2026", 10), ("28.11.2026", 9)],
            3: [("24.11.2026", 11)],
            4: [("25.11.2026", 12)],
            5: [("28.11.2026", 8)],
        },
    },
    {
        "id": 9,
        "group": "FUTSAL, BÓNG RỔ & BÓNG ĐÁ ĐẠI HỘI",
        "title": "Futsal nam TP.HCM giải cơn khát vàng sau 12 năm, Thảo Vy - Thảo My đưa bóng rổ vào chung kết",
        "source": "Tuổi Trẻ / Lao Động / Thanh Niên",
        "news_source": "TUỔI TRẺ / LAO ĐỘNG",
        "summary": (
            "Ở nhóm các môn bóng tập thể tại Đại hội Thể thao toàn quốc 2026, thể thao TP.HCM thống trị mạnh mẽ trong những trận đấu cuối tuần ngày 29 tháng 11. "
            "Tâm điểm là trận chung kết futsal nam nảy lửa giữa TP.HCM và Hà Nội, nơi đội bóng mang tên Bác lội ngược dòng giành chiến thắng tưng bừng 5-2 để chấm dứt đúng 12 năm chờ đợi tấm huy chương vàng Đại hội. "
            "Trên sàn đấu bóng rổ nữ, cặp chị em song sinh Việt kiều Trương Thảo Vy và Trương Thảo My phối hợp ăn ý giúp TP.HCM hủy diệt Công an nhân dân 96-31 để hiên ngang tiến vào chung kết gặp Hà Nội. "
            "Ở môn bóng đá nữ Đại hội, trận tranh huy chương vàng cũng sớm được xác định là cuộc đọ sức nhiều duyên nợ giữa TP.HCM và Thái Nguyên. "
            "Trong khi đó tại môn bóng đá nam U21, Công an nhân dân đánh bại Huế 5-1 còn Quân đội vượt qua Đắk Lắk 3-1 để trở thành hai đại diện đầu tiên góp mặt tại vòng bán kết."
        ),
        "stat_badges": {
            "2": {"label": "CHUNG KẾT FUTSAL NAM", "value": "TP.HCM 5-2 HÀ NỘI", "sub": "Giải cơn khát vàng Đại hội suốt 12 năm"},
            "3": {"label": "BÓNG RỔ NỮ BÁN KẾT", "value": "TP.HCM THẮNG 96-31 CAND", "sub": "Song sinh Trương Thảo Vy - Thảo My tỏa sáng"},
            "5": {"label": "BÓNG ĐÁ NAM U21", "value": "CAND & QUÂN ĐỘI VÀO BÁN KẾT", "sub": "Thắng đậm Huế 5-1 và Đắk Lắk 3-1"},
        },
        "source_refs": [
            ("24.11.2026", 8), ("30.11.2026", 6), ("30.11.2026", 7), ("30.11.2026", 8),
        ],
        "sentence_refs": {
            1: [("30.11.2026", 6), ("30.11.2026", 7)],
            2: [("30.11.2026", 6)],
            3: [("30.11.2026", 7)],
            4: [("24.11.2026", 8)],
            5: [("30.11.2026", 8)],
        },
    },
    {
        "id": 10,
        "group": "CỜ TƯỚNG & BILLIARDS VIỆT NAM",
        "title": "Lão tướng Nguyễn Thành Bảo hạ Lại Lý Huynh ở Đại hội & Mã Minh Cẩm ngược dòng PBA Tour",
        "source": "Tuổi Trẻ / Thanh Niên / VnExpress",
        "news_source": "TUỔI TRẺ / THANH NIÊN",
        "summary": (
            "Làng cờ tướng và billiards Việt Nam tuần qua ghi dấu những cuộc đối đầu giàu kịch tính giữa kinh nghiệm trận mạc và sức trẻ. "
            "Sau khi bắt cặp cùng Nguyễn Minh Nhật Quang giành chiến thắng ở nội dung cờ đôi nam cho TP.HCM và vươn lên hạng 35 hệ số Elo cờ tiêu chuẩn thế giới, nhà vô địch thế giới Lại Lý Huynh bất ngờ gục ngã ở chung kết cờ nhanh đơn nam ngày 29 tháng 11. "
            "Lão tướng 48 tuổi Nguyễn Thành Bảo thi đấu sắc bén để đánh bại Lý Huynh trong ván quyết định, mang về tấm huy chương vàng danh giá cho đoàn Đồng Nai. "
            "Tại sân chơi billiards carom 3 băng PBA Tour danh giá ở Hàn Quốc, cơ thủ Mã Minh Cẩm tạo nên màn lội ngược dòng nghẹt thở để quật ngã cựu số một thế giới người chủ nhà Kim Jun-tae. "
            "Trong nước, môn bi-a tại Đại hội cũng chứng kiến bất ngờ lớn khi cựu tài xế taxi Chu Việt Hoàng vượt qua Hoàng Sao để vô địch pool 9 bi, còn đương kim vô địch châu Á Nguyễn Đức Yến Sinh sớm dừng bước."
        ),
        "stat_badges": {
            "3": {"label": "CỜ TƯỚNG ĐẠI HỘI 29/11", "value": "NGUYỄN THÀNH BẢO ĐOẠT HCV", "sub": "Lão tướng 48 tuổi đánh bại ĐKVĐ thế giới Lại Lý Huynh"},
            "4": {"label": "BILLIARDS PBA TOUR", "value": "MÃ MINH CẨM HẠ KIM JUN-TAE", "sub": "Ngược dòng đánh bại cựu số 1 thế giới"},
        },
        "source_refs": [
            ("24.11.2026", 9), ("24.11.2026", 10), ("25.11.2026", 11),
            ("27.11.2026", 7), ("27.11.2026", 8), ("30.11.2026", 9),
        ],
        "sentence_refs": {
            1: [("27.11.2026", 7), ("27.11.2026", 8)],
            2: [("24.11.2026", 9), ("27.11.2026", 7)],
            3: [("30.11.2026", 9)],
            4: [("27.11.2026", 8)],
            5: [("24.11.2026", 10), ("25.11.2026", 11)],
        },
    },

    # --------------------------------------------------------------------------
    # TUYẾN 2: THỂ THAO QUỐC TẾ (11 - 20)
    # --------------------------------------------------------------------------
    {
        "id": 11,
        "group": "KHỦNG HOẢNG MANCHESTER UNITED",
        "title": "Thảm họa kép của Man Utd: Thua Liverpool 0-4, hòa hỗn loạn Sporting CP & gục ngã 0-4 trước Brentford",
        "source": "BBC Sport / Sky Sports / The Guardian",
        "news_source": "BBC SPORT / SKY SPORTS",
        "summary": (
            "Tuần lễ từ 23 đến 29 tháng 11 trở thành quãng thời gian đen tối bậc nhất lịch sử cận đại của câu lạc bộ Manchester United dưới triều đại tân huấn luyện viên Mauricio Pochettino. "
            "Sau trận thảm bại 0-4 trước đại kình địch Liverpool tại Anfield đầu tuần và trận hòa hỗn loạn 2-2 với Sporting CP tại Champions League dù Bruno Fernandes lập cú đúp trong hai phút, cơn ác mộng tiếp tục ập xuống tối thứ Bảy 28 tháng 11. "
            "Ngay trong trận ra mắt sân nhà Old Trafford tại Ngoại hạng Anh, Quỷ đỏ thua thảm Brentford 0-4 khi Callum Wilson ghi cú đúp trước khi Kristoffer Ajer và Kevin Schade ấn định thắng lợi sân khách đầu tiên cho Bầy ong tại đây sau 89 năm. "
            "Chuỗi kết quả tệ hại khiến báo động đỏ vang lên về phong độ thủ môn Senne Lammens, nguy cơ rớt hạng của đội bóng từng được tính lên tới 27,48 phần trăm cùng những đồn đoán thượng tầng Old Trafford sắp biến động. "
            "May mắn cho Manchester United là đối thủ xếp sau Crystal Palace để thua Hull City 2-3 ở loạt trận sau đó, giúp thầy trò Pochettino tạm tránh rơi xuống đáy bảng với vị trí thứ 19 mong manh."
        ),
        "stat_badges": {
            "2": {"label": "THẢM HỌA ANFIELD", "value": "LIVERPOOL 4-0 MAN UTD", "sub": "Kỷ lục ra mắt tệ nhất 100 năm của HLV Pochettino"},
            "3": {"label": "OLD TRAFFORD 28/11", "value": "MAN UTD 0-4 BRENTFORD", "sub": "Brentford thắng tại Old Trafford sau 89 năm chờ đợi"},
            "5": {"label": "BẢNG XẾP HẠNG", "value": "MAN UTD: HẠNG 19", "sub": "Tạm thoát vị trí chót bảng nhờ Palace thua Hull City"},
        },
        "source_refs": [
            ("EXTRA", 3), ("23.11.2026", 7), ("26.11.2026", 11),
            ("26.11.2026", 12), ("27.11.2026", 13), ("30.11.2026", 13),
        ],
        "sentence_refs": {
            1: [("EXTRA", 3), ("23.11.2026", 7)],
            2: [("23.11.2026", 7), ("26.11.2026", 11)],
            3: [("EXTRA", 3)],
            4: [("26.11.2026", 12), ("27.11.2026", 13)],
            5: [("30.11.2026", 13)],
        },
    },
    {
        "id": 12,
        "group": "ĐẠI CHIẾN ARSENAL - MAN CITY & BÃO VAR",
        "title": "Arsenal hòa nghẹt thở Man City 2-2, bão khiếu nại VAR & 4 ông lớn ép đổi chủ Man City",
        "source": "Sky Sports / The Guardian / VnExpress / BBC Sport",
        "news_source": "SKY SPORTS / THE GUARDIAN",
        "summary": (
            "Cuộc thư hùng đỉnh cao giữa Arsenal và Manchester City tại sân Emirates khép lại vòng 12 Ngoại hạng Anh tuần qua với sức nóng bùng nổ cả trên sân cỏ lẫn hậu trường pháp lý. "
            "Hai lần bị đối thủ vươn lên dẫn trước sau các pha lập công của Erling Haaland và Enzo Fernández, Pháo thủ vẫn kiên cường gỡ hòa 2-2 nhờ những bàn thắng quý giá từ Kai Havertz và Jurriën Timber. "
            "Ngay sau tiếng còi mãn cuộc, Manchester City lập tức gửi công văn lên ban tổ chức đòi giải thích ba quyết định VAR gây tranh cãi gồm tình huống để bóng chạm tay trong vòng cấm của Gyökeres, còn huấn luyện viên Mikel Arteta nhận án cấm chỉ đạo một trận. "
            "Trước đó ít ngày tại Champions League, đội bóng của Pep Guardiola cũng có trận hòa 2-2 cảm xúc trước Napoli trong đêm tri ân Kevin De Bruyne, còn Arsenal dứt điểm 30 lần vẫn bị Dortmund cầm chân 1-1. "
            "Ngoài đường pitch, Manchester City còn đối diện áp lực cực lớn khi bốn ông lớn Ngoại hạng Anh thuê luật sư đòi bồi thường và một nhóm câu lạc bộ chính thức đề xuất cơ quan quản lý độc lập buộc chủ sở hữu đội bóng phải bán câu lạc bộ."
        ),
        "stat_badges": {
            "2": {"label": "ĐẠI CHIẾN EMIRATES", "value": "ARSENAL 2-2 MAN CITY", "sub": "Havertz và Timber giúp Pháo thủ hai lần gỡ hòa"},
            "3": {"label": "BÃO TRỌNG TÀI", "value": "MAN CITY KHIẾU NẠI 3 LỖI VAR", "sub": "HLV Mikel Arteta bị cấm chỉ đạo 1 trận"},
            "5": {"label": "SÓNG GIÓ THƯỢNG TẦNG", "value": "4 CLB ĐÒI KIỆN BỒI THƯỜNG", "sub": "Đề xuất cơ quan độc lập buộc Man City đổi chủ"},
        },
        "source_refs": [
            ("30.11.2026", 10), ("30.11.2026", 11), ("25.11.2026", 14),
            ("25.11.2026", 15), ("27.11.2026", 14), ("28.11.2026", 13),
        ],
        "sentence_refs": {
            1: [("30.11.2026", 10), ("28.11.2026", 13)],
            2: [("30.11.2026", 10)],
            3: [("30.11.2026", 11)],
            4: [("25.11.2026", 14), ("25.11.2026", 15)],
            5: [("27.11.2026", 14), ("28.11.2026", 13)],
        },
    },
    {
        "id": 13,
        "group": "CHELSEA KHỦNG HOẢNG & HIỆN TƯỢNG BOURNEMOUTH",
        "title": "Chelsea thua trận thứ 3 liên tiếp trước Forest, Liverpool hòa Everton & Bournemouth lập kỷ lục 11 trận",
        "source": "The Guardian / BBC Sport / Dân Trí",
        "news_source": "THE GUARDIAN / BBC SPORT",
        "summary": (
            "Bên cạnh nỗi thất vọng của thành Manchester, hai ông lớn khác của Ngoại hạng Anh là Chelsea và Liverpool cũng trải qua một tuần thi đấu đáng quên. "
            "Đội chủ sân Stamford Bridge thua ngược Nottingham Forest 2-3 rạng sáng 28 tháng 11 để nối dài chuỗi ba thất bại liên tiếp, khiến trung vệ Wesley Fofana bị chính cổ động viên nhà la ó còn huấn luyện viên Xabi Alonso phải thừa nhận đội bóng đang lún sâu vào khủng hoảng. "
            "Liverpool dù thắng đậm Club Brugge 3-0 ở Champions League trong lần tái ngộ sau 48 năm nhưng lại đánh rơi chiến thắng ở derby Merseyside khi hòa Everton 1-1 sau pha phản lưới nhà của tân binh Jeremie Frimpong. "
            "Trong bức tranh tương phản của giải đấu hấp dẫn nhất hành tinh, hiện tượng Bournemouth khiến cả châu Âu thán phục khi lập kỳ tích ở Europa League dù mất người từ hiệp một trước khi hạ Fulham 2-1 cuối tuần để nâng chuỗi thắng liên tiếp lên 11 trận. "
            "Ở nhóm đội bóng tên tuổi khác, Tottenham thắng Sunderland 2-0 dù Savio nguy cơ nghỉ tới 80 ngày vì chấn thương, trong khi Newcastle thắng Brighton 1-0 giữa tin đồn Quỹ đầu tư Saudi Arabia cân nhắc rao bán tối đa 25 phần trăm cổ phần."
        ),
        "stat_badges": {
            "2": {"label": "KHỦNG HOẢNG STAMFORD BRIDGE", "value": "CHELSEA THUA 3 TRẬN LIỀN", "sub": "Thua Forest 2-3 • HLV Xabi Alonso thừa nhận bất ổn"},
            "3": {"label": "DERBY MERSEYSIDE", "value": "EVERTON 1-1 LIVERPOOL", "sub": "Tân binh Jeremie Frimpong phản lưới nhà phút 25"},
            "4": {"label": "HIỆN TƯỢNG CHÂU ÂU", "value": "BOURNEMOUTH: 11 TRẬN THẮNG", "sub": "Chuỗi chiến thắng liên tiếp ấn tượng trên mọi đấu trường"},
        },
        "source_refs": [
            ("28.11.2026", 10), ("28.11.2026", 11), ("26.11.2026", 14),
            ("30.11.2026", 12), ("27.11.2026", 10), ("30.11.2026", 14),
            ("26.11.2026", 19), ("28.11.2026", 14),
        ],
        "sentence_refs": {
            1: [("28.11.2026", 10), ("30.11.2026", 12)],
            2: [("28.11.2026", 10), ("28.11.2026", 11)],
            3: [("26.11.2026", 14), ("30.11.2026", 12)],
            4: [("27.11.2026", 10), ("30.11.2026", 14)],
            5: [("28.11.2026", 14), ("26.11.2026", 19)],
        },
    },
    {
        "id": 14,
        "group": "ĐỊA CHẤN LA LIGA",
        "title": "Real Madrid thua sốc Alavés 1-2 khi Bellingham dính thẻ đỏ, Barcelona thắng 5-1 bứt phá 6 điểm",
        "source": "The Guardian / VnExpress / Sky Sports / Marca",
        "news_source": "THE GUARDIAN / VNEXPRESS",
        "summary": (
            "Cuộc đua song mã tại La Liga bất ngờ đảo chiều chóng mặt chỉ trong hai ngày cuối tuần 28 và 29 tháng 11 khi Real Madrid sẩy chân khó tin ngay tại sân nhà Santiago Bernabéu. "
            "Hồi giữa tuần, thầy trò huấn luyện viên José Mourinho vừa thăng hoa vùi dập PSV 5-1 ở Champions League và nối dài mạch 10 trận thắng liên tiếp trên mọi đấu trường. "
            "Thế nhưng đến tối thứ Bảy 28 tháng 11, đội bóng Hoàng gia lại để Deportivo Alavés quật ngã 1-2 dù Kylian Mbappé rút ngắn tỷ số ở phút 69. "
            "Kịch tính dâng cao ở phút 86 khi ngôi sao Jude Bellingham ngã trong vòng cấm, trọng tài ban đầu cho Real Madrid hưởng phạt đền nhưng sau khi xem VAR đã hủy quyết định và rút thẻ vàng thứ hai truất quyền thi đấu của tiền vệ người Anh. "
            "Tận dụng cú trượt ngã của đại kình địch, Barcelona nhờ cú hat-trick chói sáng của Raphinha cùng màn trình diễn bùng nổ của Lamine Yamal đã đè bẹp Deportivo 5-1 để độc chiếm ngôi đầu và bỏ xa Real Madrid đúng sáu điểm."
        ),
        "stat_badges": {
            "3": {"label": "CÚ SỐC BERNABÉU 28/11", "value": "REAL MADRID 1-2 ALAVÉS", "sub": "Đứt mạch 10 trận thắng • Mbappé ghi bàn danh dự"},
            "4": {"label": "BIẾN SỐ PHÚT 86", "value": "BELLINGHAM THẺ ĐỎ", "sub": "VAR hủy phạt đền và truất quyền thi đấu ngôi sao Anh"},
            "5": {"label": "NGÔI ĐẦU LA LIGA", "value": "BARCELONA HƠN REAL 6 ĐIỂM", "sub": "Raphinha lập hat-trick trong trận thắng Deportivo 5-1"},
        },
        "source_refs": [
            ("EXTRA", 4), ("25.11.2026", 13), ("26.11.2026", 15), ("30.11.2026", 15),
        ],
        "sentence_refs": {
            1: [("EXTRA", 4)],
            2: [("25.11.2026", 13)],
            3: [("EXTRA", 4)],
            4: [("EXTRA", 4)],
            5: [("30.11.2026", 15), ("26.11.2026", 15)],
        },
    },
    {
        "id": 15,
        "group": "CHAMPIONS LEAGUE, BUNDESLIGA & SERIE A",
        "title": "Bayern thua sốc Lille mất Harry Kane, Neuer tính giải nghệ & Juventus thảm bại Como 0-3",
        "source": "The Guardian / BBC Sport / Sky Sports",
        "news_source": "THE GUARDIAN / BBC SPORT",
        "summary": (
            "Sân cỏ Đức, Pháp và Ý tuần qua liên tục chứng kiến những biến động lớn về lực lượng lẫn kết quả chuyên môn từ Champions League đến các giải vô địch quốc gia. "
            "Bayern Munich chịu tổn thất nặng khi tiền đạo chủ lực Harry Kane phải nghỉ thi đấu ba tháng vì chấn thương, kéo theo thất bại đầu tiên từ đầu mùa trước Lille của con trai huấn luyện viên Ancelotti trước khi bị Hamburg cầm hòa 0-0 cuối tuần. "
            "Trong khi đó, đại kình địch Dortmund gục ngã 1-2 trước Bayer Leverkusen ở vòng 11 Bundesliga và người hâm mộ bóng đá Đức xôn xao trước thông tin thủ môn kỳ cựu Manuel Neuer dự kiến giải nghệ vào cuối mùa giải. "
            "Tại nước Pháp, đương kim vô địch Champions League PSG lần đầu đánh rơi điểm số ở đấu trường châu Âu sau trận hòa 2-2 trước AS Roma kèm chấn thương nghỉ hết mùa của Désiré Doué, còn tân binh Bradley Barcola gây bão mạng vì cú sút đưa bóng thẳng ra biên. "
            "Trên đất Ý, Inter Milan vùi dập Genoa 4-0 sau trận hòa điên rồ Atalanta 4-4, AC Milan ngược dòng thắng 4-2 ở Europa League, còn Juventus gây sốc nặng khi thua đậm tân binh Como 0-3."
        ),
        "stat_badges": {
            "2": {"label": "BÃO TẠI MUNICH", "value": "KANE NGHỈ 3 THÁNG", "sub": "Bayern thua Lille và hòa Hamburg 0-0 cuối tuần"},
            "3": {"label": "BUNDESLIGA VÒNG 11", "value": "DORTMUND 1-2 LEVERKUSEN", "sub": "Thủ môn Manuel Neuer dự kiến giải nghệ cuối mùa"},
            "5": {"label": "SERIE A BIẾN ĐỘNG", "value": "INTER 4-0 • JUVENTUS 0-3", "sub": "Inter thắng đậm Genoa trong khi Juve thua sốc Como"},
        },
        "source_refs": [
            ("24.11.2026", 18), ("26.11.2026", 13), ("26.11.2026", 16),
            ("27.11.2026", 11), ("28.11.2026", 16), ("30.11.2026", 16), ("23.11.2026", 10),
        ],
        "sentence_refs": {
            1: [("26.11.2026", 13), ("23.11.2026", 10)],
            2: [("24.11.2026", 18), ("26.11.2026", 13)],
            3: [("30.11.2026", 16), ("28.11.2026", 16)],
            4: [("26.11.2026", 16), ("30.11.2026", 12)],
            5: [("27.11.2026", 11), ("30.11.2026", 16), ("23.11.2026", 10)],
        },
    },
    {
        "id": 16,
        "group": "RONALDO & CHUYỂN ĐỘNG FIFA",
        "title": "Ronaldo đối diện án phạt vì nhại trọng tài, Senegal đòi lại cúp châu Phi & FIFA chốt chủ nhà World Cup nữ",
        "source": "ESPN / The Guardian / Dân Trí",
        "news_source": "ESPN / THE GUARDIAN",
        "summary": (
            "Bên ngoài năm giải vô địch hàng đầu châu Âu, truyền thông thế giới tuần qua dậy sóng với nhiều câu chuyện pháp lý và cột mốc kỷ lục từ các siêu sao lớn. "
            "Siêu sao Cristiano Ronaldo nâng tổng số bàn thắng trong sự nghiệp lên mốc 987 bàn nhưng lập tức đối mặt nguy cơ bị treo giò tới bốn trận vì cử chỉ lấy tay che mắt chế nhạo trọng tài. "
            "Tại đấu trường châu Phi, Tòa án Trọng tài Thể thao CAS tạo tiền lệ chưa từng có khi ra phán quyết tước danh hiệu vô địch AFCON của Morocco để trao trả lại chiếc cúp cho đội tuyển Senegal. "
            "Ở cấp độ bóng đá trẻ và bóng đá nữ, FIFA chính thức phê duyệt hai liên danh gồm Mỹ - Mexico - Costa Rica - Jamaica đăng cai World Cup nữ 2031 và nhóm Vương quốc Anh tổ chức World Cup nữ 2035. "
            "Song song đó, bóng đá trẻ thế giới cũng xác định đủ 32 đội vào vòng knock-out U17 World Cup với tâm điểm Nhật Bản chạm trán Hàn Quốc, sau những kết quả gây sốc như U17 Tây Ban Nha thắng Fiji 15-0 hay U17 Pháp thua Saudi Arabia."
        ),
        "stat_badges": {
            "2": {"label": "SÓNG GIÓ SAUDI", "value": "RONALDO: 987 BÀN THẮNG", "sub": "Nguy cơ treo giò 4 trận vì cử chỉ nhại trọng tài"},
            "3": {"label": "PHÁN QUYẾT CAS", "value": "SENEGAL NHẬN LẠI CÚP", "sub": "Tước danh hiệu AFCON gây tranh cãi của Morocco"},
            "4": {"label": "CHỦ NHÀ FIFA", "value": "WORLD CUP NỮ 2031 & 2035", "sub": "Bắc Mỹ đăng cai 2031 • Vương quốc Anh tổ chức 2035"},
        },
        "source_refs": [
            ("25.11.2026", 17), ("26.11.2026", 17), ("25.11.2026", 18),
            ("24.11.2026", 21), ("28.11.2026", 5), ("24.11.2026", 20),
        ],
        "sentence_refs": {
            1: [("25.11.2026", 17), ("25.11.2026", 18)],
            2: [("25.11.2026", 17), ("26.11.2026", 17)],
            3: [("25.11.2026", 18)],
            4: [("24.11.2026", 21)],
            5: [("28.11.2026", 5), ("24.11.2026", 20)],
        },
    },
    {
        "id": 17,
        "group": "FORMULA 1 QATAR GP",
        "title": "Kimi Antonelli thắng áp đảo F1 Qatar GP cho Mercedes 1-2, Williams bị FIA phạt nặng",
        "source": "Sky Sports / Formula 1 / BBC Sport",
        "news_source": "SKY SPORTS / FORMULA 1",
        "summary": (
            "Đường đua Formula 1 tuần qua khép lại chặng đua Qatar Grand Prix tại trường đua Lusail với chiến thắng áp đảo của đội đua Mercedes. "
            "Dù đồng đội George Russell giành vị trí xuất phát đầu tiên trong ngày phân hạng thứ Bảy 28 tháng 11, tai nạn vướng mảnh vỡ dưới gầm xe ở chặng đua chính tối Chủ Nhật khiến Russell sụt giảm tốc độ đáng kể. "
            "Tận dụng thời cơ vàng, tay đua trẻ Kimi Antonelli bứt phá ngoạn mục để cán đích đầu tiên với khoảng cách lên tới hơn 31 giây, vẫn kịp cùng Russell khóa chặt hai vị trí nhất nhì cho Mercedes trong khi Oscar Piastri về thứ ba. "
            "Ở hậu trường đường đua tốc độ, đội đua Ferrari trải qua tuần lễ căng thẳng khi Lewis Hamilton liên tục gặp sự cố kỹ thuật còn Charles Leclerc phải lên tiếng phủ nhận các đặc quyền nội bộ. "
            "Trong khi đó, đội đua Williams chính thức nhận án phạt nặng từ Liên đoàn Ô tô Quốc tế FIA do vi phạm quy định vượt trần ngân sách tới 627000 bảng Anh."
        ),
        "stat_badges": {
            "3": {"label": "QATAR GRAND PRIX 29/11", "value": "ANTONELLI THẮNG HƠN 31 GIÂY", "sub": "Mercedes thống trị vị trí 1-2 • Oscar Piastri hạng 3"},
            "5": {"label": "ÁN PHẠT TỪ FIA", "value": "WILLIAMS VƯỢT TRẦN 627000 BẢNG", "sub": "Nhận án phạt tài chính vì chi tiêu vượt quy định"},
        },
        "source_refs": [
            ("30.11.2026", 17), ("28.11.2026", 18), ("27.11.2026", 20), ("26.11.2026", 23),
        ],
        "sentence_refs": {
            1: [("30.11.2026", 17), ("28.11.2026", 18)],
            2: [("28.11.2026", 18), ("30.11.2026", 17)],
            3: [("30.11.2026", 17)],
            4: [("27.11.2026", 20)],
            5: [("26.11.2026", 23)],
        },
    },
    {
        "id": 18,
        "group": "CHẤN ĐỘNG MOTOGP 2026",
        "title": "Huyền thoại Marc Márquez bất ngờ tuyên bố giải nghệ MotoGP ở tuổi 33 sau kỷ lục 8 lần vô địch",
        "source": "BBC Sport / Sky Sports / Crash.net",
        "news_source": "BBC SPORT / SKY SPORTS",
        "summary": (
            "Làng đua xe mô tô hai bánh thế giới trải qua tuần lễ chấn động với quyết định chia tay đường đua của một trong những tượng đài vĩ đại nhất lịch sử giải đấu. "
            "Chỉ ít ngày sau khi cán đích ở vị trí thứ tám tại chặng Bồ Đào Nha để chính thức san bằng kỷ lục tám lần vô địch thế giới MotoGP, Marc Márquez bất ngờ công bố quyết định giải nghệ ở tuổi 33 vào ngày 28 tháng 11. "
            "Trong thông điệp xúc động gửi người hâm mộ toàn cầu, tay đua người Tây Ban Nha cho biết cơ thể anh đã đi tới giới hạn chịu đựng sau nhiều năm chiến đấu với hàng loạt ca phẫu thuật chấn thương nghiêm trọng. "
            "Quyết định rút lui trên đỉnh cao vinh quang của Márquez ngay lập tức tạo ra khoảng trống lớn trên thị trường chuyển nhượng tay đua trước mùa giải 2027. "
            "Hàng loạt đồng nghiệp, chuyên gia và các đội đua hàng đầu đều đồng loạt gửi lời tri ân tới di sản lẫy lừng mà tay đua mang số hiệu 93 để lại cho MotoGP."
        ),
        "stat_badges": {
            "2": {"label": "CHẤN ĐỘNG NGÀY 28/11", "value": "MÁRQUEZ GIẢI NGHỆ TUỔI 33", "sub": "Rút lui ngay sau khi vô địch MotoGP lần thứ 8"},
            "3": {"label": "LÝ DO CHIA TAY", "value": "GIỚI HẠN CHẤN THƯƠNG", "sub": "Khép lại sự nghiệp lẫy lừng với số hiệu 93 huyền thoại"},
        },
        "source_refs": [
            ("28.11.2026", 17), ("23.11.2026", 14),
        ],
        "sentence_refs": {
            1: [("28.11.2026", 17), ("23.11.2026", 14)],
            2: [("28.11.2026", 17)],
            3: [("28.11.2026", 17)],
            4: [("23.11.2026", 14), ("28.11.2026", 17)],
            5: [("28.11.2026", 17), ("23.11.2026", 14)],
        },
    },
    {
        "id": 19,
        "group": "QUẦN VỢT THẾ GIỚI",
        "title": "Italy thắng Tây Ban Nha vô địch Davis Cup 4 năm liền, Jannik Sinner phẫu thuật lỡ Úc Mở rộng 2027",
        "source": "Sky Sports / BBC Sport / Dân Trí",
        "news_source": "SKY SPORTS / DÂN TRÍ",
        "summary": (
            "Quần vợt đỉnh cao thế giới tuần qua chứng kiến hai thái cực trái ngược xoay quanh nền quần vợt Italy từ giải đồng đội đến các tay vợt hàng đầu. "
            "Tại đấu trường Davis Cup 2026 sau khi vượt qua Cộng hòa Séc ở bán kết, đội tuyển Italy tiếp tục đánh bại Tây Ban Nha của Carlos Alcaraz với tỷ số 2-1 ở chung kết ngày 29 tháng 11. "
            "Chiến thắng quyết định ở trận đánh đôi của cặp Lorenzo Musetti và Andrea Vavassori giúp Italy thiết lập kỳ tích thống trị chiếc cúp bạc danh giá suốt bốn năm liên tiếp. "
            "Thế nhưng niềm vui của người hâm mộ xứ sở mỳ ống không trọn vẹn khi ngôi sao số một của họ là Jannik Sinner buộc phải lên bàn phẫu thuật đầu gối tại Phần Lan. "
            "Ca phẫu thuật xác nhận tay vợt này sẽ bỏ lỡ giải Grand Slam Australian Open 2027, đặt ra dấu hỏi lớn cho chặng mở màn mùa giải mới vốn vừa chứng kiến Alcaraz hạ Alexander Zverev để lần đầu vô địch ATP Finals."
        ),
        "stat_badges": {
            "2": {"label": "CHUNG KẾT DAVIS CUP 2026", "value": "ITALY 2-1 TÂY BAN NHA", "sub": "Vô địch 4 năm liên tiếp dù vắng Jannik Sinner"},
            "4": {"label": "HUNG TIN GRAND SLAM", "value": "SINNER MỔ ĐẦU GỐI", "sub": "Chính thức lỡ hẹn Australian Open đầu năm 2027"},
        },
        "source_refs": [
            ("30.11.2026", 18), ("28.11.2026", 20), ("27.11.2026", 17),
            ("27.11.2026", 18), ("23.11.2026", 12), ("24.11.2026", 25),
        ],
        "sentence_refs": {
            1: [("30.11.2026", 18), ("27.11.2026", 17)],
            2: [("30.11.2026", 18), ("28.11.2026", 20)],
            3: [("30.11.2026", 18)],
            4: [("27.11.2026", 17), ("24.11.2026", 25)],
            5: [("27.11.2026", 17), ("23.11.2026", 12)],
        },
    },
    {
        "id": 20,
        "group": "SIÊU ĐẠI CHIẾN QUYỀN ANH 200 TRIỆU USD",
        "title": "Chính thức chốt siêu đại chiến Tyson Fury gặp Anthony Joshua trị giá 200 triệu USD tại Cardiff",
        "source": "VnExpress / The Athletic / BBC Sport / Sky Sports",
        "news_source": "THE ATHLETIC / VNEXPRESS",
        "summary": (
            "Người hâm mộ quyền anh hạng nặng toàn cầu đón nhận tin vui lớn nhất trong năm khi màn thư hùng toàn Anh được chờ đợi nhất chính thức thành hiện thực. "
            "Đầu tuần qua, Tyson Fury gây chú ý khi lần đầu cởi mở về quãng thời gian từng bị chẩn đoán rối loạn tâm thần phân liệt trong lúc tập luyện giữ phong độ. "
            "Ngay sau khi được cấp phép thi đấu trở lại từ hội đồng y tế và ban tổ chức quyền anh Anh, mọi vướng mắc hợp đồng với phía Anthony Joshua đã nhanh chóng được tháo gỡ hoàn toàn. "
            "Theo công bố chính thức, hai cựu vương hạng nặng sẽ thượng đài vào ngày 11 tháng 12 tại sân vận động Cardiff xứ Wales với gói thù lao kỷ lục lên tới 200 triệu USD. "
            "Cùng với trận bảo vệ đai WBO giữa Daniel Dubois và Joseph Parker vừa được ấn định tại Manchester, làng quyền anh xứ sương mù chuẩn bị bước vào tháng 12 bùng nổ chưa từng có."
        ),
        "stat_badges": {
            "4": {"label": "SIÊU TRẬN ĐẤU CARDIFF", "value": "FURY VS JOSHUA • 11/12", "sub": "Quỹ thù lao kỷ lục 200 triệu USD sau 6 năm chờ đợi"},
            "5": {"label": "ĐẠI CHIẾN ĐAI WBO", "value": "DUBOIS ĐẤU PARKER", "sub": "Chốt lịch bảo vệ đai hạng nặng tại Manchester"},
        },
        "source_refs": [
            ("30.11.2026", 21), ("28.11.2026", 19), ("24.11.2026", 26), ("26.11.2026", 24),
        ],
        "sentence_refs": {
            1: [("30.11.2026", 21), ("28.11.2026", 19)],
            2: [("24.11.2026", 26)],
            3: [("28.11.2026", 19)],
            4: [("30.11.2026", 21)],
            5: [("26.11.2026", 24)],
        },
    },

    # --------------------------------------------------------------------------
    # MỤC 21: ĐIỂM NHANH CÁC TIN THỂ THAO NỔI BẬT KHÁC TRONG TUẦN
    # --------------------------------------------------------------------------
    {
        "id": 21,
        "group": "ĐIỂM NHANH THỂ THAO THẾ GIỚI",
        "title": "Vua cờ 2026 đổi chiều ván 5, Pháp vô địch Rugby giây cuối & địa chấn AFC Cup của Campuchia",
        "source": "The Guardian / Tuổi Trẻ / Sky Sports / BBC Sport",
        "news_source": "THE GUARDIAN / SKY SPORTS",
        "summary": (
            "Khép lại bản tin tổng hợp tuần là những diễn biến ấn tượng khác trên bản đồ thể thao quốc tế những ngày qua. "
            "Tại trận tranh ngôi Vua cờ Thế giới 2026, kỳ thủ Uzbekistan Javokhir Sindarov tận dụng sai lầm cạn giờ của đương kim vô địch Gukesh Dommaraju ở nước thứ 31 ván năm để giành chiến thắng và vươn lên dẫn trước 3-2. "
            "Trên sân cỏ bầu dục Nations Championship, đội tuyển Pháp ghi try quyết định ngay ở giây bù giờ cuối cùng để đánh bại Nam Phi 40-34 và nâng cao chiếc cúp vô địch. "
            "Ở đấu trường bóng đá Đông Nam Á, câu lạc bộ Svay Rieng của Campuchia gây địa chấn lớn khi quật ngã đại diện Nhật Bản Machida Zelvia 2-0 tại AFC Champions League Two. "
            "Bên cạnh đó là hàng loạt tin nóng như đội bóng bầu dục Mỹ Pittsburgh Steelers sa thải ngôi sao Aaron Rodgers, cựu tuyển thủ Anh Raheem Sterling nhận án 12 tháng tù treo, thần đồng cờ tướng 10 tuổi Quách Đinh Nam lập kỷ lục 70 năm Trung Quốc và thần đồng cricket 15 tuổi Vaibhav Sooryavanshi ghi 204 điểm phá kỷ lục thế giới."
        ),
        "stat_badges": {
            "2": {"label": "VUA CỜ THẾ GIỚI 2026", "value": "SINDAROV DẪN 3-2 GUKESH", "sub": "Tận dụng sai lầm cạn giờ ở nước thứ 31 ván năm"},
            "3": {"label": "RUGBY NATIONS CHAMPIONSHIP", "value": "PHÁP 40-34 NAM PHI", "sub": "Ghi điểm giây bù giờ cuối cùng đoạt ngôi vô địch"},
            "4": {"label": "ĐỊA CHẤN ĐÔNG NAM Á", "value": "SVAY RIENG 2-0 MACHIDA", "sub": "Chiến thắng gây sốc của đại diện Campuchia ở Cúp C2"},
        },
        "source_refs": [
            ("30.11.2026", 19), ("30.11.2026", 20), ("27.11.2026", 9),
            ("26.11.2026", 20), ("26.11.2026", 22), ("25.11.2026", 21), ("25.11.2026", 22),
        ],
        "sentence_refs": {
            1: [("30.11.2026", 19), ("30.11.2026", 20)],
            2: [("30.11.2026", 19)],
            3: [("30.11.2026", 20)],
            4: [("27.11.2026", 9)],
            5: [("26.11.2026", 22), ("26.11.2026", 20), ("25.11.2026", 21), ("25.11.2026", 22)],
        },
    },
]
