# -*- coding: utf-8 -*-
"""
daily_06_12_data.py — Dữ liệu kịch bản & kế hoạch hình ảnh bản tin 16:9 ngày 06.12.2026
Tuân thủ quy chuẩn:
  - Mở đầu (00): Fast-Cut & 4 Cột Màn Trập (intro_mode='shutter_trailer', ngày 06 chẵn)
    & Thoại Open-Loop Hook (22–28s, Zero-Spoiler, post_pause_sec=0.75)
  - 26 bản tin chính độc lập (01–26): Thế giới & Tin nóng trước (01–17) -> Việt Nam & Khu vực sau (18–26),
    1 sự kiện / 1 vấn đề = 1 tin (Anti-Bundling), luân phiên Nam/Nữ
  - Mục 27 (CÁC TIN THỂ THAO KHÁC): 100% Giọng Nữ Ngọc Huyền điểm nhanh 14 tin bên lề
  - Thị giác v2.5 chống khuôn mẫu: chỉ gắn `sentence_charts` có chọn lọc cho 10 tin giàu số liệu/quote nhất,
    16 tin còn lại giữ thuần ảnh báo chí đa tầng
  - Tin 15 (Janusz Magdon qua đời): áp dụng Memorial Grayscale trong prepare_daily_06_12.py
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


# ── URL ảnh báo chí sạch HD 05.12 – 06.12.2026 (Việt Nam & Thế giới) ──

# Tin 01: CĐV Man Utd chặn xe buýt Carrington
VNE_MU_BUS_1 = "https://i1-thethao.vnecdn.net/2026/12/06/a-nh-ma-n-hi-nh-lu-1796517359-7989-1796517386.png?w=1200&h=675&q=100&dpr=1&fit=crop&s=szJSYTWjbeBmOkwSprHqhA"
VNE_MU_BUS_2 = "https://i1-thethao.vnecdn.net/2026/12/05/Man-Utd-Coventry-6093-1796487263.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=xTcxD3qChpHYZoDOA3-tcw"
VNE_MU_POCH_BUS = "https://i1-thethao.vnecdn.net/2026/12/05/Pochettino-1796477472-4710-1796477719.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=AJLj-MJj_CANiFSd8itn8A"
VNE_MU_BANNER = "https://i1-thethao.vnecdn.net/2026/12/06/A-nh-ma-n-hi-nh-2026-12-06-lu-5866-1426-1796517042.png?w=1020&h=0&q=100&dpr=1&fit=crop&s=0gwG2c6NWSvXnj_uleXQwQ"
DT_MU_POLICE = "https://cdnphoto.dantri.com.vn/3N1SxyAzW3d1v6KjQA_Vq04tsAQ=/thumb_w/2040/2026/12/05/man-utd-4-1796484319680.jpg"
GUA_MU_PROTEST = "https://i.guim.co.uk/img/media/97580415980cb97c9219e9a3d5bfb1b9fcd79e99/0_0_6000_4000/master/6000.jpg?width=1200&dpr=1&s=none&crop=none"

# Tin 02: Man Utd 3-1 Coventry
SKY_MU_CUNHA = "https://e0.365dm.com/26/12/1600x900/skysports-matheus-cunha-man-utd_7425291.jpg?20261205164856&outputformat=webp"
VNE_MU_CUNHA_2 = "https://i1-thethao.vnecdn.net/2026/12/06/ta-i-xuo-ng-3-jpeg-1796516264-6742-1796516660.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=GORF4lLf8QBEZcA92i3eSQ"
VNE_MU_MAGUIRE = "https://i1-thethao.vnecdn.net/2026/12/06/man-utd-da-i-tha-ng-1796492683-6295-1796492782.jpg?w=1200&h=675&q=100&dpr=1&fit=crop&s=kRvqYQiiwZduhRJ8igBFUw"
TN_MU_POCH_WALK = "https://images2.thanhnien.vn/528068263637045248/2026/12/5/2026-12-05t184452z770999757up1emc51ftho4rtrmadp3soccer-england-mun-cov-17964992647511376474215.jpg"
TN_MU_RED = "https://images2.thanhnien.vn/528068263637045248/2026/12/5/2026-12-05t170029z1215401328up1emc51aqheyrtrmadp3soccer-england-mun-cov-17964920038951623837964.jpg"

# Tin 03: Bruno Fernandes 75+ bàn & 75+ kiến tạo
DT_BRUNO_1 = "https://cdnphoto.dantri.com.vn/EcD2x5wjO8Z1WSNYeFcv8uxbukk=/zoom/1200_630/2026/12/06/manchester-uniteds-portuguese-midfielder-08-1127722062-cropped-1796517130362.jpg"
DT_BRUNO_2 = "https://cdnphoto.dantri.com.vn/07wslvGKNdtsu0UHSlJDyQjnO2c=/thumb_w/1020/2026/12/06/celebrates-manchester-uniteds-cameroonian-1127722814-1796517115411.jpg"

# Tin 04: Chelsea 3-0 Liverpool
VNE_CHE_CAICEDO = "https://i1-thethao.vnecdn.net/2026/12/05/a-nh-ma-n-hi-nh-lu-c-179648222-4774-2436-1796482500.png?w=1200&h=675&q=100&dpr=1&fit=crop&s=Ete66ALz3kkT9gsysjki4g"
DT_CHE_BARCOLA = "https://cdnphoto.dantri.com.vn/xamEuc4zVYoqwILjR_8GN1J71aw=/thumb_w/1020/2026/12/05/chelsea-2-1796480039757.jpg"
GUA_CHE_EMEGHA = "https://i.guim.co.uk/img/media/77a1cc0a6a077f6b193ff6b5b1a2db686943ac64/876_0_4414_3532/master/4414.jpg?width=1200&dpr=1&s=none&crop=none"
GUA_CHE_ALONSO = "https://i.guim.co.uk/img/media/f8541f877586d2ed0c013a93805b30b87db6846f/370_0_5961_4770/master/5961.jpg?width=1200&dpr=1&s=none&crop=none"
VNE_CHE_ESTEVAO = "https://i1-thethao.vnecdn.net/2026/12/05/A-nh-ma-n-hi-nh-2026-12-05-lu-4299-2086-1796482500.png?w=1020&h=0&q=100&dpr=1&fit=crop&s=1koMpU8jVQIPQZN21sZvgQ"

# Tin 05: Brentford 1-1 Man City
SKY_BRE_THIAGO = "https://e0.365dm.com/26/12/1600x900/skysports-brentford-igor-thiago_7425700.jpg?20261205215445&outputformat=webp"
VNE_MC_THIAGO = "https://i1-thethao.vnecdn.net/2026/12/06/afp-d9lx2bu-v1-midres-17965141-6444-9360-1796514355.jpg?w=1200&h=675&q=100&dpr=1&fit=crop&s=AqUffEo68w3u7V22VflxEg"
GUA_MC_HAALAND = "https://i.guim.co.uk/img/media/30d35f8e93e0b59a49ef05105bde3f52398016a6/0_0_4527_3018/master/4527.jpg?width=1200&dpr=1&s=none&crop=none"
VNE_MC_MARESCA = "https://i1-thethao.vnecdn.net/2026/12/06/A-nh-ma-n-hi-nh-2026-12-06-lu-4901-8541-1796519383.png?w=1020&h=0&q=100&dpr=1&fit=crop&s=COj7crqeK9ajbm2-Bj8mWQ"

# Tin 06: Aston Villa 3-3 Crystal Palace
SKY_AVL_MBAYE = "https://e0.365dm.com/26/12/1600x900/skysports-ibrahim-mbaye-aston-villa_7425317.jpg?20261205170353&outputformat=webp"
GUA_AVL_MBAYE_2 = "https://i.guim.co.uk/img/media/65fb47f1775e820eb977520860aae59f34f9693a/0_0_4419_2685/master/4419.jpg?width=1200&dpr=1&s=none&crop=none"
GUA_PAL_MATETA = "https://i.guim.co.uk/img/media/63b33c1196bcd3d8c879f1bd252dc0e2586c6fd0/0_0_2700_1800/master/2700.jpg?width=1200&dpr=1&s=none&crop=none"

# Tin 07: Barcelona 4-1 Celta Vigo (Raphinha 100 bàn)
VNE_BAR_RAPH = "https://i1-thethao.vnecdn.net/2026/12/06/afp-d9ly964-v1-midres-fblespli-7027-8356-1796515231.jpg?w=1200&h=675&q=100&dpr=1&fit=crop&s=x4-2aJB1w7AZwI7IYslGmQ"
VNE_BAR_GAVI = "https://i1-thethao.vnecdn.net/2026/12/06/AFP-20261205-D9LV3EF-v1-MidRes-5001-8741-1796515231.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=hqCnftsXBoKNl0QqiefDMQ"
GUA_BAR_GORDON = "https://i.guim.co.uk/img/media/9eeef384dddf72a06f2ae4026eb20dd05bfdca2d/0_0_3298_2201/master/3298.jpg?width=1200&dpr=1&s=none&crop=none"
DT_BAR_2 = "https://cdnphoto.dantri.com.vn/CTAn1Ym7MTTn8Do5bnBNgOGotY8=/thumb_w/1020/2026/12/06/barca1-1796516251248.webp"

# Tin 08: Frosinone 4-4 Inter Milan
GUA_INT_ESPOSITO = "https://i.guim.co.uk/img/media/01a482686e232b52c3607091189527d49311885a/443_50_1631_1305/master/1631.jpg?width=1200&dpr=1&s=none&crop=none"

# Tin 10: Patrik Schick hat-trick Leverkusen 3-1 Gladbach
GUA_LEV_SCHICK = "https://i.guim.co.uk/img/media/dff79f66bbbdb543698c218d8f2261e760d95a34/0_0_5218_3479/master/5218.jpg?width=1200&dpr=1&s=none&crop=none"

# Tin 11: F1 Abu Dhabi - Isack Hadjar pole
GUA_F1_HADJAR_1 = "https://i.guim.co.uk/img/media/a25c9b3f1e3f5231d3aecf51dd0554b4decf10f5/472_0_4982_3985/master/4982.jpg?width=1200&dpr=1&s=none&crop=none"
GUA_F1_HADJAR_2 = "https://i.guim.co.uk/img/media/155b2c8499f4126bdd7156634b3c0b53c56f706f/1599_1142_3341_2004/master/3341.jpg?width=1200&dpr=1&s=none&crop=none"

# Tin 12: Snooker UK Championship - Wu Yize & Judd Trump
GUA_SNOOKER_WU = "https://i.guim.co.uk/img/media/5d0d441239c3c25be971a19e0e1899cd9a8ee168/0_0_4333_2889/master/4333.jpg?width=1200&dpr=1&s=none&crop=none"
GUA_SNOOKER_TRUMP = "https://i.guim.co.uk/img/media/12d0f4c21563368f7ffdc2e1eba6ace12375d7ae/579_611_4236_3389/master/4236.jpg?width=1200&dpr=1&s=none&crop=none"
SKY_SNOOKER_TRUMP = "https://e0.365dm.com/26/12/1600x900/skysports-judd-trump-uk-championship-snooker_7423520.jpg?20261203160216&outputformat=webp"

# Tin 13: Bơi ngắn Bắc Kinh - Marchand, Sam Short, Jenna Forrester
GUA_SWIM_SHORT = "https://i.guim.co.uk/img/media/47c32befbe6eb140880e2bf79d13b1732f85afbc/585_0_2915_2333/master/2915.jpg?width=1200&dpr=1&s=none&crop=none"
GUA_SWIM_FORRESTER = "https://i.guim.co.uk/img/media/6c7d95bcd492666b0124a8fddd2f3d49bcab4983/495_0_4948_3958/master/4948.jpg?width=1200&dpr=1&s=none&crop=none"

# Tin 15: Bi kịch sàn đấu Ba Lan - Janusz Magdon (sẽ chuyển Grayscale)
GUA_MAGDON = "https://i.guim.co.uk/img/media/6e49de91a96d0dc02159338185930d68b61d85c8/0_171_1070_855/master/1070.jpg?width=1200&dpr=1&s=none&crop=none"
DT_MAGDON = "https://cdnphoto.dantri.com.vn/PwpHseQHg1kR35mdJa0CcQBi-7g=/thumb_w/1020/2026/12/05/mma-17964385491361065207749-0-0-435-830-crop-17964385539201065184308-1796472545218.jpg"

# Tin 16: Tuyển nữ Anh & Cộng hòa Ireland dự World Cup nữ 2027
GUA_ENG_RUSSO = "https://i.guim.co.uk/img/media/bed458cc9fe290b4f28126eb8dedcdb04b7e592a/441_0_4747_3798/master/4747.jpg?width=1200&dpr=1&s=none&crop=none"
GUA_ENG_MEAD = "https://i.guim.co.uk/img/media/0c4e204366bf5e5582dc4e74e2dde00453932c16/0_0_3781_2521/master/3781.jpg?width=1200&dpr=1&s=none&crop=none"
SKY_ENG_WIEGMAN = "https://e0.365dm.com/26/12/1600x900/skysports-sarina-wiegman-england-women_7425598.jpg?20261205200852&outputformat=webp"
SKY_IRL_WIN = "https://e0.365dm.com/26/12/1600x900/skysports-football-world-cup_7425605.png?20261205201751&outputformat=webp"

# Tin 17: Tiger Woods vòng 3 Hero World Challenge
SKY_TIGER_R3 = "https://e0.365dm.com/26/12/1600x900/skysports-tiger-woods-hero-world-challenge_7425551.jpg?20261205193342&outputformat=webp"
VNE_TIGER_R3 = "https://i1-thethao.vnecdn.net/2026/12/06/a-nh-ma-n-hi-nh-lu-c-179651807-1225-6370-1796518318.png?w=1200&h=675&q=100&dpr=1&fit=crop&s=S27jJK0XK6l89q2jMHmUXg"

# Tin 18: Đồng Nai 2-0 HAGL
VNE_DN_LAM = "https://i1-thethao.vnecdn.net/2026/12/05/935567359-1524579666223472-660-4907-6492-1796473878.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=gPvnTr-aDI9nLmthDq4xSA"
VNE_DN_LOC = "https://i1-thethao.vnecdn.net/2026/12/05/938365406-1470262534530811-860-5578-5262-1796473878.jpg?w=1020&h=0&q=100&dpr=1&fit=crop&s=NRQf2GDQ8y728XDv6H8jHw"
DT_HAGL_DN = "https://cdnphoto.dantri.com.vn/uIdcMM86owKh5B6MheXuGSfgXEw=/thumb_w/1020/2026/12/05/93204492317065145478059197905935200800612313n-cropped-1796478240438.jpg"
TT_HAGL_TRAI = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/5/hagl-phai-va-dong-nai-17964776535251067915123-171-0-1511-2560-crop-17964776752901280163396.jpg"
TN_HAGL_1 = "https://images2.thanhnien.vn/528068263637045248/2026/12/5/edit-hagl-vs-tpdn-minh-tran2-17964707968571035345388.jpeg"
TN_HAGL_2 = "https://images2.thanhnien.vn/528068263637045248/2026/12/5/edit-hagl-vs-tpdn-minh-tran1-17964714006711181556437.jpeg"

# Tin 19: Bắc Ninh 3-1 Hồng Lĩnh Hà Tĩnh
TT_BN_1 = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/5/17964726424874284159376153925538g42868504393766253230c3377db2fd6439a774192b68580902d-17964854255371650666784-49-0-995-1807-crop-17964872302401868600975.jpg"
TT_BN_2 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/12/5/2w4a9501-17964853312411287210918.jpg"

# Tin 20: Giải hạng nhất Hưng Yên 2-1 Lâm Đồng & CAND 0-0 Thái Nguyên
TT_HY_1 = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/5/le-minh-binh-an-mung-ban-thang-cho-hung-yen-1796479674795631266235-48-118-754-1466-crop-17964840662881245583495.jpg"
TT_CAND_MV = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/5/minh-vuong-17953607466571039664145-0-0-461-880-crop-17964837960081716067849.jpeg"
TN_CAND_PHILONG = "https://images2.thanhnien.vn/zoom/1200_630/528068263637045248/2026/12/5/anh-man-hinh-2026-12-05-luc-194605-17964747811951985910940-165-0-829-1268-crop-1796475178299530218045.png"

# Tin 21: AFC đổi thể thức U17 châu Á
TT_AFC_U17 = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/6/92425771911537431303531061886411343375637989n11zon-17956078607472088225645-230-121-1172-1919-crop-1796515840055741081199.jpg"

# Tin 22: Chung kết MMA Đại hội 2026
TN_MMA_DUYNHAT = "https://images2.thanhnien.vn/528068263637045248/2026/12/5/22a2-1796480857335131651278.jpg"
TT_MMA_1 = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/5/179647549833120664181444029384276225853887195716592518872fa03c4d161c2d41ff441e3eb03-1796475831026425675902-90-90-1175-2162-crop-17964761733802069414853.jpg"
TT_MMA_2 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/5/179647548173620664181444029384276225853887195716592f3911ce8bfe0cb341ca4e837b8db0dd5-17964758310101918968476.jpg"
TT_MMA_3 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/5/1796475481449206641814440293842762258538871957165929536e65f1a69b2df75caa118dc678874-17964758310177925294.jpg"
TT_MMA_ARENA = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/5/179647565384520664181444029384276225853887195716592e71f8e18f68236dbfb7c092d54f2602b-17964758310351207103482.jpg"

# Tin 23: BXH huy chương Đại hội 05/12
DT_DH_DIENKINH = "https://cdnphoto.dantri.com.vn/JZ5YHWUtW0-Qb916fVZdNoMMyX8=/thumb_w/1020/2026/12/05/tphcm1ht5-12-26-1796468424805.jpeg"
DT_DH_BONGRO = "https://cdnphoto.dantri.com.vn/hRj76jUSiVoCZNJPYIwBQhO_080=/thumb_w/1020/2026/12/05/tphcm2ht5-12-26-1796468428124.jpeg"
DT_DH_BONGDA = "https://cdnphoto.dantri.com.vn/lAqrObWM-c-lIom34tM5Ie7Qy4E=/thumb_w/1020/2026/12/05/tphcm6ht5-12-26-1796468432434.jpg"
TT_DH_HUONG = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/6/nguyen-thi-huong-edit-17951741843161716410434-177-0-1224-2000-crop-17965215146681764590447.jpg"

# Tin 24: Tứ kết bóng chuyền Đại hội
TT_BC_TPHCM = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/5/bong-chuyen-tphcm-1796484930835786669838-236-0-1204-1848-crop-17964870340251030379269.jpeg"
DT_BC_1 = "https://cdnphoto.dantri.com.vn/JUpGhiguF2FaY7If8bVl3vdQNuM=/thumb_w/1020/2026/11/30/bongchuyen1nhuhuy30-11-26-1796039036206.jpeg"

# Tin 25: Team Flash PMGC 2026
TT_FLASH_1 = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/5/frvczpkpxfrjg5b4ouzaf088kgashpbb1uxayoykfn7rli3pinstcaqy8qoiqdsserpxug0aysf2lrizu2nojsl6w50srxzdgb4oobkh1jis6iz9atb-1796484-31-0-596-1079-crop-1796487145998766188672.jpeg"
TT_FLASH_2 = "https://cdn2.tuoitre.vn/471584752817336320/2026/12/5/zxnakl8tbhtsimbryfa4frsxaiefrvczpkpxfrjg5b4ouzaf088kgashpbb1uxayoykfn7rli3pinstcaqy8qoiqdsserpxug0aysf2lrizu2nojsl6w50srxzdgb4oobkh1jis6iz9atb-1796484492229483453849.jpeg"

# Tin 26: Taekwondo VN chia tay Kim Kil Tae
TT_TAEK_KIM = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/5/1024-1796463272374119104570-20-0-1196-2246-crop-17964632978081202573676.jpg"
TT_TAEK_KIM_2 = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/12/5/khoi6327-1796458247763194243643.jpg"
TT_TAEK_IRAN = "https://cdn2.tuoitre.vn/thumb_w/730/471584752817336320/2026/12/5/base64-17964619162261675680696.jpeg"

# Tin 27: Các tin thể thao khác
SKY_LAWRIE_DARTS = "https://e0.365dm.com/26/12/1600x900/skysports-mitchell-lawrie-darts_7425683.jpg?20261205214357&outputformat=webp"
SKY_CELTIC = "https://e0.365dm.com/26/12/1600x900/skysports-celtic-james-forrest_7425324.jpg?20261205174635&outputformat=webp"
SKY_HEARTS = "https://e0.365dm.com/26/12/1600x900/skysports-hearts-josh-mcpake_7425546.jpg?20261205192522&outputformat=webp"
GUA_RUGBY_LEIC = "https://i.guim.co.uk/img/media/9aa5e3e8a8a123b8c3675cb3e945c700592c5ae8/1218_541_2895_2316/master/2895.jpg?width=1200&dpr=1&s=none&crop=none"
GUA_WBBL_SIXERS = "https://i.guim.co.uk/img/media/9cee5772ed0e373ec072f2817b019a2c231cea88/317_0_3839_3071/master/3839.jpg?width=1200&dpr=1&s=none&crop=none"
GUA_USWNT_MEX = "https://i.guim.co.uk/img/media/fa2037ef138632487cebd150186dd31cd39ec95b/0_0_3128_2085/master/3128.jpg?width=1200&dpr=1&s=none&crop=none"
GUA_SPURS_ARS = "https://i.guim.co.uk/img/media/9652c0870384681d33c850bf7b0805c8b33e7cc2/0_100_2365_1550/master/2365.jpg?width=1200&dpr=1&s=none&crop=none"
DT_NGUYEN_LUC = "https://cdnphoto.dantri.com.vn/w_Q1cxARnU4F5vyyFRZbwklpgQc=/thumb_w/1020/2026/12/05/92063809930082510295678347978493072099714192n-1795456214149-1796447421366.jpg"
TT_LE_PHAT = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/5/le-phat-178973860130245605903-0-0-579-1105-crop-1796466767538956809382.jpeg"
TT_RALLY_QT = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/5/truong-son-rally-8199-1796458487351827943620-193-161-889-1490-crop-1796459235663197425509.jpg"
TT_MARATHON_HCM = "https://cdn2.tuoitre.vn/zoom/1200_630/471584752817336320/2026/12/5/17964709461491771796994463153727533169181086747963636d8f102d43b7e9a7ec031b09bb0405a-1796471048674103755625-0-131-1215-2452-crop-1796471562159381354014.jpg"
TN_BAU_DUC_CAM = "https://images2.thanhnien.vn/528068263637045248/2026/12/5/bau-duc-campuchia-1796450274192272593634.jpg"
TN_BILLIARDS_TQC = "https://images2.thanhnien.vn/528068263637045248/2026/12/5/wccr3-40-2-17964962167351952909746.jpeg"


# ── CẢNH MỞ ĐẦU (INTRO ID 00): SHUTTER TRAILER (Ngày chẵn 06) + OPEN-LOOP HOOK ──
INTRO_DATA: Dict[str, Any] = {
    "id": 0,
    "group": "MỞ ĐẦU BẢN TIN • 06.12",
    "title": "Toàn cảnh thể thao 06/12",
    "intro_mode": "shutter_trailer",
    "open_loop": True,
    "hide_title": True,
    "post_pause_sec": 0.75,
    "summary": (
        "Làn sóng biểu tình dữ dội tại đại bản doanh Carrington vừa suýt khiến một trận cầu Ngoại hạng Anh không thể lăn bóng. "
        "Cùng lúc đó, một đại chiến thành London lại rẽ sang bước ngoặt bất ngờ ở hiệp hai, còn cuộc đua ngôi đầu lại chứng kiến biến động vào phút 88. "
        "Ở đấu trường quốc nội, cục diện đáy bảng V-League cũng đảo chiều chóng mặt sau trận cầu sáu điểm tại phố núi Pleiku. "
        "Hãy cùng điểm qua toàn bộ những diễn biến nóng nhất ngay sau đây."
    ),
    "voice_segments": [
        {
            "voice_preset": "primary",
            "text": "Làn sóng biểu tình dữ dội tại đại bản doanh Carrington vừa suýt khiến một trận cầu Ngoại hạng Anh không thể lăn bóng.",
        },
        {
            "voice_preset": "secondary",
            "text": "Cùng lúc đó, một đại chiến thành London lại rẽ sang bước ngoặt bất ngờ ở hiệp hai, còn cuộc đua ngôi đầu lại chứng kiến biến động vào phút 88.",
        },
        {
            "voice_preset": "primary",
            "text": "Ở đấu trường quốc nội, cục diện đáy bảng V-League cũng đảo chiều chóng mặt sau trận cầu sáu điểm tại phố núi Pleiku.",
        },
        {
            "voice_preset": "secondary",
            "is_bridge": True,
            "text": "Hãy cùng điểm qua toàn bộ những diễn biến nóng nhất ngay sau đây.",
        },
    ],
    "source": "BBC Sport / The Guardian / VnExpress / Tuổi Trẻ",
    "news_source": "ĐIỂM ĐỌC THỂ THAO",
    "credit": "Reuters / AP / Tuổi Trẻ",
    "voice_preset": "mixed",
    "stat_badges": {
        "1": {"label": "NGOẠI HẠNG ANH", "value": "BIẾN ĐỘNG CARRINGTON"},
        "2": {"label": "CHÂU ÂU RỰC LỬA", "value": "BƯỚC NGOẶT HIỆP HAI"},
        "3": {"label": "V-LEAGUE & ĐẠI HỘI", "value": "ĐẢO CHIỀU KỊCH TÍNH"},
        "4": {"label": "BẢN TIN 06.12", "value": "ĐIỂM ĐỌC THỂ THAO"},
    },
    "slots": [
        _slot("sentence", 1, [_url(VNE_MU_BUS_1), _url(DT_MU_POLICE)], "AP / Getty Images", "CĐV chặn xe buýt tại Carrington"),
        _slot("sentence", 2, [_url(VNE_CHE_CAICEDO), _url(SKY_BRE_THIAGO)], "Reuters / Sky Sports", "Đại chiến London và phút 88 tại Gtech"),
        _slot("sentence", 3, [_url(VNE_DN_LAM), _url(TN_MMA_DUYNHAT)], "Đồng Nai FC / Thanh Niên", "V-League tại Pleiku và Đại hội 2026"),
        _slot("sentence", 4, [_url(GUA_F1_HADJAR_1), _url(GUA_SNOOKER_WU)], "The Guardian / PA", "Chuyển tiếp vào toàn cảnh bản tin thể thao 06/12"),
    ],
}


# ── 26 BẢN TIN CHÍNH ĐỘC LẬP + MỤC 27 CÁC TIN THỂ THAO KHÁC ──
NEWS_SPECS: List[Dict[str, Any]] = [
    # ═══════════════ CỤM 1: BÓNG ĐÁ & THỂ THAO THẾ GIỚI (01–17) ═══════════════
    {
        "id": 1,
        "group": "NGOẠI HẠNG ANH",
        "title": "CĐV Man Utd chặn xe buýt tại Carrington, trận gặp Coventry bị hoãn 95 phút",
        "summary": (
            "Hơn 100 cổ động viên Manchester United mặc đồ đen bất ngờ dựng hàng rào người bên ngoài trung tâm Carrington, chặn lối ra của xe buýt chở toàn đội. "
            "Làn sóng phản đối hướng thẳng vào gia đình Glazer cùng tỷ phú Jim Ratcliffe, khiến cuộc tiếp đón Coventry City tại vòng 14 Ngoại hạng Anh bị lùi giờ bóng lăn 95 phút. "
            "Giữa bầu không khí căng thẳng, huấn luyện viên Mauricio Pochettino phải trực tiếp ra cổng đối thoại với đại diện người hâm mộ, kêu gọi sự đoàn kết vượt qua cơn bão. "
            "Phải chờ lực lượng cảnh sát giải tỏa đám đông và hộ tống, đoàn xe của đội chủ nhà mới kịp tiến về sân Old Trafford."
        ),
        "source": "BBC Sport / The Guardian / VnExpress",
        "news_source": "BBC SPORT / THE GUARDIAN",
        "credit": "AP / Getty Images / PA",
        "voice_preset": "primary",
        "sentence_charts": {
            "3": {
                "kind": "editorial_quote",
                "kicker": "ĐỐI THOẠI GIỮA VÒNG VÂY Ở CARRINGTON",
                "title": "HLV Mauricio Pochettino lên tiếng với CĐV",
                "quote": "Chúng ta đang ở giữa cơn bão. Tôi hiểu các bạn biểu tình vì quan tâm đến câu lạc bộ, nhưng lúc này đội bóng cần thi đấu và giành chiến thắng.",
                "author": "Mauricio Pochettino",
                "role": "HLV trưởng Manchester United",
                "source_tag": "SKY SPORTS",
                "is_portrait": False,
            },
        },
        "slots": [
            _slot("title", 0, [_url(VNE_MU_BUS_1), _url(DT_MU_POLICE)], "AP / Getty Images", "CĐV chặn xe buýt Manchester United"),
            _slot("sentence", 1, [_url(VNE_MU_BUS_2), _url(GUA_MU_PROTEST)], "AP / PA", "Hơn 100 CĐV vây kín lối ra Carrington"),
            _slot("sentence", 2, [_url(VNE_MU_BANNER), _ddgs("Manchester United fans Old Trafford Glazer protest")], "Reuters / AP", "Biểu ngữ phản đối giới chủ Glazer và Ratcliffe"),
            _slot("sentence", 3, [_url(VNE_MU_POCH_BUS), _ddgs("Mauricio Pochettino talking fans Carrington")], "Telegraph / Reuters", "Pochettino xuống xe đối thoại với người hâm mộ"),
            _slot("sentence", 4, [_url(DT_MU_POLICE), _url(VNE_MU_BUS_1)], "Getty Images / AP", "Cảnh sát hộ tống xe buýt đội bóng rời sân tập"),
        ],
    },
    {
        "id": 2,
        "group": "NGOẠI HẠNG ANH",
        "title": "Vượt qua tâm bão biểu tình, Man Utd thắng Coventry 3-1 để giải cơn khát từ tháng 8",
        "summary": (
            "Bị giam chân trên xe buýt hơn ba tiếng đồng hồ trước giờ thi đấu, các cầu thủ Manchester United lại nhập cuộc đầy giận dữ khi bước ra thảm cỏ Old Trafford. "
            "Chỉ trong 10 phút đầu, Matheus Cunha lập cú đúp chớp nhoáng trước khi đội trưởng Bruno Fernandes sút tung lưới Coventry City ở phút 30, khép lại hiệp một với lợi thế 3-0. "
            "Sang hiệp hai, Jack Rudoni gỡ lại một bàn cho đội khách trên chấm phạt đền, nhưng Quỷ đỏ vẫn bảo toàn chiến thắng 3-1. "
            "Ba điểm đầu tay dưới triều đại Mauricio Pochettino giúp đội bóng chấm dứt chuỗi 11 trận không thắng từ tháng tám, vươn lên hạng 18 và chỉ còn kém nhóm an toàn một điểm."
        ),
        "source": "Sky Sports / BBC Sport / VnExpress",
        "news_source": "SKY SPORTS / VNEXPRESS",
        "credit": "Reuters / AP / Sky Sports",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(SKY_MU_CUNHA), _url(VNE_MU_MAGUIRE)], "Sky Sports / AP", "Man Utd thắng Coventry 3-1 tại Old Trafford"),
            _slot("sentence", 1, [_url(TN_MU_RED), _ddgs("Manchester United Coventry Old Trafford match")], "Reuters", "Quỷ đỏ nhập cuộc quyết tâm sau sự cố chậm giờ"),
            _slot("sentence", 2, [_url(VNE_MU_CUNHA_2), _url(SKY_MU_CUNHA)], "Reuters / Sky Sports", "Matheus Cunha lập cú đúp trong 10 phút đầu"),
            _slot("sentence", 3, [_url(VNE_MU_MAGUIRE), _ddgs("Jack Rudoni Coventry City Manchester United")], "AP / Getty Images", "Maguire chia vui cùng Cunha khi giữ vững chiến thắng"),
            _slot("sentence", 4, [_url(TN_MU_POCH_WALK), _ddgs("Mauricio Pochettino Old Trafford applause")], "Reuters", "Pochettino giải tỏa áp lực với chiến thắng đầu tay"),
        ],
    },
    {
        "id": 3,
        "group": "NGOẠI HẠNG ANH",
        "title": "Bruno Fernandes đi vào lịch sử Ngoại hạng Anh với cột mốc 75 bàn thắng và 75 kiến tạo",
        "summary": (
            "Một bàn thắng cùng hai đường chuyền dọn cỗ trước Coventry City, vừa đưa đội trưởng Bruno Fernandes bước vào ngôi đền huyền thoại của giải Ngoại hạng Anh. "
            "Ngôi sao Bồ Đào Nha đã chạm mốc 76 bàn thắng và 76 kiến tạo, trở thành cầu thủ thứ tám trong lịch sử giải đấu cán qua cột mốc kép 75 bàn và 75 kiến tạo. "
            "Tại Manchester United, anh cũng là gương mặt thứ ba làm được điều này sau hai tượng đài Ryan Giggs và Wayne Rooney."
        ),
        "source": "Goal.com / Dân Trí",
        "news_source": "GOAL.COM / DÂN TRÍ",
        "credit": "AFP / Getty Images",
        "voice_preset": "primary",
        "sentence_charts": {
            "2": {
                "kind": "hud_kpi_card",
                "badge": "NGÔI ĐỀN HUYỀN THOẠI NGOẠI HẠNG ANH",
                "big_value": "76 G + 76 A",
                "label": "Bruno Fernandes gia nhập nhóm 8 cầu thủ đạt tối thiểu 75 bàn và 75 kiến tạo",
                "sub": "Người thứ 3 trong lịch sử Man Utd sau Ryan Giggs & Wayne Rooney",
                "exit_fx": "zoom_dissolve",
            },
        },
        "slots": [
            _slot("title", 0, [_url(DT_BRUNO_1), _url(DT_BRUNO_2)], "AFP", "Bruno Fernandes lập cột mốc lịch sử Ngoại hạng Anh"),
            _slot("sentence", 1, [_url(DT_BRUNO_2), _ddgs("Bruno Fernandes Manchester United goal celebration")], "AFP / Getty Images", "Đội trưởng Man Utd ghi 1 bàn và có 2 kiến tạo"),
            _slot("sentence", 2, [_url(DT_BRUNO_1), _ddgs("Bruno Fernandes Premier League Man Utd captain")], "AFP", "Cầu thủ thứ tám lịch sử giải đấu đạt mốc 75+75"),
            _slot("sentence", 3, [_ddgs("Ryan Giggs Wayne Rooney Bruno Fernandes Man Utd"), _url(DT_BRUNO_2)], "Getty Images / AFP", "Xếp sau Ryan Giggs và Wayne Rooney tại Old Trafford"),
        ],
    },
    {
        "id": 4,
        "group": "NGOẠI HẠNG ANH",
        "title": "Barcola nhận thẻ đỏ, Chelsea thắng đậm Liverpool 3-0 sau 21 năm chờ đợi",
        "summary": (
            "Hơn 21 năm trôi qua kể từ lần cuối Chelsea hạ Liverpool với cách biệt ba bàn ở Ngoại hạng Anh, kịch bản ấy vừa tái hiện tại Stamford Bridge theo cách đầy cảm xúc với Xabi Alonso. "
            "Tiền vệ Moisés Caicedo bật cao đánh đầu mở tỷ số ngay phút 17, đặt nền móng cho thế trận áp đảo của đội chủ nhà. "
            "Bước ngoặt lớn xảy ra trong hiệp hai khi tiền đạo Bradley Barcola của Liverpool nhận liên tiếp hai thẻ vàng và bị truất quyền thi đấu. "
            "Tận dụng lợi thế hơn người, Chelsea ghi thêm hai bàn muộn nhờ công Emmanuel Emegha và Estêvão, giúp Xabi Alonso lần đầu đánh bại đội bóng cũ trên cương vị huấn luyện viên."
        ),
        "source": "The Guardian / BBC Sport / VnExpress",
        "news_source": "THE GUARDIAN / BBC SPORT",
        "credit": "Reuters / Getty Images / AP",
        "voice_preset": "secondary",
        "sentence_charts": {
            "4": {
                "kind": "match_scoreboard",
                "league": "NGOẠI HẠNG ANH • VÒNG 14",
                "title": "Chelsea đại thắng trên sân Stamford Bridge",
                "venue": "STAMFORD BRIDGE, LONDON",
                "status": "KẾT THÚC",
                "home": {"name": "Chelsea", "score": 3, "color": "#3B82F6", "note": "Thắng đậm nhất sau 21 năm"},
                "away": {"name": "Liverpool", "score": 0, "color": "#EF4444", "note": "Chơi thiếu người hiệp 2"},
                "events": [
                    {"minute": "17'", "player": "Moisés Caicedo", "team": "Chelsea"},
                    {"minute": "H2", "player": "Bradley Barcola (Thẻ đỏ)", "team": "Liverpool"},
                    {"minute": "82'", "player": "Emmanuel Emegha", "team": "Chelsea"},
                    {"minute": "87'", "player": "Estêvão Willian", "team": "Chelsea"},
                ],
            },
        },
        "slots": [
            _slot("title", 0, [_url(VNE_CHE_CAICEDO), _url(GUA_CHE_EMEGHA)], "Reuters", "Chelsea thắng đậm Liverpool 3-0 tại Stamford Bridge"),
            _slot("sentence", 1, [_url(GUA_CHE_ALONSO), _url(VNE_CHE_CAICEDO)], "Shutterstock / Reuters", "Xabi Alonso lần đầu hạ đội bóng cũ trên ghế HLV"),
            _slot("sentence", 2, [_url(VNE_CHE_CAICEDO), _ddgs("Moises Caicedo Chelsea goal header Liverpool")], "Reuters", "Moisés Caicedo đánh đầu mở tỷ số ngay phút 17"),
            _slot("sentence", 3, [_url(DT_CHE_BARCOLA), _ddgs("Bradley Barcola red card Liverpool Chelsea")], "Getty Images", "Bradley Barcola nhận thẻ đỏ rời sân trong hiệp hai"),
            _slot("sentence", 4, [_url(GUA_CHE_EMEGHA), _url(VNE_CHE_ESTEVAO)], "Reuters / AP", "Emegha và Estêvão ấn định tỷ số 3-0 cho The Blues"),
        ],
    },
    {
        "id": 5,
        "group": "NGOẠI HẠNG ANH",
        "title": "Sai lầm kép cuối trận, Man City bị Brentford cầm hòa 1-1 và lỡ cơ hội áp sát Arsenal",
        "summary": (
            "Đồng hồ tại sân Gtech Community chỉ đúng 87 phút 49 giây khi Igor Thiago đệm bóng vào lưới trống, trùng khớp kỳ lạ tới từng giây với bàn gỡ hòa của Brentford trước Arsenal ba ngày trước đó. "
            "Trước khi bi kịch ập đến, Manchester City hoàn toàn làm chủ thế trận nhờ bàn mở tỷ số trên chấm phạt đền của Erling Haaland ở phút bù giờ hiệp một. "
            "Thế nhưng ở phút 88, trung vệ Marc Guéhi xoạc bóng trúng người đồng đội Rúben Dias ngay trước khung thành bỏ trống, vô tình dọn cỗ cho tiền đạo người Brazil lập công. "
            "Đánh rơi hai điểm ở phút cuối, thầy trò huấn luyện viên Enzo Maresca lỡ cơ hội thu hẹp cách biệt với ngôi đầu bảng của Arsenal xuống còn một điểm."
        ),
        "source": "Sky Sports / BBC Sport / VnExpress",
        "news_source": "SKY SPORTS / VNEXPRESS",
        "credit": "AFP / The Guardian / Sky Sports",
        "voice_preset": "primary",
        "sentence_charts": {
            "1": {
                "kind": "split_contrast",
                "kicker": "TRÙNG HỢP KỲ LẠ TẠI SÂN GTECH COMMUNITY",
                "title": "Brentford ghi bàn gỡ hòa 1-1 ở cùng một tích tắc",
                "subtitle": "Thống kê từ trang chủ Ngoại hạng Anh",
                "center_tag": "87:49",
                "left": {
                    "badge": "NGÀY 02/12 • GẶP ARSENAL",
                    "title": "Dango Ouattara",
                    "value": "87'49\"",
                    "note": "Tận dụng pha khống chế lỗi của Kai Havertz để ấn định tỷ số 1-1.",
                },
                "right": {
                    "badge": "NGÀY 05/12 • GẶP MAN CITY",
                    "title": "Igor Thiago",
                    "value": "87'49\"",
                    "note": "Đệm bóng vào lưới trống sau pha va chạm giữa Guéhi và Rúben Dias.",
                },
            },
        },
        "slots": [
            _slot("title", 0, [_url(SKY_BRE_THIAGO), _url(GUA_MC_HAALAND)], "Sky Sports / The Guardian", "Brentford cầm hòa Man City 1-1 ở phút 88"),
            _slot("sentence", 1, [_url(VNE_MC_THIAGO), _url(SKY_BRE_THIAGO)], "AFP / Sky Sports", "Igor Thiago đệm bóng gỡ hòa đúng mốc 87 phút 49 giây"),
            _slot("sentence", 2, [_url(GUA_MC_HAALAND), _ddgs("Erling Haaland penalty goal Brentford Man City")], "The Guardian", "Haaland sút phạt đền mở tỷ số cho Man City"),
            _slot("sentence", 3, [_url(VNE_MC_THIAGO), _ddgs("Ruben Dias Marc Guehi Man City Brentford")], "AFP / Getty Images", "Sai lầm kép của Guéhi và Rúben Dias cuối trận"),
            _slot("sentence", 4, [_url(VNE_MC_MARESCA), _url(GUA_MC_HAALAND)], "Man City / The Guardian", "HLV Enzo Maresca tiếc nuối khi đánh rơi hai điểm"),
        ],
    },
    {
        "id": 6,
        "group": "NGOẠI HẠNG ANH",
        "title": "Aston Villa ngược dòng thần kỳ từ thế thua 0-3 để cầm hòa Crystal Palace 3-3",
        "summary": (
            "Chỉ còn 16 phút thi đấu chính thức tại Villa Park với tỷ số thua trắng 0-3, người hâm mộ Aston Villa dường như đã nghĩ đến một thất bại nặng nề trước đội chót bảng Crystal Palace. "
            "Trước đó, cú đúp của Jean-Philippe Mateta cùng bàn thắng của Yéremy Pino giúp đội khách chơi hoàn toàn thăng hoa trong hiệp một. "
            "Nhưng sự xuất hiện của các tài năng trẻ từ ghế dự bị bên phía Aston Villa, đã xoay chuyển cục diện chóng mặt bằng ba bàn thắng liên tiếp của Alysson, Brian Madjo và Ibrahim Mbaye ở phút bù giờ thứ năm. "
            "Trận hòa 3-3 khiến huấn luyện viên Thomas Frank thêm một lần chết lặng, khi Crystal Palace đánh rơi chiến thắng ở phút bù giờ tới hai lần chỉ trong bốn ngày."
        ),
        "source": "Sky Sports / The Guardian",
        "news_source": "SKY SPORTS / THE GUARDIAN",
        "credit": "Getty Images / Reuters / Sky Sports",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(SKY_AVL_MBAYE), _url(GUA_AVL_MBAYE_2)], "Sky Sports / Reuters", "Aston Villa hòa kịch tính Crystal Palace 3-3"),
            _slot("sentence", 1, [_url(GUA_PAL_MATETA), _ddgs("Crystal Palace Aston Villa Villa Park Premier League")], "Shutterstock", "Crystal Palace dẫn trước 3-0 đầy bất ngờ"),
            _slot("sentence", 2, [_ddgs("Yeremy Pino Crystal Palace Aston Villa"), _url(GUA_PAL_MATETA)], "Getty Images", "Mateta lập cú đúp cùng bàn thắng của Pino"),
            _slot("sentence", 3, [_url(GUA_AVL_MBAYE_2), _url(SKY_AVL_MBAYE)], "Reuters / Getty Images", "Ibrahim Mbaye ghi bàn gỡ hòa 3-3 ở phút 90+5"),
            _slot("sentence", 4, [_ddgs("Thomas Frank Crystal Palace manager touchline"), _url(GUA_AVL_MBAYE_2)], "Getty Images / Reuters", "HLV Thomas Frank thất thần khi đội nhà đánh rơi điểm"),
        ],
    },
    {
        "id": 7,
        "group": "LA LIGA",
        "title": "Raphinha cán mốc 100 bàn cho Barcelona trong chiến thắng 4-1 trước Celta Vigo",
        "summary": (
            "Quyết định cất nhiều trụ cột lên ghế dự bị để giữ sức cho Champions League của huấn luyện viên Hansi Flick, không làm giảm sức công phá của Barcelona trước Celta Vigo. "
            "Gavi và Anthony Gordon sớm đưa đội chủ sân Camp Nou dẫn trước hai bàn, mở đường cho màn trình diễn chói sáng của siêu dự bị Raphinha sau giờ nghỉ. "
            "Tiền đạo người Brazil chỉ cần 25 phút trên sân để lập cú đúp ở các phút 68 và 81, trước khi Williot Swedberg gỡ lại một bàn danh dự cho đội khách. "
            "Cú đúp này giúp Raphinha chạm mốc 100 bàn thắng cho Barcelona sau 196 trận, đưa đội bóng xứ Catalonia tạm bỏ xa Real Madrid tới chín điểm."
        ),
        "source": "ESPN / VnExpress / Dân Trí",
        "news_source": "ESPN / VNEXPRESS / DÂN TRÍ",
        "credit": "AFP / Reuters / Shutterstock",
        "voice_preset": "primary",
        "sentence_charts": {
            "4": {
                "kind": "stat_bars",
                "kicker": "CHÂN SÚT BRAZIL GHI BÀN NHIỀU NHẤT CHO BARCELONA",
                "title": "Raphinha chạm mốc 100 bàn sau 196 trận, vượt qua Ronaldinho",
                "unit": "Đơn vị: Số bàn thắng trên mọi đấu trường",
                "items": [
                    {"label": "Rivaldo", "value": 130, "display": "130 bàn", "color": "linear-gradient(90deg, #F59E0B, #FBBF24)"},
                    {"label": "Neymar", "value": 105, "display": "105 bàn", "color": "linear-gradient(90deg, #38BDF8, #06B6D4)"},
                    {"label": "Evaristo de Macedo", "value": 105, "display": "105 bàn", "color": "linear-gradient(90deg, #38BDF8, #06B6D4)"},
                    {"label": "Raphinha (Mới)", "value": 100, "display": "100 bàn", "highlight": True},
                    {"label": "Ronaldinho", "value": 94, "display": "94 bàn", "color": "linear-gradient(90deg, #64748B, #94A3B8)"},
                ],
            },
        },
        "slots": [
            _slot("title", 0, [_url(VNE_BAR_RAPH), _url(VNE_BAR_GAVI)], "AFP", "Barcelona thắng Celta Vigo 4-1 trên sân Camp Nou"),
            _slot("sentence", 1, [_url(DT_BAR_2), _ddgs("Hansi Flick Barcelona Celta Vigo La Liga")], "Reuters", "Hansi Flick xoay tua đội hình trước vòng đấu Champions League"),
            _slot("sentence", 2, [_url(VNE_BAR_GAVI), _url(GUA_BAR_GORDON)], "AFP / Shutterstock", "Gavi và Anthony Gordon đưa Barca dẫn trước 2-0"),
            _slot("sentence", 3, [_url(VNE_BAR_RAPH), _url(DT_BAR_2)], "AFP / Reuters", "Raphinha vào sân hiệp hai lập cú đúp chóng vánh"),
            _slot("sentence", 4, [_ddgs("Raphinha Barcelona celebration goal 2026"), _url(VNE_BAR_RAPH)], "Getty Images / AFP", "Cán mốc 100 bàn thắng và nới rộng khoảng cách lên 9 điểm"),
        ],
    },
    {
        "id": 8,
        "group": "SERIE A",
        "title": "Inter Milan thoát thua không tưởng, gỡ hòa 4-4 sau khi bị Frosinone dẫn 4-1",
        "summary": (
            "Nhà đương kim vô địch Inter Milan tưởng chừng đã nhận trận thua bẽ bàng trên sân của tân binh Frosinone, khi hàng thủ liên tiếp sụp đổ để bị dẫn ngược 4-1 sau hiệp một. "
            "Thế nhưng, bản lĩnh của đội bóng lớn cùng những điều chỉnh nhân sự kịp thời ở hiệp hai, đã tạo nên màn rượt đuổi nghẹt thở nhất vòng đấu Serie A. "
            "Tiền đạo trẻ vào sân thay người Pio Esposito thắp lại hy vọng ở phút 73, trước khi Luis Henrique lập công ở phút 90 đẩy trận đấu lên cao trào. "
            "Đúng vào thời gian bù giờ, chính Esposito hoàn tất cú đúp quý như vàng, giúp Inter Milan giật lại trận hòa 4-4 đầy ngoạn mục."
        ),
        "source": "The Guardian",
        "news_source": "THE GUARDIAN",
        "credit": "Reuters / Getty Images",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(GUA_INT_ESPOSITO), _ddgs("Inter Milan Frosinone Serie A match 2026")], "Reuters", "Pio Esposito giúp Inter gỡ hòa 4-4 phút bù giờ"),
            _slot("sentence", 1, [_ddgs("Frosinone Inter Milan Serie A celebration"), _url(GUA_INT_ESPOSITO)], "Getty Images / Reuters", "Frosinone gây sốc khi dẫn Inter 4-1 trong hiệp một"),
            _slot("sentence", 2, [_ddgs("Inter Milan Serie A coach touchline"), _ddgs("Marcus Thuram Inter Milan match")], "Getty Images", "Inter điều chỉnh nhân sự quyết liệt trong hiệp hai"),
            _slot("sentence", 3, [_url(GUA_INT_ESPOSITO), _ddgs("Luis Henrique Inter Milan goal")], "Reuters / Getty Images", "Esposito và Luis Henrique thắp lại hy vọng phút cuối"),
            _slot("sentence", 4, [_ddgs("Inter Milan players Serie A match celebration"), _url(GUA_INT_ESPOSITO)], "Getty Images / Reuters", "Cú đúp của Esposito giữ lại một điểm quý giá"),
        ],
    },
    {
        "id": 9,
        "group": "SERIE A",
        "title": "Napoli gục ngã 0-1 ngay trên sân nhà trước Lecce trong ngày McTominay hỏng phạt đền",
        "summary": (
            "Bóng đá Ý chứng kiến cơn địa chấn tại sân Diego Armando Maradona, khi đội bóng đang đua vô địch Napoli để thua trắng Lecce 0-1. "
            "Đội chủ nhà tạo ra sức ép nghẹt thở và đứng trước cơ hội vàng mở tỷ số trong hiệp một, nhưng tiền vệ Scott McTominay lại sút hỏng quả phạt đền. "
            "Tận dụng tâm lý hụt hẫng của đối thủ, Lecce tung đòn phản công sắc lẹm và giành trọn ba điểm sau tình huống đá phản lưới nhà tai hại của trung vệ Amir Rrahmani."
        ),
        "source": "Football Italia / The Guardian",
        "news_source": "FOOTBALL ITALIA / GUARDIAN",
        "credit": "Getty Images",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_ddgs("Napoli Lecce Serie A match Diego Maradona stadium"), _ddgs("Scott McTominay Napoli Serie A")], "Getty Images", "Napoli thua sốc Lecce 0-1 ngay trên sân nhà"),
            _slot("sentence", 1, [_ddgs("Napoli players Serie A Diego Armando Maradona"), _ddgs("Lecce football celebration victory")], "Getty Images", "Địa chấn tại sân Diego Armando Maradona"),
            _slot("sentence", 2, [_ddgs("Scott McTominay Napoli penalty miss"), _ddgs("Napoli match action Serie A")], "Getty Images", "Scott McTominay đá hỏng phạt đền trong hiệp một"),
            _slot("sentence", 3, [_ddgs("Amir Rrahmani Napoli defender"), _ddgs("Lecce players celebrating win")], "Getty Images", "Pha phản lưới của Rrahmani giúp Lecce thắng 1-0"),
        ],
    },
    {
        "id": 10,
        "group": "BUNDESLIGA",
        "title": "Patrik Schick lập hat-trick trong 12 phút cuối, đưa Bayer Leverkusen lên nhì bảng Bundesliga",
        "summary": (
            "Vào sân từ băng ghế dự bị trong thế đội nhà bị Borussia Mönchengladbach dẫn trước suốt 80 phút, tiền đạo Patrik Schick vẫn kịp tạo nên màn trình diễn để đời trên sân BayArena. "
            "Chân sút người Cộng hòa Séc lạnh lùng gỡ hòa từ chấm phạt đền ở phút 80, rồi bật cao đánh đầu đưa Bayer Leverkusen dẫn ngược 2-1 ở phút 89. "
            "Chưa dừng lại ở đó, anh tiếp tục thực hiện thành công quả phạt đền thứ hai trong thời gian bù giờ để hoàn tất cú hat-trick chỉ trong 12 phút cuối. "
            "Thắng lợi 3-1 đưa Leverkusen vươn lên vị trí thứ hai tại Bundesliga, rút ngắn khoảng cách với đội đầu bảng Bayern Munich xuống còn ba điểm."
        ),
        "source": "The Guardian / beIN SPORTS",
        "news_source": "THE GUARDIAN / BEIN SPORTS",
        "credit": "EPA / Getty Images",
        "voice_preset": "secondary",
        "sentence_charts": {
            "3": {
                "kind": "hud_kpi_card",
                "badge": "SIÊU DỰ BỊ BUNDESLIGA",
                "big_value": "HAT-TRICK 12 PHÚT",
                "label": "Patrik Schick ghi liền 3 bàn từ phút 80 đến bù giờ hạ Mönchengladbach 3-1",
                "sub": "Bayer Leverkusen vươn lên nhì bảng Bundesliga, kém Bayern Munich 3 điểm",
                "exit_fx": "slide_left_blur",
            },
        },
        "slots": [
            _slot("title", 0, [_url(GUA_LEV_SCHICK), _ddgs("Bayer Leverkusen Borussia Monchengladbach BayArena")], "EPA", "Patrik Schick lập hat-trick giúp Leverkusen thắng 3-1"),
            _slot("sentence", 1, [_ddgs("Bayer Leverkusen BayArena Bundesliga match"), _url(GUA_LEV_SCHICK)], "Getty Images / EPA", "Leverkusen bị dẫn trước tới phút 80 trên sân nhà"),
            _slot("sentence", 2, [_url(GUA_LEV_SCHICK), _ddgs("Patrik Schick penalty goal Bayer Leverkusen")], "EPA / Getty Images", "Schick gỡ hòa phút 80 và đánh đầu nâng tỷ số phút 89"),
            _slot("sentence", 3, [_ddgs("Patrik Schick Bayer Leverkusen celebration"), _url(GUA_LEV_SCHICK)], "Getty Images / EPA", "Hoàn tất cú hat-trick chỉ trong 12 phút cuối trận"),
            _slot("sentence", 4, [_ddgs("Bayer Leverkusen players celebrating win BayArena"), _url(GUA_LEV_SCHICK)], "Getty Images / EPA", "Bayer Leverkusen vươn lên nhì bảng Bundesliga"),
        ],
    },
    {
        "id": 11,
        "group": "CÔNG THỨC 1",
        "title": "F1 GP Abu Dhabi: Tay đua trẻ Isack Hadjar thống trị phân hạng để giành pole đầu tiên",
        "summary": (
            "Dưới ánh đèn rực rỡ của trường đua Yas Marina, tay đua 22 tuổi Isack Hadjar của đội Red Bull, đã tạo nên bất ngờ lớn nhất buổi đua phân hạng chặng cuối cùng mùa giải Công thức 1 năm 2026. "
            "Anh xuất sắc dẫn đầu cả ba lượt chạy phân hạng để lần đầu tiên trong sự nghiệp giành vị trí xuất phát đầu tiên. "
            "Tân vương thế giới Kimi Antonelli của đội Mercedes xếp thứ hai với cách biệt hơn một phần mười giây, đứng trên đồng đội George Russell và đàn anh Max Verstappen. "
            "Chứng kiến bước nhảy vọt của tay đua trẻ người Pháp, nhà vô địch kỳ cựu Lewis Hamilton bày tỏ sự phấn khích và gửi lời chúc mừng nồng nhiệt."
        ),
        "source": "Formula 1 / The Guardian / BBC Sport",
        "news_source": "FORMULA 1 / THE GUARDIAN",
        "credit": "Shutterstock / Reuters",
        "voice_preset": "primary",
        "sentence_charts": {
            "3": {
                "kind": "stat_bars",
                "kicker": "PHÂN HẠNG ABU DHABI GP 2026 • YAS MARINA",
                "title": "Thứ tự xuất phát nhóm đầu chặng hạ màn mùa giải",
                "unit": "Khoảng cách thời gian với P1",
                "items": [
                    {"label": "P1. Isack Hadjar (Red Bull)", "value": 100, "display": "Pole đầu tay", "highlight": True},
                    {"label": "P2. Kimi Antonelli (Mercedes)", "value": 88, "display": "+0.117 giây", "color": "linear-gradient(90deg, #38BDF8, #06B6D4)"},
                    {"label": "P3. George Russell (Mercedes)", "value": 78, "display": "Hàng 2", "color": "linear-gradient(90deg, #38BDF8, #06B6D4)"},
                    {"label": "P4. Max Verstappen (Red Bull)", "value": 72, "display": "+0.200 giây", "color": "linear-gradient(90deg, #F59E0B, #FBBF24)"},
                ],
            },
        },
        "slots": [
            _slot("title", 0, [_url(GUA_F1_HADJAR_1), _url(GUA_F1_HADJAR_2)], "Shutterstock / Reuters", "Isack Hadjar giành pole đầu tiên tại Abu Dhabi GP"),
            _slot("sentence", 1, [_url(GUA_F1_HADJAR_2), _ddgs("Yas Marina Circuit F1 night qualifying Abu Dhabi")], "Reuters", "Ánh đèn Yas Marina chứng kiến bất ngờ từ tay đua 22 tuổi"),
            _slot("sentence", 2, [_url(GUA_F1_HADJAR_1), _ddgs("Isack Hadjar Red Bull Racing F1 qualifying")], "Shutterstock", "Hadjar dẫn đầu cả ba lượt chạy Q1, Q2 và Q3"),
            _slot("sentence", 3, [_ddgs("Kimi Antonelli Mercedes F1 2026"), _ddgs("Max Verstappen Red Bull F1 Abu Dhabi")], "Getty Images", "Antonelli xếp nhì, Russell thứ ba và Verstappen thứ tư"),
            _slot("sentence", 4, [_ddgs("Lewis Hamilton Ferrari F1 Abu Dhabi"), _url(GUA_F1_HADJAR_1)], "Getty Images / Shutterstock", "Lewis Hamilton phấn khích chúc mừng thành tích của Hadjar"),
        ],
    },
    {
        "id": 12,
        "group": "SNOOKER THẾ GIỚI",
        "title": "Snooker UK Championship: Wu Yize lên ngôi số 1 thế giới, hẹn Judd Trump ở chung kết",
        "summary": (
            "Bảng xếp hạng snooker thế giới vừa chính thức chứng kiến sự đổi ngôi ở vị trí đỉnh cao, sau khi đương kim vô địch thế giới Wu Yize đánh bại Zhang Anda 6-4 ở bán kết UK Championship tại York. "
            "Thắng lợi nghẹt thở giúp cơ thủ Trung Quốc lần đầu tiên trong sự nghiệp bước lên ngôi số một thế giới, ngay trước thềm trận chung kết tối nay. "
            "Đối thủ của anh là cựu số một thế giới Judd Trump, người cũng vượt qua Chang Bingyu với cùng tỷ số 6-4 để có lần thứ ba liên tiếp vào chung kết giải đấu danh giá này."
        ),
        "source": "BBC Sport / Sky Sports / The Guardian",
        "news_source": "BBC SPORT / SKY SPORTS",
        "credit": "Shutterstock / PA",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(GUA_SNOOKER_WU), _url(GUA_SNOOKER_TRUMP)], "Shutterstock / PA", "Wu Yize lên số 1 thế giới, hẹn Judd Trump ở chung kết"),
            _slot("sentence", 1, [_url(SKY_SNOOKER_TRUMP), _url(GUA_SNOOKER_WU)], "Sky Sports", "Wu Yize vượt qua Zhang Anda 6-4 ở bán kết tại York"),
            _slot("sentence", 2, [_url(GUA_SNOOKER_WU), _ddgs("Wu Yize world snooker champion")], "Shutterstock", "Chính thức trở thành tay cơ số 1 thế giới lần đầu tiên"),
            _slot("sentence", 3, [_url(GUA_SNOOKER_TRUMP), _ddgs("Judd Trump UK Championship snooker York")], "PA", "Judd Trump hạ Chang Bingyu 6-4 vào chung kết lần thứ 3"),
        ],
    },
    {
        "id": 13,
        "group": "BƠI LỘI THẾ GIỚI",
        "title": "Bơi ngắn Thế giới Bắc Kinh ngày 5: Léon Marchand phá kỷ lục thế giới thứ 4 tại giải",
        "summary": (
            "Làng bơi thế giới lại ngả mũ trước phong độ không tưởng của siêu sao người Pháp Léon Marchand, tại ngày thi đấu áp chót Giải Bơi ngắn Thế giới 2026 ở Bắc Kinh. "
            "Trên đường đua chung kết 400 mét hỗn hợp cá nhân nam, kình ngư 24 tuổi cán đích đầu tiên với thành tích 3 phút 52 giây 23, phá sâu kỷ lục thế giới hơn hai giây. "
            "Đây là kỷ lục thế giới thứ tư mà Marchand thiết lập tại giải, khép lại chiến dịch toàn thắng ở mọi cự ly cá nhân anh góp mặt. "
            "Cùng ngày, đoàn Australia cũng bội thu vàng, nhờ chiến thắng của Sam Short ở cự ly 800 mét tự do nam và Jenna Forrester ở nội dung 400 mét hỗn hợp nữ."
        ),
        "source": "World Aquatics / The Guardian / Straits Times",
        "news_source": "WORLD AQUATICS / GUARDIAN",
        "credit": "AFP / Getty Images / Xinhua",
        "voice_preset": "primary",
        "sentence_charts": {
            "2": {
                "kind": "hud_kpi_card",
                "badge": "BƠI NGẮN THẾ GIỚI BẮC KINH 2026",
                "big_value": "4 KỶ LỤC THẾ GIỚI",
                "label": "Léon Marchand đạt thông số 3 phút 52 giây 23 ở nội dung 400m hỗn hợp nam",
                "sub": "Phá sâu kỷ lục cũ tới hơn 2 giây, toàn thắng mọi cự ly cá nhân",
                "exit_fx": "zoom_dissolve",
            },
        },
        "slots": [
            _slot("title", 0, [_ddgs("Leon Marchand swimming World Championships Beijing 2026"), _url(GUA_SWIM_SHORT)], "Getty Images / Xinhua", "Léon Marchand phá kỷ lục thế giới thứ 4 tại Bắc Kinh"),
            _slot("sentence", 1, [_ddgs("Leon Marchand swimmer France gold medal"), _ddgs("Beijing Water Cube swimming championships")], "Getty Images", "Siêu sao người Pháp tỏa sáng rực rỡ tại Water Cube"),
            _slot("sentence", 2, [_ddgs("Leon Marchand 400m IM swimming record"), _ddgs("Leon Marchand swimming pool celebration")], "Getty Images", "Thông số 3 phút 52 giây 23 phá sâu kỷ lục thế giới"),
            _slot("sentence", 3, [_ddgs("Leon Marchand World Aquatics gold medals"), _url(GUA_SWIM_SHORT)], "Getty Images / Xinhua", "Khép lại giải đấu với 4 kỷ lục thế giới cá nhân"),
            _slot("sentence", 4, [_url(GUA_SWIM_FORRESTER), _url(GUA_SWIM_SHORT)], "AFP / Xinhua", "Sam Short và Jenna Forrester giành thêm HCV cho Australia"),
        ],
    },
    {
        "id": 14,
        "group": "UFC THẾ GIỚI",
        "title": "UFC Riyadh: Nhận kèo gấp trước vài ngày, Roman Kopylov bất ngờ đánh bại Israel Adesanya",
        "summary": (
            "Nhận lời thượng đài thay thế gấp trước ngày thi đấu chỉ vài hôm, võ sĩ người Nga Roman Kopylov vẫn tạo ra cú sốc lớn nhất tại sự kiện UFC Fight Night ở thủ đô Riyadh. "
            "Trước cựu vương hạng trung dày dạn kinh nghiệm Israel Adesanya, Kopylov giữ cự ly hợp lý và tung ra những tổ hợp đòn chính xác suốt năm hiệp đấu. "
            "Cả ba giám định đều chấm điểm thắng đồng thuận cho võ sĩ người Nga, đẩy Adesanya lún sâu vào chuỗi năm thất bại liên tiếp. "
            "Ở trận thứ chính hạng bán trung, tay đấm Ian Machado Garry cũng kịp ghi dấu ấn khi hạ knock-out kỹ thuật Yaroslav Amosov ở hiệp đấu thứ tư."
        ),
        "source": "UFC / BBC Sport",
        "news_source": "UFC / BBC SPORT",
        "credit": "UFC / Getty Images",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_ddgs("Roman Kopylov UFC octagon punch"), _ddgs("Israel Adesanya UFC fight")], "UFC / Getty Images", "Roman Kopylov đánh bại Israel Adesanya tại Riyadh"),
            _slot("sentence", 1, [_ddgs("UFC Fight Night Saudi Arabia cage octagon"), _ddgs("Roman Kopylov UFC fighter")], "UFC / Getty Images", "Kopylov nhận kèo thay thế gấp trước ngày thi đấu"),
            _slot("sentence", 2, [_ddgs("Israel Adesanya UFC octagon fight"), _ddgs("Roman Kopylov UFC octagon")], "Getty Images", "Kopylov thi đấu chính xác trước cựu vương hạng trung"),
            _slot("sentence", 3, [_ddgs("Roman Kopylov winner UFC octagon"), _ddgs("Israel Adesanya UFC interview")], "UFC / Getty Images", "Adesanya nhận thất bại thứ năm liên tiếp bằng tính điểm"),
            _slot("sentence", 4, [_ddgs("Ian Machado Garry UFC fight celebration"), _ddgs("Ian Garry UFC octagon")], "Getty Images", "Ian Machado Garry thắng TKO Yaroslav Amosov hiệp 4"),
        ],
    },
    {
        "id": 15,
        "group": "QUYỀN ANH THẾ GIỚI",
        "title": "Bi kịch sàn đấu Ba Lan: Võ sĩ Janusz Magdon qua đời ở tuổi 38 sau trận đấu",
        "summary": (
            "Cộng đồng võ thuật thế giới đang bàng hoàng tiếc thương, trước sự ra đi đột ngột của võ sĩ quyền anh không găng tay Janusz Magdon ở tuổi 38, sau tai nạn trên sàn đấu GROMDA 27 tại Ba Lan. "
            "Ngay trong hiệp mở màn cuộc so tài với Jordy Famboum, Magdon gục xuống sàn và lên cơn co giật dữ dội sau khi hứng chịu một cú đấm mạnh vào vùng bụng. "
            "Dù đội ngũ y tế túc trực bên võ đài lập tức sơ cứu và chuyển anh vào bệnh viện, mọi nỗ lực cứu chữa đều không thành công. "
            "Ban tổ chức giải đấu đã hủy bỏ toàn bộ phần còn lại của sự kiện để chia buồn cùng gia đình nạn nhân, đồng thời cơ quan chức năng địa phương đã mở cuộc điều tra nguyên nhân vụ việc."
        ),
        "source": "The Guardian / BBC Sport / Dân Trí",
        "news_source": "THE GUARDIAN / BBC SPORT",
        "credit": "GROMDA / Getty Images",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(GUA_MAGDON), _url(DT_MAGDON)], "GROMDA / Getty Images", "Tưởng niệm võ sĩ Ba Lan Janusz Magdon"),
            _slot("sentence", 1, [_url(DT_MAGDON), _url(GUA_MAGDON)], "Getty Images / GROMDA", "Làng võ thuật bàng hoàng trước sự ra đi ở tuổi 38"),
            _slot("sentence", 2, [_url(GUA_MAGDON), _ddgs("boxing ring medical emergency black white")], "GROMDA", "Sự cố xảy ra trong hiệp mở màn tại Pionki"),
            _slot("sentence", 3, [_url(DT_MAGDON), _ddgs("memorial candle boxing gloves black white")], "Getty Images", "Đội ngũ y tế nỗ lực cứu chữa nhưng bất thành"),
            _slot("sentence", 4, [_url(GUA_MAGDON), _url(DT_MAGDON)], "GROMDA / Getty Images", "Ban tổ chức hủy sự kiện để tưởng niệm nạn nhân"),
        ],
    },
    {
        "id": 16,
        "group": "WORLD CUP NỮ 2027",
        "title": "Tuyển nữ Anh và Cộng hòa Ireland chính thức giành vé dự World Cup nữ 2027 tại Brazil",
        "summary": (
            "Hai tấm vé danh giá góp mặt tại ngày hội bóng đá nữ lớn nhất hành tinh năm 2027 ở Brazil, vừa chính thức tìm được chủ nhân sau loạt trận lượt về vòng play-off châu Âu. "
            "Tại sân Wembley, các cô gái đội tuyển Anh dễ dàng đánh bại Ukraine 3-0 nhờ các pha lập công của Alessia Russo, Beth Mead và Georgia Stanway, khép lại tổng tỷ số 7-0. "
            "Trước đó tại Dublin, đội tuyển Cộng hòa Ireland cũng vượt qua Ba Lan 2-0 trước 50549 khán giả kỷ lục trên sân Aviva để thắng chung cuộc 3-0. "
            "Niềm vui nhân đôi khi hậu vệ Lucy Bronze chạm mốc 150 trận khoác áo tuyển Anh, còn Denise O'Sullivan lập kỷ lục 135 lần ra sân cho tuyển Ireland."
        ),
        "source": "The Guardian / Sky Sports / BBC Sport",
        "news_source": "THE GUARDIAN / SKY SPORTS",
        "credit": "Reuters / Sky Sports / Shutterstock",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(GUA_ENG_RUSSO), _url(SKY_IRL_WIN)], "Reuters / Sky Sports", "Tuyển nữ Anh và Ireland giành vé dự World Cup 2027"),
            _slot("sentence", 1, [_url(SKY_ENG_WIEGMAN), _url(GUA_ENG_RUSSO)], "Sky Sports / Reuters", "Hai tấm vé châu Âu tới ngày hội bóng đá nữ ở Brazil"),
            _slot("sentence", 2, [_url(GUA_ENG_MEAD), _url(GUA_ENG_RUSSO)], "Shutterstock / Reuters", "Tuyển nữ Anh thắng Ukraine 3-0 tại sân Wembley"),
            _slot("sentence", 3, [_url(SKY_IRL_WIN), _ddgs("Republic of Ireland women football Aviva Stadium Dublin")], "Sky Sports", "Hơn 50 nghìn khán giả tại Aviva cổ vũ tuyển Ireland"),
            _slot("sentence", 4, [_url(GUA_ENG_RUSSO), _url(SKY_IRL_WIN)], "Reuters / Sky Sports", "Cột mốc lịch sử của Lucy Bronze và Denise O'Sullivan"),
        ],
    },
    {
        "id": 17,
        "group": "GOLF THẾ GIỚI",
        "title": "Golf Hero World Challenge vòng 3: Tiger Woods đánh vòng hay nhất từ đầu giải",
        "summary": (
            "Sau hơn hai năm rời xa các giải đấu đỉnh cao, huyền thoại 50 tuổi Tiger Woods vừa có những tín hiệu hồi sinh tích cực ở vòng ba giải golf Hero World Challenge tại Bahamas. "
            "Vượt qua khởi đầu chệch choạc ở tám hố đầu, chủ nhân 15 danh hiệu major chơi cực kỳ chắc tay trong 10 hố cuối với ba birdie và không mắc bogey nào, khép lại vòng đấu 73 gậy. "
            "Dù vẫn tạm đứng cuối bảng tổng hợp, đây là thành tích tốt nhất của anh từ đầu tuần, trong khi Scottie Scheffler và Sam Burns đang chia sẻ ngôi đầu ở mức âm 14 gậy."
        ),
        "source": "Sky Sports / BBC Sport / VnExpress",
        "news_source": "SKY SPORTS / VNEXPRESS",
        "credit": "Sky Sports / Reuters",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(SKY_TIGER_R3), _url(VNE_TIGER_R3)], "Sky Sports / Reuters", "Tiger Woods đạt vòng đấu tốt nhất tại Bahamas"),
            _slot("sentence", 1, [_url(VNE_TIGER_R3), _url(SKY_TIGER_R3)], "Reuters / Sky Sports", "Siêu sao 50 tuổi tìm lại cảm giác thi đấu ở vòng ba"),
            _slot("sentence", 2, [_url(SKY_TIGER_R3), _ddgs("Tiger Woods Hero World Challenge golf swing 2026")], "Sky Sports", "Ba birdie ở 10 hố cuối giúp Woods đánh 73 gậy"),
            _slot("sentence", 3, [_ddgs("Scottie Scheffler Sam Burns Hero World Challenge golf"), _url(VNE_TIGER_R3)], "Getty Images / Reuters", "Scottie Scheffler và Sam Burns đồng dẫn đầu bảng"),
        ],
    },

    # ═══════════════ CỤM 2: BÓNG ĐÁ & THỂ THAO VIỆT NAM (18–26) ═══════════════
    {
        "id": 18,
        "group": "V-LEAGUE 2026–2027",
        "title": "Đồng Nai gây sốc thắng HAGL 2-0 tại Pleiku, đẩy Thể Công Viettel xuống đáy bảng V-League",
        "summary": (
            "Không ăn mừng sau pha sút chéo góc mở tỷ số ngay phút thứ bảy, tiền vệ Lương Thanh Ngọc Lâm vừa góp phần tạo nên cú sốc lớn nhất vòng 10 V-League ngay trên sân cũ Pleiku của Hoàng Anh Gia Lai. "
            "Đội khách TP.Đồng Nai chơi đầy kỷ luật và thực dụng, trước khi Nguyễn Quốc Lộc trừng phạt sai lầm hàng thủ chủ nhà bằng bàn thắng ấn định tỷ số 2-0 ở phút 69. "
            "Trận thắng quý giá giúp thầy trò huấn luyện viên Nguyễn Việt Thắng vươn lên hạng 13 với bảy điểm, tạm thoát khỏi vị trí đội sổ sau nhiều vòng đấu bế tắc. "
            "Cục diện mới này đồng thời đẩy Thể Công Viettel xuống cuối bảng với sáu điểm, tạo áp lực nặng nề lên đội bóng áo lính trước trận gặp SHB Đà Nẵng ngày 7 tháng 12."
        ),
        "source": "Thanh Niên / VnExpress / Tuổi Trẻ",
        "news_source": "THANH NIÊN / VNEXPRESS",
        "credit": "Đồng Nai FC / Minh Anh",
        "voice_preset": "secondary",
        "sentence_charts": {
            "2": {
                "kind": "match_scoreboard",
                "league": "V-LEAGUE 2026–2027 • VÒNG 10",
                "title": "CLB TP.Đồng Nai tạo địa chấn ngay tại phố núi",
                "venue": "SÂN PLEIKU ARENA, GIA LAI",
                "status": "KẾT THÚC",
                "home": {"name": "Hoàng Anh Gia Lai", "score": 0, "color": "#F59E0B", "note": "Hạng 12 (9 điểm)"},
                "away": {"name": "TP.Đồng Nai", "score": 2, "color": "#22D3EE", "note": "Thoát đáy (7 điểm)"},
                "events": [
                    {"minute": "07'", "player": "Lương Thanh Ngọc Lâm", "team": "TP.Đồng Nai"},
                    {"minute": "44'", "player": "Hà Châu Phi đánh đầu dội xà", "team": "HAGL"},
                    {"minute": "69'", "player": "Nguyễn Quốc Lộc", "team": "TP.Đồng Nai"},
                ],
            },
        },
        "slots": [
            _slot("title", 0, [_url(VNE_DN_LAM), _url(DT_HAGL_DN)], "Đồng Nai FC", "TP.Đồng Nai đánh bại HAGL 2-0 tại Pleiku"),
            _slot("sentence", 1, [_url(TN_HAGL_1), _url(VNE_DN_LAM)], "Thanh Niên / Đồng Nai FC", "Ngọc Lâm không ăn mừng khi sút tung lưới đội bóng cũ"),
            _slot("sentence", 2, [_url(VNE_DN_LOC), _url(DT_HAGL_DN)], "Đồng Nai FC", "Nguyễn Quốc Lộc ấn định thắng lợi 2-0 ở phút 69"),
            _slot("sentence", 3, [_url(TT_HAGL_TRAI), _url(TN_HAGL_2)], "Minh Anh / Thanh Niên", "Thầy trò HLV Nguyễn Việt Thắng thoát vị trí cuối bảng"),
            _slot("sentence", 4, [_ddgs("Thể Công Viettel V-League bóng đá"), _url(TT_HAGL_TRAI)], "VPF / Minh Anh", "Thể Công Viettel rơi xuống đáy bảng với 6 điểm"),
        ],
    },
    {
        "id": 19,
        "group": "V-LEAGUE 2026–2027",
        "title": "Tân binh Bắc Ninh thắng thuyết phục Hồng Lĩnh Hà Tĩnh 3-1 trên sân nhà Việt Yên",
        "summary": (
            "Chịu tổn thất nặng nề khi trung vệ ngoại Rafael Santos chấn thương rời sân ngay phút 18, tân binh Bắc Ninh vẫn đứng vững trên sân Việt Yên để đánh bại Hồng Lĩnh Hà Tĩnh 3-1. "
            "Nhờ phản xạ xuất thần của thủ môn Nguyễn Văn Công trong khung gỗ, đội chủ nhà mở tỷ số cuối hiệp một sau pha bỏ bóng tinh tế của Lamothe Pierre cho Ngân Văn Đại dứt điểm. "
            "Dù Atshimene kịp gỡ hòa 1-1 cho đội khách ở phút 74, bản lĩnh ở quãng thời gian cuối trận giúp Bắc Ninh ghi liền hai bàn để nâng tổng điểm lên 12 và vươn lên hạng chín."
        ),
        "source": "Tuổi Trẻ / Dân Trí",
        "news_source": "TUỔI TRẺ / DÂN TRÍ",
        "credit": "VPF / Tuổi Trẻ",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(TT_BN_1), _url(TT_BN_2)], "VPF", "CLB Bắc Ninh thắng Hồng Lĩnh Hà Tĩnh 3-1"),
            _slot("sentence", 1, [_url(TT_BN_2), _url(TT_BN_1)], "VPF", "Tân binh Bắc Ninh đứng vững dù mất trung vệ sớm"),
            _slot("sentence", 2, [_url(TT_BN_1), _url(TT_BN_2)], "VPF", "Lamothe Pierre và Ngân Văn Đại phối hợp mở tỷ số"),
            _slot("sentence", 3, [_ddgs("CLB Bắc Ninh V-League bóng đá"), _url(TT_BN_1)], "VPF", "Ghi hai bàn cuối trận giúp Bắc Ninh vươn lên hạng chín"),
        ],
    },
    {
        "id": 20,
        "group": "HẠNG NHẤT QUỐC GIA",
        "title": "Giải hạng nhất vòng 11: Hưng Yên giữ vững ngôi đầu, Công an Nhân dân bị chia điểm",
        "summary": (
            "Hai trận đấu sớm vòng 11 Giải hạng nhất quốc gia 2026-2027 chứng kiến sự trái ngược về cảm xúc giữa các đội bóng nhóm đầu bảng. "
            "Tại sân Đà Lạt, câu lạc bộ Hưng Yên vượt qua sự đeo bám quyết liệt của chủ nhà Lâm Đồng để thắng 2-1, nhờ công của Bùi Long Nhật và Lê Minh Bình, nối dài mạch bốn trận toàn thắng với 26 điểm. "
            "Trái lại, dàn sao Công an Nhân dân với Trần Minh Vương đá chính lại bất lực trước hàng thủ chặt chẽ của tân binh Thái Nguyên, chấp nhận trận hòa không bàn thắng và giậm chân ở vị trí thứ tư."
        ),
        "source": "Tuổi Trẻ / Thanh Niên",
        "news_source": "TUỔI TRẺ / THANH NIÊN",
        "credit": "Hưng Yên FC / CLB CAND",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(TT_HY_1), _url(TT_CAND_MV)], "Hưng Yên FC / CLB CAND", "CLB Hưng Yên giữ ngôi đầu, CAND hòa Thái Nguyên"),
            _slot("sentence", 1, [_url(TN_CAND_PHILONG), _url(TT_HY_1)], "CLB Thái Nguyên / Hưng Yên FC", "Hai thái cực đối lập ở lượt trận sớm vòng 11"),
            _slot("sentence", 2, [_url(TT_HY_1), _ddgs("CLB Hưng Yên giải hạng nhất quốc gia")], "Hưng Yên FC", "Lê Minh Bình ghi bàn giúp Hưng Yên thắng trận thứ 4 liên tiếp"),
            _slot("sentence", 3, [_url(TT_CAND_MV), _ddgs("CLB Công an Nhân dân giải hạng nhất")], "CLB CAND", "Trần Minh Vương và đồng đội bị Thái Nguyên cầm hòa 0-0"),
        ],
    },
    {
        "id": 21,
        "group": "BÓNG ĐÁ CHÂU Á",
        "title": "AFC cải tổ thể thức vòng loại U17 châu Á từ năm 2028, mở rộng cơ hội cho U17 Việt Nam",
        "summary": (
            "Con đường tiến ra đấu trường World Cup U17 của bóng đá trẻ Việt Nam vừa đón nhận cú hích lớn, sau văn bản cải tổ thể thức vòng loại Giải U17 châu Á từ Liên đoàn Bóng đá châu Á AFC. "
            "Áp dụng chính thức từ năm 2028 ở cả giải nam lẫn giải nữ, quyền tổ chức vòng loại sẽ được chia về năm liên đoàn khu vực thay vì đá dồn toàn châu lục như trước. "
            "Trong 16 suất dự vòng chung kết, khu vực Đông Nam Á được phân bổ bốn vé thông qua Giải U17 Đông Nam Á, giúp U17 Việt Nam tránh sớm các ông lớn Đông Á và Tây Á."
        ),
        "source": "Tuổi Trẻ",
        "news_source": "TUỔI TRẺ",
        "credit": "FIFA / VFF",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(TT_AFC_U17), _url(DT_NGUYEN_LUC)], "FIFA / VFF", "AFC đổi thể thức giúp U17 Việt Nam thêm cơ hội dự World Cup"),
            _slot("sentence", 1, [_ddgs("U17 Việt Nam vòng loại châu Á"), _url(TT_AFC_U17)], "VFF / FIFA", "AFC cải tổ thể thức vòng loại U17 châu Á từ năm 2028"),
            _slot("sentence", 2, [_ddgs("AFC headquarters football Asia"), _url(TT_AFC_U17)], "AFC / FIFA", "Chia quyền tổ chức vòng loại về 5 liên đoàn khu vực"),
            _slot("sentence", 3, [_url(DT_NGUYEN_LUC), _url(TT_AFC_U17)], "VFF / FIFA", "Đông Nam Á được trao bốn vé thẳng qua giải khu vực"),
        ],
    },
    {
        "id": 22,
        "group": "ĐẠI HỘI TOÀN QUỐC 2026",
        "title": "Đại hội Thể thao toàn quốc 2026: Khép lại 10 trận chung kết MMA lịch sử đầy cảm xúc",
        "summary": (
            "Nhà thi đấu Quân khu 7 chiều 5 tháng 12 trở thành tâm điểm của người hâm mộ võ thuật cả nước, khi 10 trận chung kết môn võ thuật tổng hợp MMA khép lại kỳ thi đấu chính thức đầu tiên tại Đại hội. "
            "Đoàn Hà Nội khẳng định vị thế dẫn đầu với ba tấm huy chương vàng, thuộc về Đỗ Huy Hoàng, Nguyễn Thị Giang và Hoàng Thị Huệ. "
            "Khoảnh khắc xúc động nhất diễn ra sau trận chung kết hạng 71 ki lô gam nam hiện đại, nơi võ sĩ Quàng Văn Minh của Đà Nẵng vượt qua Nghiêm Văn Ý trước khi tay đấm kỳ cựu của Hà Nội đặt găng giải nghệ. "
            "Với hai tấm huy chương vàng cùng thành tích toàn bộ 10 võ sĩ dự giải đều có huy chương, chủ nhà TP.HCM dưới sự dẫn dắt của huấn luyện viên Nguyễn Trần Duy Nhất cũng để lại dấu ấn đậm nét."
        ),
        "source": "Thanh Niên / Dân Trí / Tuổi Trẻ",
        "news_source": "THANH NIÊN / DÂN TRÍ",
        "credit": "Thanh Định / Huy Vũ",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(TN_MMA_DUYNHAT), _url(TT_MMA_1)], "Huy Vũ / Thanh Định", "Khép lại 10 trận chung kết MMA tại Đại hội 2026"),
            _slot("sentence", 1, [_url(TT_MMA_ARENA), _url(TT_MMA_1)], "Thanh Định", "Nhà thi đấu Quân khu 7 sôi động ngày chung kết MMA"),
            _slot("sentence", 2, [_url(TT_MMA_2), _url(TT_MMA_1)], "Thanh Định", "Đoàn MMA Hà Nội dẫn đầu với ba tấm huy chương vàng"),
            _slot("sentence", 3, [_url(TT_MMA_3), _url(TT_MMA_ARENA)], "Thanh Định", "Quàng Văn Minh thắng Nghiêm Văn Ý trong ngày giải nghệ"),
            _slot("sentence", 4, [_url(TN_MMA_DUYNHAT), _url(TT_MMA_1)], "Huy Vũ / Thanh Định", "HLV Nguyễn Trần Duy Nhất cùng TP.HCM giành 2 HCV"),
        ],
    },
    {
        "id": 23,
        "group": "ĐẠI HỘI TOÀN QUỐC 2026",
        "title": "Bảng tổng sắp huy chương Đại hội ngày 5/12: TP.HCM chạm mốc 163 HCV, Hải Phòng vào top 4",
        "summary": (
            "Sức mạnh vượt trội ở các môn Olympic trọng điểm như bắn súng, lặn và bơi lội, giúp đoàn thể thao chủ nhà TP.HCM tiếp tục bứt phá trên bảng tổng sắp Đại hội Thể thao toàn quốc 2026. "
            "Khép lại ngày thi đấu 5 tháng 12, TP.HCM vững vàng giữ ngôi đầu với 163 huy chương vàng, 125 huy chương bạc và 172 huy chương đồng. "
            "Đoàn Hà Nội xếp thứ hai với 133 huy chương vàng, đứng trên Quân Đội có 68 tấm huy chương vàng. "
            "Điểm sáng trong ngày thuộc về đoàn thể thao Hải Phòng khi giành thêm hai huy chương vàng để đạt mốc 48 huy chương vàng, chính thức vượt qua Công an Nhân dân để vươn lên vị trí thứ tư."
        ),
        "source": "Tuổi Trẻ / Thanh Niên / Dân Trí",
        "news_source": "TUỔI TRẺ / DÂN TRÍ",
        "credit": "Dân Trí / Tuổi Trẻ",
        "voice_preset": "primary",
        "sentence_charts": {
            "2": {
                "kind": "stat_bars",
                "kicker": "BẢNG TỔNG SẮP HUY CHƯƠNG ĐẠI HỘI 2026 (HẾT 05/12)",
                "title": "Top 5 đoàn dẫn đầu cuộc đua Huy chương Vàng",
                "unit": "Đơn vị: Số Huy chương Vàng (HCV)",
                "items": [
                    {"label": "1. TP. Hồ Chí Minh", "value": 163, "display": "163 HCV (460 HC)", "highlight": True},
                    {"label": "2. Hà Nội", "value": 133, "display": "133 HCV", "color": "linear-gradient(90deg, #38BDF8, #06B6D4)"},
                    {"label": "3. Quân Đội", "value": 68, "display": "68 HCV", "color": "linear-gradient(90deg, #F59E0B, #FBBF24)"},
                    {"label": "4. Hải Phòng (+1 bậc)", "value": 48, "display": "48 HCV", "color": "linear-gradient(90deg, #10B981, #34D399)"},
                    {"label": "5. Công an Nhân dân", "value": 47, "display": "47 HCV", "color": "linear-gradient(90deg, #64748B, #94A3B8)"},
                ],
            },
        },
        "slots": [
            _slot("title", 0, [_url(TT_DH_HUONG), _url(DT_DH_DIENKINH)], "Tuổi Trẻ / Dân Trí", "TP.HCM giữ vững ngôi đầu bảng tổng sắp với 163 HCV"),
            _slot("sentence", 1, [_url(DT_DH_DIENKINH), _url(DT_DH_BONGRO)], "Dân Trí", "Đoàn TP.HCM bứt phá ở các môn trọng điểm Olympic"),
            _slot("sentence", 2, [_url(DT_DH_BONGDA), _url(DT_DH_DIENKINH)], "Dân Trí", "TP.HCM chạm mốc 163 HCV và 460 huy chương các loại"),
            _slot("sentence", 3, [_url(DT_DH_BONGRO), _ddgs("Đoàn thể thao Hà Nội Đại hội toàn quốc")], "Dân Trí", "Hà Nội và Quân Đội bám đuổi trong top 3 toàn đoàn"),
            _slot("sentence", 4, [_ddgs("Đoàn thể thao Hải Phòng Đại hội thể thao toàn quốc"), _url(DT_DH_BONGDA)], "Tuổi Trẻ / Dân Trí", "Hải Phòng đạt 48 HCV để vượt qua Công an Nhân dân"),
        ],
    },
    {
        "id": 24,
        "group": "BÓNG CHUYỀN ĐẠI HỘI 2026",
        "title": "Xác định 4 cặp tứ kết bóng chuyền Đại hội 2026: Thử thách khó cho Thanh Thúy và Tây Ninh",
        "summary": (
            "Vòng đấu loại trực tiếp môn bóng chuyền Đại hội Thể thao toàn quốc 2026 chính thức khởi tranh từ hôm nay 6 tháng 12, với nhiều cặp đấu tứ kết hứa hẹn kịch tính ở cả hai nội dung nam và nữ. "
            "Trận thắng 3-0 của Quân Đội trước Quảng Ninh đã đẩy Tây Ninh xuống hạng ba bảng D nữ, buộc ngôi sao Trần Thị Thanh Thúy cùng đồng đội phải đối đầu thử thách nặng ký mang tên Ninh Bình. "
            "Ba cặp tứ kết nữ còn lại là màn đọ sức giữa Hà Nội gặp Hưng Yên, Quân Đội chạm trán Thanh Hóa và chủ nhà TP.HCM gặp Quảng Ninh. "
            "Ở nội dung nam, đội toàn thắng vòng bảng TP.HCM chỉ phải gặp Vĩnh Long ở tứ kết, trong khi Quân Đội đấu Hà Nội còn Đà Nẵng chạm trán Ninh Bình."
        ),
        "source": "Tuổi Trẻ / Thanh Niên / Dân Trí",
        "news_source": "TUỔI TRẺ / THANH NIÊN",
        "credit": "HVF / Như Huy",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(TT_BC_TPHCM), _url(DT_BC_1)], "HVF / Như Huy", "Xác định các cặp tứ kết bóng chuyền Đại hội 2026"),
            _slot("sentence", 1, [_url(DT_BC_1), _url(TT_BC_TPHCM)], "Như Huy / HVF", "Vòng tứ kết bóng chuyền nam nữ khởi tranh ngày 6/12"),
            _slot("sentence", 2, [_ddgs("Trần Thị Thanh Thúy bóng chuyền nữ Tây Ninh"), _url(DT_BC_1)], "Thanh Niên / Như Huy", "Tây Ninh của Thanh Thúy đụng độ Ninh Bình ở tứ kết"),
            _slot("sentence", 3, [_url(DT_BC_1), _ddgs("bóng chuyền nữ Quân Đội Hà Nội đại hội")], "Như Huy", "Hà Nội gặp Hưng Yên và Quân Đội gặp Thanh Hóa"),
            _slot("sentence", 4, [_url(TT_BC_TPHCM), _ddgs("bóng chuyền nam TP.HCM Đại hội toàn quốc")], "HVF", "Bóng chuyền nam TP.HCM sáng cửa vào bán kết"),
        ],
    },
    {
        "id": 25,
        "group": "ESPORTS VIỆT NAM",
        "title": "Đội PUBG Mobile Việt Nam Team Flash bùng nổ, giành vé vào chung kết giải 3 triệu USD",
        "summary": (
            "Đại diện thể thao điện tử Việt Nam Team Flash đang nhận cơn mưa lời khen từ truyền thông quốc tế, sau màn trình diễn bùng nổ tại Giải vô địch thế giới PUBG Mobile 2026 quy tụ 39 đội tuyển. "
            "Vượt qua hàng loạt đối thủ sừng sỏ từ Trung Quốc, Hàn Quốc và Thái Lan tại bảng Green, đội tuyển Việt Nam chễm chệ ngôi đầu với 119 điểm, bỏ xa đội xếp nhì tới 20 điểm. "
            "Kết quả áp đảo cùng danh hiệu tuyển thủ xuất sắc nhất ngày thứ hai của tài năng 19 tuổi Nguyễn Anh Quân, giúp Team Flash giành tấm vé thẳng tới vòng chung kết tổng thưởng 3 triệu USD tại Istanbul từ ngày 11 đến 13 tháng 12."
        ),
        "source": "Tuổi Trẻ",
        "news_source": "TUỔI TRẺ",
        "credit": "VNG / Esports",
        "voice_preset": "primary",
        "slots": [
            _slot("title", 0, [_url(TT_FLASH_1), _ddgs("Team Flash PUBG Mobile PMGC 2026")], "VNG", "Team Flash giành vé vào chung kết tổng PMGC 2026"),
            _slot("sentence", 1, [_url(TT_FLASH_2), _url(TT_FLASH_1)], "VNG / Tuổi Trẻ", "Giải đấu quy tụ 39 đội tuyển hàng đầu thế giới"),
            _slot("sentence", 2, [_ddgs("PUBG Mobile esports players tournament"), _url(TT_FLASH_1)], "Esports / VNG", "Team Flash dẫn đầu bảng Green với 119 điểm"),
            _slot("sentence", 3, [_url(TT_FLASH_1), _ddgs("PUBG Mobile esports trophy 3 million")], "VNG", "Nguyễn Anh Quân tỏa sáng đưa đội tới Istanbul"),
        ],
    },
    {
        "id": 26,
        "group": "TAEKWONDO VIỆT NAM",
        "title": "Taekwondo Việt Nam chia tay chuyên gia Hàn Quốc Kim Kil Tae sau 10 năm gắn bó",
        "summary": (
            "Sau tròn một thập kỷ gắn bó với nhiều thăng trầm, đội tuyển đối kháng taekwondo Việt Nam vừa quyết định nói lời chia tay chuyên gia người Hàn Quốc Kim Kil Tae. "
            "Ông Kim từng ghi dấu ấn lớn khi giúp Trương Thị Kim Tuyền đoạt huy chương vàng châu Á năm 2021 và vé dự Olympic Tokyo, nhưng thành tích gần đây lại sa sút với việc trắng tay huy chương ở giải châu Á và Asiad 2026. "
            "Theo Liên đoàn Taekwondo Việt Nam, chuyên gia người Iran Mohammad Khanloo Amirhossein đang làm việc ở đội trẻ sẽ kiêm nhiệm dẫn dắt cả đội tuyển quốc gia trong giai đoạn mới."
        ),
        "source": "Tuổi Trẻ",
        "news_source": "TUỔI TRẺ",
        "credit": "Nguyên Khôi / Tuổi Trẻ",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(TT_TAEK_KIM), _url(TT_TAEK_IRAN)], "Nguyên Khôi", "Taekwondo Việt Nam chia tay chuyên gia Kim Kil Tae"),
            _slot("sentence", 1, [_url(TT_TAEK_KIM_2), _ddgs("Kim Kil Tae taekwondo Việt Nam")], "Nguyên Khôi", "Khép lại hành trình 10 năm gắn bó cùng đội tuyển"),
            _slot("sentence", 2, [_ddgs("Trương Thị Kim Tuyền taekwondo Olympic"), _url(TT_TAEK_KIM)], "VFF / Nguyên Khôi", "Dấu ấn Olympic Tokyo nhưng hụt bước tại Asiad 2026"),
            _slot("sentence", 3, [_url(TT_TAEK_IRAN), _url(TT_TAEK_KIM)], "Nguyên Khôi", "Chuyên gia Iran Mohammad Khanloo tiếp quản đội tuyển"),
        ],
    },

    # ═══════════════ MỤC 27: CÁC TIN THỂ THAO KHÁC (100% GIỌNG NỮ NGỌC HUYỀN) ═══════════════
    {
        "id": 27,
        "group": "CÁC TIN THỂ THAO KHÁC",
        "title": "Điểm nhanh các tin thể thao đáng chú ý khác",
        "summary": (
            "Tại Ngoại hạng Anh vòng 14, Dominic Calvert-Lewin lập cú đúp giúp Leeds United thắng Ipswich Town 2-1, Hull City thắng Bournemouth 2-0 để chấm dứt mạch 12 trận bất bại của đối thủ, còn Nottingham Forest hòa Brighton 0-0. "
            "Ở giải vô địch quốc gia Scotland, Celtic thắng đậm St Johnstone 5-1 để đòi lại ngôi đầu bảng khi James Forrest ghi bàn mùa thứ 18 liên tiếp, còn Hearts đè bẹp St Mirren 5-0. "
            "Chuyển sang Ligue 1 tại Pháp, đội nhì bảng Paris FC bị Le Mans cầm hòa 0-0, Lille hòa Auxerre 1-1 dù tung ra 32 cú sút, còn đội cuối bảng Le Havre thắng sốc Lens 1-0. "
            "Trên sàn quyền anh tại Anh, tay đấm Conah Walker hạ knock-out Alexis Rocha ngay hiệp hai ở trận tranh suất đánh đai vô địch WBA hạng bán trung, chỉ ít tuần sau khi mẹ anh qua đời. "
            "Ở môn phi tiêu thế giới WDF, thần đồng 16 tuổi Mitchell Lawrie dừng bước đáng tiếc ở bán kết với tỷ số 3-5 trước Franko Giuliani, dù suýt tạo nên màn ngược dòng ngoạn mục sau khi bị dẫn 0-4. "
            "Tại giải bóng bầu dục Anh, đội đầu bảng Leicester Tigers thắng ngược Harlequins 32-28, trong khi ở giải cricket nữ Australia, Sydney Sixers thắng nghẹt thở ở lượt bóng cuối để trở thành đội đầu tiên ba lần vô địch. "
            "Ở bóng đá nữ khu vực Bắc Trung Mỹ, đội tuyển Mỹ đánh bại Mexico 3-1 để giành hạng ba giải vô địch CONCACAF, nhường trận chung kết cho hai đội tuyển Canada và Jamaica. "
            "Tại Ngoại hạng Anh tối nay, tâm điểm vòng 14 sẽ hướng về trận derby Bắc London đầy duyên nợ giữa đội đầu bảng Arsenal và câu lạc bộ Tottenham. "
            "Chuyển sang thể thao Việt Nam, tiền vệ trẻ Chu Ngọc Nguyễn Lực được chuyên trang YouthStats của Nhật Bản xếp thứ tám về chỉ số tấn công tại U17 World Cup 2026. "
            "Cùng lúc, tiền đạo 19 tuổi Nguyễn Lê Phát của câu lạc bộ Ninh Bình cũng đứng thứ ba, trong danh sách 19 ngôi sao trẻ nổi bật nhất châu Á do chuyên trang Rising Ballers bình chọn. "
            "Ở giải đấu quốc tế mới, Giải đua xe địa hình Trường Sơn Rally 2026 lần đầu tiên được tổ chức tại cánh đồng điện gió tỉnh Quảng Trị, quy tụ 16 đội đua ô tô và 29 tay đua mô tô. "
            "Tại TP.HCM, Giải Marathon Quốc tế Techcombank 2026 chính thức diễn ra trong hai ngày 5 và 6 tháng 12 với quy mô hàng đầu cả nước. "
            "Trong hoạt động cộng đồng khu vực, bầu Đức vừa tài trợ xây dựng sân vận động quốc tế trị giá 2 triệu USD, mang tên Stung Treng HAGL dành tặng tỉnh Stung Treng của Campuchia. "
            "Khép lại bản tin, bảy cơ thủ carom ba băng Việt Nam gồm Trần Quyết Chiến, Bao Phương Vinh, Trần Thanh Lực và Chiêm Hồng Thái đã lên đường sang Ai Cập. "
            "Tất cả đều hướng tới mục tiêu săn danh hiệu đầu tiên trong năm, tại chặng World Cup billiards diễn ra từ ngày 6 đến 12 tháng 12."
        ),
        "source": "BBC Sport / Sky Sports / The Guardian / Tuổi Trẻ / Thanh Niên / Dân Trí",
        "news_source": "BBC SPORT / SKY SPORTS / TUỔI TRẺ",
        "credit": "Sky Sports / Getty Images / Tuổi Trẻ / Thanh Niên",
        "voice_preset": "secondary",
        "slots": [
            _slot("title", 0, [_url(TT_MARATHON_HCM), _url(TT_RALLY_QT)], "Techcombank / Hoàng Táo", "Điểm nhanh các tin thể thao đáng chú ý khác"),
            _slot("sentence", 1, [_ddgs("Dominic Calvert-Lewin Leeds United Ipswich"), _ddgs("Hull City Bournemouth football match")], "Getty Images", "Leeds thắng Ipswich 2-1, Hull City thắng Bournemouth 2-0"),
            _slot("sentence", 2, [_url(SKY_CELTIC), _url(SKY_HEARTS)], "Sky Sports", "Celtic thắng St Johnstone 5-1, Hearts thắng St Mirren 5-0"),
            _slot("sentence", 3, [_ddgs("Lille Auxerre Ligue 1 football action"), _ddgs("RC Lens Le Havre Ligue 1 football")], "Getty Images", "Paris FC hòa 0-0, Le Havre thắng sốc Lens 1-0"),
            _slot("sentence", 4, [_ddgs("Conah Walker Alexis Rocha boxing knockout"), _ddgs("Conah Walker boxer celebration")], "Getty Images", "Conah Walker hạ knock-out Alexis Rocha hiệp 2"),
            _slot("sentence", 5, [_url(SKY_LAWRIE_DARTS), _ddgs("WDF World Darts Championship Lakeside")], "Sky Sports", "Mitchell Lawrie dừng bước ở bán kết WDF Darts"),
            _slot("sentence", 6, [_url(GUA_RUGBY_LEIC), _url(GUA_WBBL_SIXERS)], "Shutterstock / Getty", "Leicester Tigers thắng Harlequins và Sydney Sixers vô địch WBBL"),
            _slot("sentence", 7, [_url(GUA_USWNT_MEX), _ddgs("USWNT Mexico Concacaf W Championship")], "Getty Images", "Tuyển nữ Mỹ thắng Mexico 3-1 giành hạng ba CONCACAF"),
            _slot("sentence", 8, [_url(GUA_SPURS_ARS), _ddgs("Arsenal Tottenham North London derby 2026")], "Reuters", "Tâm điểm derby Bắc London giữa Arsenal và Tottenham"),
            _slot("sentence", 9, [_url(DT_NGUYEN_LUC), _ddgs("U17 Việt Nam World Cup 2026")], "VFF / Dân Trí", "Chu Ngọc Nguyễn Lực lọt top 8 tấn công U17 World Cup"),
            _slot("sentence", 10, [_url(TT_LE_PHAT), _ddgs("Nguyễn Lê Phát U23 Việt Nam Ninh Bình")], "Nguyên Khôi / Tuổi Trẻ", "Nguyễn Lê Phát đứng thứ ba danh sách ngôi sao trẻ châu Á"),
            _slot("sentence", 11, [_url(TT_RALLY_QT), _ddgs("Trường Sơn Rally Quảng Trị xe bán tải")], "Hoàng Táo / Tuổi Trẻ", "Giải Trường Sơn Rally 2026 tại cánh đồng điện gió Quảng Trị"),
            _slot("sentence", 12, [_url(TT_MARATHON_HCM), _ddgs("Giải Marathon Quốc tế TPHCM Techcombank")], "Techcombank / Tuổi Trẻ", "Giải Marathon Quốc tế TP.HCM Techcombank 2026 khai mạc"),
            _slot("sentence", 13, [_url(TN_BAU_DUC_CAM), _ddgs("Bầu Đức HAGL sân vận động Stung Treng")], "Thanh Niên", "Bầu Đức tài trợ xây sân vận động Stung Treng HAGL tại Campuchia"),
            _slot("sentence", 14, [_url(TN_BILLIARDS_TQC), _ddgs("Trần Quyết Chiến Bao Phương Vinh billiards")], "Thanh Niên", "7 cơ thủ Việt Nam dự World Cup billiards tại Ai Cập"),
            _slot("sentence", 15, [_ddgs("billiards carom 3 cushion World Cup Hurghada"), _url(TN_BILLIARDS_TQC)], "UMB / Thanh Niên", "Chặng World Cup Hurghada diễn ra từ 6 đến 12/12"),
        ],
    },
]
