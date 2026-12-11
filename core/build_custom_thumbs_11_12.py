#!/usr/bin/env python3
"""
Tạo bộ 3 ảnh Thumbnail 16:9 thiết kế HTML/CSS riêng biệt cho Bản tin Ngày 11.12.2026,
bám sát 1-1 theo 3 Option tiêu đề trong outputs/11.12.2026/mota.txt:
  - thumbnail_A.jpg (+ thumbnail.jpg): AC Milan hạ Sunderland 3-0, chung kết U17 World Cup & CAHN thoát thua phút bù
  - thumbnail_B.jpg: Man Utd sắp sang Việt Nam đấu PSG? Fury từ chối bắt tay Joshua & Sindarov vô địch
  - thumbnail_C.jpg: Địa chấn Europa League, Juventus lên đỉnh & Quyết Chiến suýt hạ số 1 thế giới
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

DAY_DIR = ROOT / "outputs/11.12.2026"
IMG_DIR = DAY_DIR / "images"
QA_DIR = DAY_DIR / "qa"
CACHE_DIR = Path(os.path.expanduser("~/Library/Caches/DiemDoc/custom_thumbs_11_12"))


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
  border: 1.5px solid rgba(0, 229, 255, 0.52);
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.55);
}}
.dd-brand img {{ width: 34px; height: 34px; border-radius: 50%; object-fit: cover; }}
.dd-brand span {{
  font-family: 'JetMono', monospace; font-size: 19px; font-weight: 800;
  letter-spacing: 0.08em; color: #F8FAFC;
}}
"""


def html_option_a() -> str:
    """Option A: AC Milan hạ Sunderland 3-0, chung kết U17 World Cup & CAHN thoát thua phút bù."""
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>{BASE_CSS}
    .bg-hero {{
      position: absolute; left: 0; top: 0; width: 1230px; height: 1080px;
      object-fit: cover; object-position: 42% 18%;
      filter: contrast(1.08) brightness(0.95);
      -webkit-mask-image: linear-gradient(90deg, black 0%, black 66%, rgba(0,0,0,0.42) 86%, transparent 100%);
      mask-image: linear-gradient(90deg, black 0%, black 66%, rgba(0,0,0,0.42) 86%, transparent 100%);
    }}
    .scrim {{
      position: absolute; inset: 0;
      background:
        linear-gradient(180deg, rgba(6,9,17,0.84) 0%, rgba(6,9,17,0.12) 28%, rgba(6,9,17,0.34) 56%, rgba(6,9,17,0.97) 100%),
        linear-gradient(90deg, rgba(6,9,17,0.28) 0%, rgba(6,9,17,0.14) 48%, rgba(6,9,17,0.96) 64%, #060911 100%);
    }}
    .top-bar {{
      position: absolute; top: 38px; left: 50px; right: 50px;
      display: flex; align-items: center; justify-content: space-between; z-index: 20;
    }}
    .top-left {{ display: flex; align-items: center; gap: 16px; }}
    .uel-pill {{
      padding: 10px 20px; border-radius: 10px;
      background: linear-gradient(90deg, #0284C7, #00E5FF); color: #050811;
      font-family: 'JetMono', monospace; font-size: 19px; font-weight: 900;
      letter-spacing: 0.05em; box-shadow: 0 8px 24px rgba(0,229,255,0.4);
    }}
    .date-tag {{
      padding: 10px 20px; border-radius: 10px;
      background: rgba(6,9,17,0.88); border: 1.5px solid #00E5FF;
      color: #00E5FF; font-family: 'JetMono', monospace; font-size: 20px; font-weight: 800;
    }}
    .score-hud {{
      position: absolute; left: 50px; top: 138px; z-index: 20;
      display: inline-flex; align-items: center; gap: 20px;
      padding: 14px 26px; border-radius: 16px;
      background: rgba(7,11,20,0.92); border: 2px solid rgba(0,229,255,0.68);
      box-shadow: 0 16px 36px rgba(0,0,0,0.72);
    }}
    .team-lbl {{
      font-family: 'BarlowCond', sans-serif; font-size: 38px; font-weight: 800;
      letter-spacing: 0.04em; color: #FFFFFF;
    }}
    .team-lbl.sun {{ color: #FCA5A5; }}
    .score-num {{
      padding: 4px 20px; border-radius: 10px;
      background: linear-gradient(135deg, #00E5FF, #0284C7);
      font-family: 'AntonLocal', sans-serif; font-size: 50px; line-height: 1; color: #050811;
    }}
    .record-badge {{
      position: absolute; left: 50px; top: 236px; z-index: 20;
      padding: 8px 18px; border-radius: 10px;
      background: rgba(250,204,21,0.16); border: 1.5px solid rgba(250,204,21,0.75);
      font-family: 'JetMono', monospace; font-size: 18px; font-weight: 900; color: #FACC15;
    }}
    .left-copy {{
      position: absolute; left: 50px; bottom: 44px; width: 1060px; z-index: 20;
    }}
    .kicker {{
      display: inline-block; padding: 8px 18px; border-radius: 8px; margin-bottom: 14px;
      background: rgba(0,229,255,0.16); border-left: 6px solid #00E5FF;
      font-family: 'BarlowCond', sans-serif; font-size: 31px; font-weight: 800;
      color: #38BDF8; text-transform: uppercase; letter-spacing: 0.04em;
    }}
    .hero-h {{
      font-family: 'AntonLocal', sans-serif; font-size: 108px; line-height: 0.96;
      color: #FFFFFF; text-transform: uppercase; text-shadow: 0 10px 30px rgba(0,0,0,0.95);
    }}
    .hero-h .c {{ color: #00E5FF; }}
    .hero-h .y {{ color: #FACC15; }}
    .hero-sub {{
      margin-top: 14px; font-size: 25px; font-weight: 700; color: #E2E8F0;
      text-shadow: 0 4px 12px rgba(0,0,0,0.9);
    }}
    .right-col {{
      position: absolute; right: 50px; top: 132px; bottom: 44px; width: 710px;
      display: flex; flex-direction: column; gap: 22px; z-index: 20;
    }}
    .rcard {{
      position: relative; flex: 1; border-radius: 22px; overflow: hidden;
      background: #0F172A; box-shadow: 0 24px 54px rgba(0,0,0,0.82);
    }}
    .rcard.cyan {{ border: 3px solid rgba(0,229,255,0.88); }}
    .rcard.gold {{ border: 3px solid rgba(250,204,21,0.9); }}
    .rcard img {{
      width: 100%; height: 100%; object-fit: cover; filter: contrast(1.06) brightness(0.92);
    }}
    .rcard .grad {{
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(6,9,17,0.18) 0%, rgba(6,9,17,0.44) 48%, rgba(6,9,17,0.97) 100%);
    }}
    .rtop {{
      position: absolute; top: 18px; left: 20px; right: 20px;
      display: flex; justify-content: space-between; align-items: center;
    }}
    .rpill {{
      padding: 8px 16px; border-radius: 9px;
      font-family: 'JetMono', monospace; font-size: 18px; font-weight: 800; color: #050811;
    }}
    .rpill.cyan {{ background: #00E5FF; }}
    .rpill.gold {{ background: #FACC15; }}
    .rkpi {{
      padding: 8px 16px; border-radius: 9px;
      background: rgba(6,9,17,0.92); border: 1.5px solid rgba(255,255,255,0.28);
      font-family: 'JetMono', monospace; font-size: 19px; font-weight: 900; color: #FACC15;
    }}
    .rbot {{ position: absolute; left: 24px; right: 24px; bottom: 20px; }}
    .rh {{
      font-family: 'AntonLocal', sans-serif; font-size: 52px; line-height: 0.98;
      color: #FFFFFF; text-transform: uppercase; text-shadow: 0 4px 16px rgba(0,0,0,0.95);
    }}
    .rh .c {{ color: #00E5FF; }}
    .rh .y {{ color: #FACC15; }}
    .rs {{ margin-top: 6px; font-size: 21px; font-weight: 700; color: #CBD5E1; }}
    </style></head><body><div class="canvas">
      <img class="bg-hero" src="{img_url('Tin_01_1.jpg')}" alt="">
      <div class="scrim"></div>
      <div class="top-bar">
        <div class="top-left">
          <div class="dd-brand"><img src="{logo_url()}" alt=""><span>ĐIỂM ĐỌC THỂ THAO</span></div>
          <div class="uel-pill">EUROPA LEAGUE • SAN SIRO</div>
        </div>
        <div class="date-tag">BẢN TIN 11/12</div>
      </div>
      <div class="score-hud">
        <div class="team-lbl">AC MILAN</div>
        <div class="score-num">3 - 0</div>
        <div class="team-lbl sun">SUNDERLAND</div>
      </div>
      <div class="record-badge">★ AMORIM ĐỊNH ĐOẠT NGAY HIỆP MỘT • CĐV ANH ĐỔ BỘ SAU 23 NĂM</div>
      <div class="left-copy">
        <div class="kicker">RAMOS • JASHARI • CAMARDA CÙNG LẬP CÔNG</div>
        <div class="hero-h">AC MILAN <span class="c">HẠ GỤC</span><br>SUNDERLAND <span class="y">3-0</span></div>
        <div class="hero-sub">Thầy trò Ruben Amorim dập tắt ngày hội lịch sử của hàng chục nghìn CĐV Anh tại Milan</div>
      </div>
      <div class="right-col">
        <div class="rcard cyan">
          <img src="{img_url('Tin_06_1.jpg')}" style="object-position: center 22%;" alt="">
          <div class="grad"></div>
          <div class="rtop">
            <div class="rpill cyan">CHUNG KẾT U17 WORLD CUP</div>
            <div class="rkpi">ITALY 3-0 • ESP 4-2 PEN</div>
          </div>
          <div class="rbot">
            <div class="rh">ITALY <span class="c">ĐẤU</span> TÂY BAN NHA</div>
            <div class="rs">Italy đè bẹp Pháp 3-0; Tây Ban Nha thắng luân lưu Senegal hẹn tranh cúp 13/12</div>
          </div>
        </div>
        <div class="rcard gold">
          <img src="{img_url('Tin_17_1.jpg')}" style="object-position: center 20%;" alt="">
          <div class="grad"></div>
          <div class="rtop">
            <div class="rpill gold">SHOPEE CUP • HÀNG ĐẪY</div>
            <div class="rkpi">PHÚT 90+1 • 35 CÚ SÚT</div>
          </div>
          <div class="rbot">
            <div class="rh">CAHN <span class="y">THOÁT THUA</span> PHÚT BÙ</div>
            <div class="rs">Bùi Hoàng Việt Anh gỡ hòa 1-1 trước Svay Rieng dù chơi hơn người từ phút 19</div>
          </div>
        </div>
      </div>
    </div></body></html>"""


def html_option_b() -> str:
    """Option B: Man Utd sắp sang Việt Nam đấu PSG? Fury từ chối bắt tay Joshua & Sindarov vô địch."""
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>{BASE_CSS}
    .canvas {{
      background: radial-gradient(circle at 20% 25%, rgba(239,68,68,0.18), transparent 48%),
                  radial-gradient(circle at 80% 82%, rgba(0,229,255,0.16), transparent 46%), #050811;
    }}
    .top-hdr {{
      position: absolute; top: 34px; left: 46px; right: 46px; z-index: 30;
      display: flex; align-items: center; justify-content: space-between;
    }}
    .hdr-center {{
      padding: 9px 26px; border-radius: 999px;
      background: rgba(10,16,30,0.92); border: 1.5px solid rgba(250,204,21,0.65);
      font-family: 'BarlowCond', sans-serif; font-size: 30px; font-weight: 800;
      letter-spacing: 0.08em; color: #FACC15; text-transform: uppercase;
    }}
    .hdr-date {{
      padding: 10px 22px; border-radius: 10px;
      background: #0284C7; color: #FFFFFF;
      font-family: 'JetMono', monospace; font-size: 20px; font-weight: 800;
    }}
    .grid-b {{
      position: absolute; top: 112px; left: 46px; right: 46px; bottom: 42px;
      display: grid; grid-template-columns: 1.24fr 1fr; grid-template-rows: 1fr 1fr; gap: 22px;
    }}
    .hero-mu {{
      grid-row: 1 / 3; position: relative; border-radius: 24px; overflow: hidden;
      border: 3px solid rgba(250,204,21,0.9); background: #0F172A;
      box-shadow: 0 24px 56px rgba(0,0,0,0.85);
    }}
    .mu-split {{
      position: absolute; inset: 0; display: grid; grid-template-columns: 1fr 1fr;
    }}
    .mu-split img {{
      width: 100%; height: 100%; object-fit: cover; filter: contrast(1.06) brightness(0.92);
    }}
    .mu-divider {{
      position: absolute; top: 0; bottom: 0; left: 50%; width: 4px; transform: translateX(-50%);
      background: linear-gradient(180deg, #FACC15, #00E5FF); box-shadow: 0 0 20px rgba(250,204,21,0.8);
    }}
    .mu-vs {{
      position: absolute; top: 34%; left: 50%; transform: translate(-50%, -50%);
      width: 88px; height: 88px; border-radius: 50%;
      background: #060911; border: 3px solid #FACC15;
      display: flex; align-items: center; justify-content: center;
      font-family: 'AntonLocal', sans-serif; font-size: 40px; color: #FACC15;
      box-shadow: 0 12px 30px rgba(0,0,0,0.85);
    }}
    .hero-mu .shade {{
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(6,9,17,0.34) 0%, rgba(6,9,17,0.22) 40%, rgba(6,9,17,0.98) 100%);
    }}
    .box {{
      position: relative; border-radius: 24px; overflow: hidden;
      background: #0F172A; box-shadow: 0 24px 52px rgba(0,0,0,0.85);
    }}
    .box.fury {{ border: 3px solid rgba(239,68,68,0.88); }}
    .box.chess {{ border: 3px solid rgba(0,229,255,0.88); }}
    .box img {{
      width: 100%; height: 100%; object-fit: cover; filter: contrast(1.06) brightness(0.92);
    }}
    .box .shade {{
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(6,9,17,0.16) 0%, rgba(6,9,17,0.42) 48%, rgba(6,9,17,0.98) 100%);
    }}
    .box-top {{
      position: absolute; top: 20px; left: 22px; right: 22px;
      display: flex; justify-content: space-between; align-items: center; z-index: 10;
    }}
    .bpill {{
      padding: 8px 16px; border-radius: 10px;
      font-family: 'JetMono', monospace; font-size: 18px; font-weight: 900; color: #050811;
    }}
    .bpill.y {{ background: #FACC15; }}
    .bpill.r {{ background: #EF4444; color: #FFFFFF; }}
    .bpill.c {{ background: #00E5FF; }}
    .bkpi {{
      padding: 8px 16px; border-radius: 10px;
      background: rgba(6,9,17,0.92); border: 1.5px solid rgba(255,255,255,0.28);
      font-family: 'JetMono', monospace; font-size: 18px; font-weight: 800; color: #FFFFFF;
    }}
    .box-bot {{
      position: absolute; left: 26px; right: 26px; bottom: 24px; z-index: 10;
    }}
    .vn-badge {{
      display: inline-block; padding: 7px 18px; border-radius: 10px; margin-bottom: 12px;
      background: rgba(239,68,68,0.22); border: 2px solid #EF4444;
      font-family: 'BarlowCond', sans-serif; font-size: 32px; font-weight: 800; color: #FCA5A5;
      letter-spacing: 0.04em;
    }}
    .bh {{
      font-family: 'AntonLocal', sans-serif; font-size: 52px; line-height: 0.98;
      color: #FFFFFF; text-transform: uppercase; text-shadow: 0 6px 18px rgba(0,0,0,0.95);
    }}
    .bh.big {{ font-size: 84px; line-height: 0.96; }}
    .bh .c {{ color: #00E5FF; }}
    .bh .r {{ color: #F87171; }}
    .bh .y {{ color: #FACC15; }}
    .bs {{
      margin-top: 8px; font-size: 22px; font-weight: 700; color: #CBD5E1; line-height: 1.32;
    }}
    </style></head><body><div class="canvas">
      <div class="top-hdr">
        <div class="dd-brand"><img src="{logo_url()}" alt=""><span>ĐIỂM ĐỌC THỂ THAO</span></div>
        <div class="hdr-center">DU ĐẤU VIỆT NAM • QUYỀN ANH • VUA CỜ THỨ 19</div>
        <div class="hdr-date">TIN 11/12</div>
      </div>
      <div class="grid-b">
        <div class="hero-mu">
          <div class="mu-split">
            <img src="{img_url('Tin_18_1.jpg')}" style="object-position: 72% 18%;" alt="">
            <img src="{img_url('Tin_18_3.jpg')}" style="object-position: 50% 18%;" alt="">
          </div>
          <div class="mu-divider"></div>
          <div class="shade"></div>
          <div class="mu-vs">VS</div>
          <div class="box-top">
            <div class="bpill y">THE ATHLETIC TIẾT LỘ</div>
            <div class="bkpi">HÀ NỘI • HÈ 2027</div>
          </div>
          <div class="box-bot">
            <div class="vn-badge">SIÊU SÂN VẬN ĐỘNG MỚI TẠI HÀ NỘI</div>
            <div class="bh big">MAN UTD <span class="y">ĐẤU PSG</span><br>TẠI <span class="c">VIỆT NAM?</span></div>
            <div class="bs">Quỷ đỏ đạt thỏa thuận sơ bộ du đấu tiền mùa giải hè 2027 với tâm điểm gặp PSG</div>
          </div>
        </div>
        <div class="box fury">
          <img src="{img_url('Tin_12_1.jpg')}" style="object-position: 50% 18%;" alt="">
          <div class="shade"></div>
          <div class="box-top">
            <div class="bpill r">LỄ CÂN NẶNG CARDIFF</div>
            <div class="bkpi">122 KG vs 114 KG</div>
          </div>
          <div class="box-bot">
            <div class="bh">FURY <span class="r">TỪ CHỐI</span> BẮT TAY JOSHUA</div>
            <div class="bs">Nặng hơn đối thủ 8 kg, Fury gạt tay Joshua và hẹn hạ knock-out đêm 11/12</div>
          </div>
        </div>
        <div class="box chess">
          <img src="{img_url('Tin_11_1.jpg')}" style="object-position: 50% 18%;" alt="">
          <div class="shade"></div>
          <div class="box-top">
            <div class="bpill c">CHUNG KẾT CỜ VUA THẾ GIỚI</div>
            <div class="bkpi">TỶ SỐ 7,5 - 5,5</div>
          </div>
          <div class="box-bot">
            <div class="bh">SINDAROV <span class="c">VUA CỜ</span> TUỔI 21</div>
            <div class="bs">Kỳ thủ Uzbekistan hòa Gukesh ở ván 13 để trở thành Vua cờ thứ 19 lịch sử</div>
          </div>
        </div>
      </div>
    </div></body></html>"""


def html_option_c() -> str:
    """Option C: Địa chấn Europa League, Juventus lên đỉnh & Quyết Chiến suýt hạ số 1 thế giới."""
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>{BASE_CSS}
    .canvas {{
      background: radial-gradient(circle at 50% 14%, rgba(0,229,255,0.20), transparent 52%), #050811;
    }}
    .banner-top {{
      position: absolute; top: 34px; left: 48px; right: 48px; z-index: 30;
      display: flex; align-items: center; justify-content: space-between;
    }}
    .alert-pill {{
      padding: 10px 26px; border-radius: 12px;
      background: linear-gradient(90deg, #0284C7, #00E5FF);
      font-family: 'BarlowCond', sans-serif; font-size: 32px; font-weight: 800;
      letter-spacing: 0.06em; color: #050811; text-transform: uppercase;
      box-shadow: 0 10px 26px rgba(0,229,255,0.38);
    }}
    .date-pill {{
      padding: 10px 22px; border-radius: 10px;
      background: rgba(8,12,22,0.92); border: 1.5px solid #00E5FF;
      font-family: 'JetMono', monospace; font-size: 20px; font-weight: 800; color: #00E5FF;
    }}
    .trio-wrap {{
      position: absolute; top: 112px; left: 48px; right: 48px; bottom: 42px;
      display: grid; grid-template-columns: 1fr 1.24fr 1fr; gap: 22px;
    }}
    .card {{
      position: relative; border-radius: 24px; overflow: hidden;
      background: #0F172A; box-shadow: 0 26px 56px rgba(0,0,0,0.85);
    }}
    .card.left {{ border: 3px solid rgba(239,68,68,0.88); }}
    .card.center {{ border: 4px solid #00E5FF; box-shadow: 0 0 42px rgba(0,229,255,0.28); }}
    .card.right {{ border: 3px solid rgba(250,204,21,0.88); }}
    .card img {{
      width: 100%; height: 100%; object-fit: cover; filter: contrast(1.08) brightness(0.92);
    }}
    .card .shade {{
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(5,8,17,0.22) 0%, rgba(5,8,17,0.40) 48%, rgba(5,8,17,0.98) 100%);
    }}
    .card-top {{
      position: absolute; top: 20px; left: 20px; right: 20px;
      display: flex; justify-content: space-between; align-items: center;
    }}
    .pill {{
      padding: 8px 14px; border-radius: 9px;
      font-family: 'JetMono', monospace; font-size: 16px; font-weight: 900; color: #050811;
    }}
    .pill.c {{ background: #00E5FF; }}
    .pill.r {{ background: #EF4444; color: #FFFFFF; }}
    .pill.y {{ background: #FACC15; }}
    .stat {{
      padding: 8px 14px; border-radius: 9px;
      background: rgba(5,8,17,0.92); border: 1.5px solid rgba(255,255,255,0.26);
      font-family: 'JetMono', monospace; font-size: 16px; font-weight: 800; color: #FFFFFF;
    }}
    .card-bot {{
      position: absolute; left: 24px; right: 24px; bottom: 26px;
    }}
    .center-score {{
      display: inline-block; padding: 8px 20px; border-radius: 12px; margin-bottom: 12px;
      background: linear-gradient(135deg, #00E5FF, #0284C7);
      font-family: 'AntonLocal', sans-serif; font-size: 62px; line-height: 1; color: #050811;
    }}
    .side-score {{
      display: inline-block; padding: 6px 16px; border-radius: 10px; margin-bottom: 10px;
      background: rgba(239,68,68,0.2); border: 1.5px solid #EF4444;
      font-family: 'AntonLocal', sans-serif; font-size: 46px; line-height: 1; color: #F87171;
    }}
    .side-score.gold {{
      background: rgba(250,204,21,0.18); border-color: #FACC15; color: #FACC15;
    }}
    .ctitle {{
      font-family: 'AntonLocal', sans-serif; font-size: 54px; line-height: 0.98;
      color: #FFFFFF; text-transform: uppercase; text-shadow: 0 6px 18px rgba(0,0,0,0.95);
    }}
    .ctitle.big {{ font-size: 66px; }}
    .ctitle .c {{ color: #00E5FF; }}
    .ctitle .r {{ color: #F87171; }}
    .ctitle .y {{ color: #FACC15; }}
    .csub {{
      margin-top: 8px; font-size: 20px; font-weight: 700; color: #CBD5E1; line-height: 1.32;
    }}
    </style></head><body><div class="canvas">
      <div class="banner-top">
        <div class="dd-brand"><img src="{logo_url()}" alt=""><span>ĐIỂM ĐỌC THỂ THAO</span></div>
        <div class="alert-pill">ĐỊA CHẤN EUROPA LEAGUE &amp; WORLD CUP BILLIARDS</div>
        <div class="date-pill">BẢN TIN 11/12</div>
      </div>
      <div class="trio-wrap">
        <div class="card left">
          <img src="{img_url('Tin_02_5.jpg')}" style="object-position: 38% 18%;" alt="">
          <div class="shade"></div>
          <div class="card-top">
            <div class="pill r">ĐỊA CHẤN C2</div>
            <div class="stat">ĐỨT MẠCH TOÀN THẮNG</div>
          </div>
          <div class="card-bot">
            <div class="side-score">BOU 2 - 3 PLZ</div>
            <div class="ctitle">BOURNEMOUTH<br><span class="r">NGÃ NGỰA</span></div>
            <div class="csub">Thất bại sân nhà trước Viktoria Plzeň; Ajax cũng thua sốc 0-2</div>
          </div>
        </div>
        <div class="card center">
          <img src="{img_url('Tin_03_1.jpg')}" style="object-position: 50% 18%;" alt="">
          <div class="shade"></div>
          <div class="card-top">
            <div class="pill c">NGÔI ĐẦU EUROPA</div>
            <div class="stat">16 ĐIỂM • TOP 1 BXH</div>
          </div>
          <div class="card-bot">
            <div class="center-score">JUVENTUS 5 - 1</div>
            <div class="ctitle big">JUVENTUS <span class="c">LÊN ĐỈNH</span><br>CHÂU ÂU</div>
            <div class="csub">Hủy diệt Hapoel Beer-Sheva để vượt Leverkusen, Benfica (15 điểm)</div>
          </div>
        </div>
        <div class="card right">
          <img src="{img_url('Tin_19_1.jpg')}" style="object-position: 32% 20%;" alt="">
          <div class="shade"></div>
          <div class="card-top">
            <div class="pill y">HURGHADA • AI CẬP</div>
            <div class="stat">VÀO VÒNG 1/8</div>
          </div>
          <div class="card-bot">
            <div class="side-score gold">39 - 40</div>
            <div class="ctitle">QUYẾT CHIẾN<br><span class="y">SUÝT HẠ SỐ 1</span></div>
            <div class="csub">Dẫn 39-30 rồi thua ngược Cho Myung-woo nhưng vẫn cùng Thanh Lực đi tiếp</div>
          </div>
        </div>
      </div>
    </div></body></html>"""


SPECS = [
    ("Option A | AC Milan hạ Sunderland 3-0, chung kết U17 World Cup & CAHN thoát thua phút bù", "thumbnail_A.jpg", html_option_a),
    ("Option B | Man Utd sắp sang Việt Nam đấu PSG? Fury từ chối bắt tay Joshua & Sindarov vô địch", "thumbnail_B.jpg", html_option_b),
    ("Option C | Địa chấn Europa League, Juventus lên đỉnh & Quyết Chiến suýt hạ số 1 thế giới", "thumbnail_C.jpg", html_option_c),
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

    preview_p = QA_DIR / "thumbnails_preview_11_12.jpg"
    sheet.save(preview_p, quality=90)
    print(f"[QA] Đã xuất bảng so sánh 3 ảnh: {preview_p}")


if __name__ == "__main__":
    main()
