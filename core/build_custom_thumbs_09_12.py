#!/usr/bin/env python3
"""
Tạo bộ 3 ảnh Thumbnail 16:9 thiết kế HTML/CSS riêng biệt cho Bản tin Ngày 09.12.2026,
bám sát 1-1 theo 3 Option tiêu đề trong outputs/09.12.2026/mota.txt:
  - thumbnail_A.jpg (+ thumbnail.jpg): Barcelona hạ Man City, Bayern thua sốc 3-5 & TP.HCM dẫn đầu Đại hội
  - thumbnail_B.jpg: Man City gục ngã tại Camp Nou, Bayern thủng 5 bàn & Lê Quang Liêm giành HCV
  - thumbnail_C.jpg: Đêm sốc Champions League: Bayern thảm bại, Man Utd thoát thua & Ronaldo đen đủi
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "core/diemdoc"))

import paths  # noqa: E402

DAY_DIR = ROOT / "outputs/09.12.2026"
IMG_DIR = DAY_DIR / "images"
QA_DIR = DAY_DIR / "qa"
CACHE_DIR = Path(os.path.expanduser("~/Library/Caches/DiemDoc/custom_thumbs_09_12"))


def img_url(name: str) -> str:
    p = IMG_DIR / name
    assert p.exists(), f"Thiếu ảnh nguồn: {p}"
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    dst = CACHE_DIR / name
    if not dst.exists() or dst.stat().st_size != p.stat().st_size:
        shutil.copy2(p, dst)
    return paths.file_url(str(dst.resolve()))


def logo_url() -> str:
    p = ROOT / "assets/logo/diem-doc-logo-1.png"
    assert p.exists(), f"Thiếu logo: {p}"
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    dst = CACHE_DIR / "diem-doc-logo-1.png"
    if not dst.exists():
        shutil.copy2(p, dst)
    return paths.file_url(str(dst.resolve()))


def _font_url(rel: str) -> str:
    src = ROOT / "assets/fonts" / rel
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    dst = CACHE_DIR / Path(rel).name
    if not dst.exists():
        shutil.copy2(src, dst)
    return paths.file_url(str(dst.resolve()))


def font_css() -> str:
    return f"""
    @font-face {{
      font-family: 'AntonLocal';
      src: url('{_font_url("Anton/Anton-Regular.ttf")}') format('truetype');
      font-weight: 400; font-style: normal;
    }}
    @font-face {{
      font-family: 'BarlowCond';
      src: url('{_font_url("Barlow_Condensed/BarlowCondensed-Bold.ttf")}') format('truetype');
      font-weight: 700; font-style: normal;
    }}
    @font-face {{
      font-family: 'BarlowCond';
      src: url('{_font_url("Barlow_Condensed/BarlowCondensed-ExtraBold.ttf")}') format('truetype');
      font-weight: 800; font-style: normal;
    }}
    @font-face {{
      font-family: 'BeVietnam';
      src: url('{_font_url("Be_Vietnam_Pro/BeVietnamPro-SemiBold.ttf")}') format('truetype');
      font-weight: 600; font-style: normal;
    }}
    @font-face {{
      font-family: 'BeVietnam';
      src: url('{_font_url("Be_Vietnam_Pro/BeVietnamPro-Bold.ttf")}') format('truetype');
      font-weight: 700; font-style: normal;
    }}
    @font-face {{
      font-family: 'JetMono';
      src: url('{_font_url("JetBrains_Mono/JetBrainsMono-VariableFont_wght.ttf")}') format('truetype');
      font-weight: 100 900; font-style: normal;
    }}
    """


BASE_CSS = f"""
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{
  width: 1920px; height: 1080px; overflow: hidden;
  background: #060911; color: #F8FAFC;
  font-family: 'BeVietnam', sans-serif;
  -webkit-font-smoothing: antialiased;
}}
{font_css()}
.canvas {{
  position: relative; width: 1920px; height: 1080px; overflow: hidden;
  background: #060911;
}}
.dd-brand {{
  display: inline-flex; align-items: center; gap: 12px;
  padding: 9px 18px 9px 12px; border-radius: 999px;
  background: rgba(8, 12, 22, 0.92);
  border: 1.5px solid rgba(0, 229, 255, 0.48);
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.5);
}}
.dd-brand img {{ width: 34px; height: 34px; border-radius: 50%; object-fit: cover; }}
.dd-brand span {{
  font-family: 'JetMono', monospace; font-size: 19px; font-weight: 800;
  letter-spacing: 0.08em; color: #F8FAFC;
}}
"""


def html_option_a() -> str:
    """Option A: Barcelona hạ Man City, Bayern thua sốc 3-5 & TP.HCM dẫn đầu Đại hội."""
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>{BASE_CSS}
    .bg-hero {{
      position: absolute; left: 0; top: 0; width: 1220px; height: 1080px;
      object-fit: cover; object-position: 50% 18%;
      filter: contrast(1.08) brightness(0.95);
      -webkit-mask-image: linear-gradient(90deg, black 0%, black 66%, rgba(0,0,0,0.4) 86%, transparent 100%);
      mask-image: linear-gradient(90deg, black 0%, black 66%, rgba(0,0,0,0.4) 86%, transparent 100%);
    }}
    .scrim {{
      position: absolute; inset: 0;
      background:
        linear-gradient(180deg, rgba(6,9,17,0.82) 0%, rgba(6,9,17,0.12) 28%, rgba(6,9,17,0.30) 58%, rgba(6,9,17,0.97) 100%),
        linear-gradient(90deg, rgba(6,9,17,0.32) 0%, rgba(6,9,17,0.14) 48%, rgba(6,9,17,0.96) 64%, #060911 100%);
    }}
    .top-bar {{
      position: absolute; top: 40px; left: 52px; right: 52px;
      display: flex; align-items: center; justify-content: space-between; z-index: 20;
    }}
    .top-left {{ display: flex; align-items: center; gap: 16px; }}
    .ucl-pill {{
      padding: 10px 20px; border-radius: 10px;
      background: linear-gradient(90deg, #0284C7, #00E5FF); color: #050811;
      font-family: 'JetMono', monospace; font-size: 19px; font-weight: 900;
      letter-spacing: 0.06em; box-shadow: 0 8px 24px rgba(0,229,255,0.4);
    }}
    .date-tag {{
      padding: 10px 20px; border-radius: 10px;
      background: rgba(6,9,17,0.88); border: 1.5px solid #00E5FF;
      color: #00E5FF; font-family: 'JetMono', monospace; font-size: 20px; font-weight: 800;
    }}
    .score-hud {{
      position: absolute; left: 52px; top: 142px; z-index: 20;
      display: inline-flex; align-items: center; gap: 22px;
      padding: 16px 28px; border-radius: 16px;
      background: rgba(7,11,20,0.92); border: 2px solid rgba(0,229,255,0.65);
      box-shadow: 0 16px 36px rgba(0,0,0,0.72);
    }}
    .team-lbl {{
      font-family: 'BarlowCond', sans-serif; font-size: 40px; font-weight: 800;
      letter-spacing: 0.04em; color: #FFFFFF;
    }}
    .team-lbl.mci {{ color: #7DD3FC; }}
    .score-num {{
      padding: 4px 20px; border-radius: 10px;
      background: linear-gradient(135deg, #00E5FF, #0284C7);
      font-family: 'AntonLocal', sans-serif; font-size: 52px; line-height: 1; color: #050811;
    }}
    .left-copy {{
      position: absolute; left: 52px; bottom: 48px; width: 1050px; z-index: 20;
    }}
    .kicker {{
      display: inline-block; padding: 8px 18px; border-radius: 8px; margin-bottom: 14px;
      background: rgba(250,204,21,0.16); border-left: 6px solid #FACC15;
      font-family: 'BarlowCond', sans-serif; font-size: 32px; font-weight: 800;
      color: #FACC15; text-transform: uppercase; letter-spacing: 0.04em;
    }}
    .hero-h {{
      font-family: 'AntonLocal', sans-serif; font-size: 120px; line-height: 0.95;
      color: #FFFFFF; text-transform: uppercase; text-shadow: 0 10px 30px rgba(0,0,0,0.95);
    }}
    .hero-h .c {{ color: #00E5FF; }}
    .hero-sub {{
      margin-top: 14px; font-size: 26px; font-weight: 700; color: #E2E8F0;
      text-shadow: 0 4px 12px rgba(0,0,0,0.9);
    }}
    .right-col {{
      position: absolute; right: 52px; top: 132px; bottom: 48px; width: 710px;
      display: flex; flex-direction: column; gap: 24px; z-index: 20;
    }}
    .rcard {{
      position: relative; flex: 1; border-radius: 22px; overflow: hidden;
      background: #0F172A; box-shadow: 0 24px 54px rgba(0,0,0,0.82);
    }}
    .rcard.red {{ border: 3px solid rgba(239,68,68,0.88); }}
    .rcard.gold {{ border: 3px solid rgba(250,204,21,0.88); }}
    .rcard img {{
      width: 100%; height: 100%; object-fit: cover; filter: contrast(1.06) brightness(0.92);
    }}
    .rcard .grad {{
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(6,9,17,0.16) 0%, rgba(6,9,17,0.42) 48%, rgba(6,9,17,0.97) 100%);
    }}
    .rtop {{
      position: absolute; top: 18px; left: 20px; right: 20px;
      display: flex; justify-content: space-between; align-items: center;
    }}
    .rpill {{
      padding: 8px 16px; border-radius: 9px;
      font-family: 'JetMono', monospace; font-size: 18px; font-weight: 800; color: #FFFFFF;
    }}
    .rpill.red {{ background: #DC2626; }}
    .rpill.gold {{ background: #D97706; }}
    .rkpi {{
      padding: 8px 16px; border-radius: 9px;
      background: rgba(6,9,17,0.92); border: 1.5px solid rgba(255,255,255,0.28);
      font-family: 'JetMono', monospace; font-size: 19px; font-weight: 900; color: #FACC15;
    }}
    .rbot {{ position: absolute; left: 24px; right: 24px; bottom: 20px; }}
    .rh {{
      font-family: 'AntonLocal', sans-serif; font-size: 56px; line-height: 0.98;
      color: #FFFFFF; text-transform: uppercase; text-shadow: 0 4px 16px rgba(0,0,0,0.95);
    }}
    .rh .r {{ color: #F87171; }}
    .rh .y {{ color: #FACC15; }}
    .rs {{ margin-top: 6px; font-size: 21px; font-weight: 700; color: #CBD5E1; }}
    </style></head><body><div class="canvas">
      <img class="bg-hero" src="{img_url('Tin_01_1.jpg')}" alt="">
      <div class="scrim"></div>
      <div class="top-bar">
        <div class="top-left">
          <div class="dd-brand"><img src="{logo_url()}" alt=""><span>ĐIỂM ĐỌC THỂ THAO</span></div>
          <div class="ucl-pill">CHAMPIONS LEAGUE • ĐỈNH BẢNG</div>
        </div>
        <div class="date-tag">BẢN TIN 09/12</div>
      </div>
      <div class="score-hud">
        <div class="team-lbl">BARCELONA</div>
        <div class="score-num">2 - 1</div>
        <div class="team-lbl mci">MAN CITY</div>
      </div>
      <div class="left-copy">
        <div class="kicker">RAPHINHA KẾT LIỄU • MAN CITY RƠI HẠNG 10</div>
        <div class="hero-h">BARCA <span class="c">HẠ ĐẸP</span><br>MAN CITY</div>
        <div class="hero-sub">Fermín López và Raphinha giúp đội chủ sân Camp Nou chiếm đỉnh bảng với 15 điểm</div>
      </div>
      <div class="right-col">
        <div class="rcard red">
          <img src="{img_url('Tin_02_2.jpg')}" style="object-position: center 22%;" alt="">
          <div class="grad"></div>
          <div class="rtop">
            <div class="rpill red">ĐỊA CHẤN ALLIANZ ARENA</div>
            <div class="rkpi">ĐỨT MẠCH 40 TRẬN</div>
          </div>
          <div class="rbot">
            <div class="rh">BAYERN THUA SỐC <span class="r">3 - 5</span></div>
            <div class="rs">Slavia Prague tạo cơn địa chấn khó tin ngay trên đất Đức</div>
          </div>
        </div>
        <div class="rcard gold">
          <img src="{img_url('Tin_15_1.jpg')}" style="object-position: center 22%;" alt="">
          <div class="grad"></div>
          <div class="rtop">
            <div class="rpill gold">ĐẠI HỘI TOÀN QUỐC 2026</div>
            <div class="rkpi">TP.HCM 179 HCV</div>
          </div>
          <div class="rbot">
            <div class="rh">TP.HCM <span class="y">DẪN ĐẦU</span> ĐẠI HỘI</div>
            <div class="rs">Hà Nội đạt 154 HCV; Quàng Thị Tâm và Nguyễn Hữu Cường phá kỷ lục cử tạ</div>
          </div>
        </div>
      </div>
    </div></body></html>"""


def html_option_b() -> str:
    """Option B: Man City gục ngã tại Camp Nou, Bayern thủng 5 bàn & Lê Quang Liêm giành HCV."""
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>{BASE_CSS}
    .top-hdr {{
      position: absolute; top: 34px; left: 46px; right: 46px; z-index: 30;
      display: flex; align-items: center; justify-content: space-between;
    }}
    .hdr-center {{
      padding: 9px 26px; border-radius: 999px;
      background: rgba(10,16,30,0.92); border: 1.5px solid rgba(250,204,21,0.6);
      font-family: 'BarlowCond', sans-serif; font-size: 30px; font-weight: 800;
      letter-spacing: 0.08em; color: #FACC15; text-transform: uppercase;
    }}
    .hdr-date {{
      padding: 10px 22px; border-radius: 10px;
      background: #0284C7; color: #FFFFFF;
      font-family: 'JetMono', monospace; font-size: 20px; font-weight: 800;
    }}
    .triptych {{
      position: absolute; inset: 0;
      display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 10px;
      background: #03060C; padding: 0;
    }}
    .col {{
      position: relative; overflow: hidden; height: 1080px;
    }}
    .col img {{
      width: 100%; height: 100%; object-fit: cover;
      filter: contrast(1.08) brightness(0.92);
    }}
    .col .scrim {{
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(5,8,17,0.86) 0%, rgba(5,8,17,0.14) 30%, rgba(5,8,17,0.28) 54%, rgba(5,8,17,0.98) 100%);
    }}
    .col-bar {{
      position: absolute; left: 0; right: 0; bottom: 0; height: 10px; z-index: 25;
    }}
    .col.c1 .col-bar {{ background: #00E5FF; box-shadow: 0 0 24px #00E5FF; }}
    .col.c2 .col-bar {{ background: #EF4444; box-shadow: 0 0 24px #EF4444; }}
    .col.c3 .col-bar {{ background: #FACC15; box-shadow: 0 0 24px #FACC15; }}
    .col-content {{
      position: absolute; left: 32px; right: 32px; bottom: 44px; z-index: 20;
    }}
    .tag {{
      display: inline-block; padding: 8px 16px; border-radius: 8px; margin-bottom: 14px;
      font-family: 'JetMono', monospace; font-size: 18px; font-weight: 900; color: #050811;
    }}
    .tag.c {{ background: #00E5FF; }}
    .tag.r {{ background: #EF4444; color: #FFFFFF; }}
    .tag.y {{ background: #FACC15; }}
    .col-num {{
      font-family: 'AntonLocal', sans-serif; font-size: 108px; line-height: 0.90;
      margin-bottom: 8px; text-shadow: 0 8px 26px rgba(0,0,0,0.95);
    }}
    .col-num.c {{ color: #38BDF8; }}
    .col-num.r {{ color: #F87171; }}
    .col-num.y {{ color: #FACC15; }}
    .col-h {{
      font-family: 'AntonLocal', sans-serif; font-size: 62px; line-height: 0.98;
      color: #FFFFFF; text-transform: uppercase; text-shadow: 0 6px 20px rgba(0,0,0,0.95);
    }}
    .col-s {{
      margin-top: 10px; font-size: 22px; font-weight: 700; color: #CBD5E1; line-height: 1.3;
    }}
    </style></head><body><div class="canvas">
      <div class="top-hdr">
        <div class="dd-brand"><img src="{logo_url()}" alt=""><span>ĐIỂM ĐỌC THỂ THAO</span></div>
        <div class="hdr-center">TÂM ĐIỂM CHAMPIONS LEAGUE &amp; ĐẠI HỘI 2026</div>
        <div class="hdr-date">TIN 09/12</div>
      </div>
      <div class="triptych">
        <div class="col c1">
          <img src="{img_url('Tin_01_5.jpg')}" style="object-position: 62% 20%;" alt="">
          <div class="scrim"></div>
          <div class="col-content">
            <div class="tag c">CAMP NOU • RƠI HẠNG 10</div>
            <div class="col-num c">1 - 2</div>
            <div class="col-h">MAN CITY<br>GỤC NGÃ</div>
            <div class="col-s">Haaland gỡ hòa nhưng Raphinha kết liễu phút 78</div>
          </div>
          <div class="col-bar"></div>
        </div>
        <div class="col c2">
          <img src="{img_url('Tin_02_1.jpg')}" style="object-position: 50% 18%;" alt="">
          <div class="scrim"></div>
          <div class="col-content">
            <div class="tag r">SỐC NHẤT LƯỢT 6</div>
            <div class="col-num r">3 - 5</div>
            <div class="col-h">BAYERN THỦNG<br>5 BÀN SÂN NHÀ</div>
            <div class="col-s">Slavia Prague cắt đứt 40 trận bất bại của Hùm xám</div>
          </div>
          <div class="col-bar"></div>
        </div>
        <div class="col c3">
          <img src="{img_url('Tin_16_1.jpg')}" style="object-position: 65% 20%;" alt="">
          <div class="scrim"></div>
          <div class="col-content">
            <div class="tag y">ĐẠI HỘI TOÀN QUỐC</div>
            <div class="col-num y">HCV</div>
            <div class="col-h">LÊ QUANG LIÊM<br>TỎA SÁNG</div>
            <div class="col-s">Giành HCV cờ nhanh đôi nam nữ cho đoàn TP.HCM</div>
          </div>
          <div class="col-bar"></div>
        </div>
      </div>
    </div></body></html>"""


def html_option_c() -> str:
    """Option C: Đêm sốc Champions League: Bayern thảm bại, Man Utd thoát thua & Ronaldo đen đủi."""
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>{BASE_CSS}
    .grid-bg {{
      position: absolute; inset: 0;
      background:
        radial-gradient(circle at 50% 35%, rgba(220,38,38,0.22), transparent 52%),
        linear-gradient(135deg, #050811 0%, #0B1222 100%);
    }}
    .wrap {{
      position: relative; width: 1920px; height: 1080px; padding: 34px 44px 42px;
      display: grid; grid-template-rows: auto minmax(0, 1fr); gap: 22px; z-index: 10;
    }}
    .hdr {{
      display: flex; align-items: center; justify-content: space-between;
    }}
    .hdr-alert {{
      padding: 10px 26px; border-radius: 999px;
      background: linear-gradient(90deg, #DC2626, #EA580C); color: #FFFFFF;
      font-family: 'BarlowCond', sans-serif; font-size: 32px; font-weight: 800;
      letter-spacing: 0.06em; text-transform: uppercase;
      box-shadow: 0 8px 24px rgba(220,38,38,0.45);
    }}
    .hdr-date {{
      padding: 10px 22px; border-radius: 10px;
      background: rgba(0,229,255,0.14); border: 1.5px solid #00E5FF;
      color: #00E5FF; font-family: 'JetMono', monospace; font-size: 20px; font-weight: 800;
    }}
    .stage {{
      display: grid; grid-template-columns: 0.92fr 1.16fr 0.92fr; gap: 22px; min-height: 0; height: 100%;
    }}
    .card {{
      position: relative; border-radius: 24px; overflow: hidden; min-height: 0;
      background: #0F172A; box-shadow: 0 24px 56px rgba(0,0,0,0.85);
    }}
    .card.left {{ border: 2.5px solid rgba(250,204,21,0.82); }}
    .card.center {{ border: 3.5px solid rgba(239,68,68,0.95); }}
    .card.right {{ border: 2.5px solid rgba(0,229,255,0.82); }}
    .card img {{
      width: 100%; height: 100%; object-fit: cover;
      filter: contrast(1.08) brightness(0.92);
    }}
    .card .shade {{
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(6,9,17,0.34) 0%, rgba(6,9,17,0.22) 45%, rgba(6,9,17,0.97) 100%);
    }}
    .card-top {{
      position: absolute; top: 20px; left: 20px; right: 20px;
      display: flex; justify-content: space-between; align-items: center; z-index: 10;
    }}
    .pill {{
      padding: 8px 16px; border-radius: 9px;
      font-family: 'JetMono', monospace; font-size: 17px; font-weight: 900; color: #FFFFFF;
    }}
    .pill.y {{ background: #D97706; }}
    .pill.r {{ background: #DC2626; }}
    .pill.c {{ background: #0284C7; }}
    .stat {{
      padding: 8px 14px; border-radius: 9px;
      background: rgba(6,9,17,0.90); border: 1.5px solid rgba(255,255,255,0.26);
      font-family: 'JetMono', monospace; font-size: 17px; font-weight: 800; color: #FACC15;
    }}
    .card-bot {{
      position: absolute; left: 24px; right: 24px; bottom: 24px; z-index: 10;
    }}
    .center-score {{
      display: inline-block; padding: 6px 22px; border-radius: 12px; margin-bottom: 12px;
      background: #DC2626; color: #FFFFFF;
      font-family: 'AntonLocal', sans-serif; font-size: 68px; line-height: 1;
      box-shadow: 0 10px 26px rgba(220,38,38,0.5);
    }}
    .ctitle {{
      font-family: 'AntonLocal', sans-serif; font-size: 64px; line-height: 0.96;
      color: #FFFFFF; text-transform: uppercase; text-shadow: 0 6px 20px rgba(0,0,0,0.95);
    }}
    .ctitle.big {{ font-size: 76px; }}
    .ctitle .y {{ color: #FACC15; }}
    .ctitle .r {{ color: #F87171; }}
    .ctitle .c {{ color: #00E5FF; }}
    .csub {{
      margin-top: 10px; font-size: 21px; font-weight: 700; color: #E2E8F0; line-height: 1.3;
    }}
    </style></head><body><div class="canvas">
      <div class="grid-bg"></div>
      <div class="wrap">
        <div class="hdr">
          <div class="dd-brand"><img src="{logo_url()}" alt=""><span>ĐIỂM ĐỌC THỂ THAO</span></div>
          <div class="hdr-alert">ĐÊM ĐIÊN RỒ CHAMPIONS LEAGUE &amp; CHÂU Á</div>
          <div class="hdr-date">BẢN TIN 09/12</div>
        </div>
        <div class="stage">
          <div class="card left">
            <img src="{img_url('Tin_03_1.jpg')}" style="object-position: 48% 22%;" alt="">
            <div class="shade"></div>
            <div class="card-top">
              <div class="pill y">OLD TRAFFORD</div>
              <div class="stat">CHỊU 28 CÚ SÚT</div>
            </div>
            <div class="card-bot">
              <div class="ctitle">MAN UTD<br><span class="y">THOÁT THUA 1-1</span></div>
              <div class="csub">RB Leipzig ép nghẹt thở; thầy trò Pochettino mới có 8 điểm</div>
            </div>
          </div>
          <div class="card center">
            <img src="{img_url('Tin_02_2.jpg')}" style="object-position: center 25%;" alt="">
            <div class="shade"></div>
            <div class="card-top">
              <div class="pill r">ALLIANZ ARENA</div>
              <div class="stat">SLAVIA PRAGUE TẠO SỐC</div>
            </div>
            <div class="card-bot">
              <div class="center-score">BAYERN 3 - 5</div>
              <div class="ctitle big">HÙM XÁM <span class="r">THẢM BẠI</span></div>
              <div class="csub">Đứt mạch 40 trận bất bại sân nhà vòng bảng từ năm 2013</div>
            </div>
          </div>
          <div class="card right">
            <img src="{img_url('Tin_05_1.jpg')}" style="object-position: 50% 18%;" alt="">
            <div class="shade"></div>
            <div class="card-top">
              <div class="pill c">AFC CHAMPIONS</div>
              <div class="stat">BÀN THỨ 989</div>
            </div>
            <div class="card-bot">
              <div class="ctitle">RONALDO<br><span class="c">ĐEN ĐỦI KHÓ TIN</span></div>
              <div class="csub">Đá hỏng cận thành, kiến tạo cho đối thủ và bị đàn em nẫng bàn</div>
            </div>
          </div>
        </div>
      </div>
    </div></body></html>"""


SPECS = [
    ("Option A | Barcelona hạ Man City, Bayern thua sốc 3-5 & TP.HCM dẫn đầu Đại hội", "thumbnail_A.jpg", html_option_a),
    ("Option B | Man City gục ngã tại Camp Nou, Bayern thủng 5 bàn & Lê Quang Liêm giành HCV", "thumbnail_B.jpg", html_option_b),
    ("Option C | Đêm sốc Champions League: Bayern thảm bại, Man Utd thoát thua & Ronaldo đen đủi", "thumbnail_C.jpg", html_option_c),
]


def main() -> None:
    DAY_DIR.mkdir(parents=True, exist_ok=True)
    QA_DIR.mkdir(parents=True, exist_ok=True)
    CACHE_DIR.mkdir(parents=True, exist_ok=True)

    rendered = []
    chrome_bin = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    for label, fname, builder in SPECS:
        html_path = CACHE_DIR / f"{Path(fname).stem}.html"
        html_path.write_text(builder(), encoding="utf-8")
        tmp_png = CACHE_DIR / f"{Path(fname).stem}.png"
        tmp_jpg = CACHE_DIR / fname
        out_jpg = DAY_DIR / fname
        cmd = [
            chrome_bin,
            "--headless=new",
            "--no-sandbox",
            "--disable-gpu",
            "--window-size=1920,1080",
            "--hide-scrollbars",
            "--allow-file-access-from-files",
            "--virtual-time-budget=2000",
            f"--screenshot={tmp_png}",
            paths.file_url(str(html_path)),
        ]
        subprocess.run(cmd, check=True, timeout=30, capture_output=True)
        with Image.open(tmp_png) as im:
            assert im.size == (1920, 1080), f"Kích thước sai {fname}: {im.size}"
            im.convert("RGB").save(tmp_jpg, "JPEG", quality=92)
        shutil.copy2(tmp_jpg, out_jpg)
        print(f"[ok] {label} -> {out_jpg.name} ({out_jpg.stat().st_size // 1024} KB)", flush=True)
        rendered.append((label, out_jpg))

    shutil.copy2(DAY_DIR / "thumbnail_A.jpg", DAY_DIR / "thumbnail.jpg")
    print("[ok] Đã cập nhật thumbnail.jpg từ thumbnail_A.jpg")

    font_path = ROOT / "assets/fonts/Be_Vietnam_Pro/BeVietnamPro-Bold.ttf"
    pil_font = ImageFont.truetype(str(font_path), 22)
    tw, th, bar_h = 1280, 720, 48
    cell_h = th + bar_h
    sheet = Image.new("RGB", (tw, cell_h * 3), (8, 12, 20))
    draw = ImageDraw.Draw(sheet)
    for idx, (label, jp) in enumerate(rendered):
        im = Image.open(jp).convert("RGB").resize((tw, th), Image.Resampling.LANCZOS)
        y = idx * cell_h
        draw.rectangle([0, y, tw, y + bar_h], fill=(15, 23, 42))
        draw.text((20, y + 12), label, font=pil_font, fill=(252, 211, 77))
        sheet.paste(im, (0, y + bar_h))

    preview_p = QA_DIR / "thumbnails_preview_09_12.jpg"
    sheet.save(preview_p, quality=90)
    print(f"[QA] Đã xuất bảng so sánh 3 ảnh: {preview_p}")


if __name__ == "__main__":
    main()
