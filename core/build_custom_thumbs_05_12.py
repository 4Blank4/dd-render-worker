#!/usr/bin/env python3
"""
Tạo bộ 3 ảnh Thumbnail 16:9 thiết kế HTML/CSS riêng biệt cho Bản tin Ngày 05.12.2026,
bám sát 1-1 theo 3 Option tiêu đề trong outputs/05.12.2026/mota.txt:
  - thumbnail_A.jpg (+ thumbnail.jpg): Man City nguy cơ bị trừ 60 điểm, cha con Ronaldo cùng nổ súng, tin mới thầy Kim
  - thumbnail_B.jpg: Rò rỉ án trừ 60 điểm Man City, U17 Nhật Bản gây sốc và Ronaldo chạm mốc 988 bàn
  - thumbnail_C.jpg: Beckham được tiến cử mua Man Utd, Roma đứt mạch bất bại và Nam Định bị cầm hòa
"""
import sys

sys.dont_write_bytecode = True

import os
import shutil
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "core/diemdoc"))

import paths  # noqa: E402

DAY_DIR = ROOT / "outputs/05.12.2026"
IMG_DIR = DAY_DIR / "images"
QA_DIR = DAY_DIR / "qa"
CACHE_DIR = Path(os.path.expanduser("~/Library/Caches/DiemDoc/custom_thumbs_05_12"))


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
  background: rgba(8, 12, 22, 0.88);
  border: 1px solid rgba(255, 255, 255, 0.20);
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.45);
}}
.dd-brand img {{ width: 34px; height: 34px; border-radius: 50%; object-fit: cover; }}
.dd-brand span {{
  font-family: 'JetMono', monospace; font-size: 19px; font-weight: 800;
  letter-spacing: 0.08em; color: #F8FAFC;
}}
"""


def html_option_a() -> str:
    """Option A: Man City nguy cơ trừ 60 điểm + Cha con Ronaldo cùng nổ súng + Tin mới thầy Kim."""
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>{BASE_CSS}
    .hero-bg {{
      position: absolute; right: -10px; top: 0; width: 1260px; height: 1080px;
      object-fit: cover; object-position: 54% 18%;
      filter: contrast(1.08) saturate(1.06) brightness(0.95);
      -webkit-mask-image: linear-gradient(90deg, transparent 0%, rgba(0,0,0,0.45) 18%, black 44%, black 100%);
      mask-image: linear-gradient(90deg, transparent 0%, rgba(0,0,0,0.45) 18%, black 44%, black 100%);
    }}
    .scrim {{
      position: absolute; inset: 0;
      background:
        linear-gradient(90deg, #07090F 0%, rgba(7,9,15,0.94) 39%, rgba(7,9,15,0.42) 62%, rgba(7,9,15,0.06) 100%),
        linear-gradient(180deg, rgba(7,9,15,0.40) 0%, transparent 25%, transparent 66%, rgba(7,9,15,0.95) 100%);
    }}
    .red-glow {{
      position: absolute; left: -140px; top: -80px; width: 900px; height: 760px;
      background: radial-gradient(circle, rgba(220,38,38,0.30) 0%, transparent 65%);
      pointer-events: none;
    }}
    .topbar {{
      position: absolute; top: 44px; left: 64px; right: 64px;
      display: flex; align-items: center; justify-content: space-between; z-index: 10;
    }}
    .top-left {{ display: flex; align-items: center; gap: 16px; }}
    .alert-pill {{
      padding: 11px 22px; border-radius: 10px;
      background: #DC2626; color: #FFFFFF;
      font-family: 'JetMono', monospace; font-size: 20px; font-weight: 800;
      letter-spacing: 0.08em; box-shadow: 0 10px 28px rgba(220,38,38,0.48);
    }}
    .left-col {{
      position: absolute; left: 64px; top: 144px; width: 920px; z-index: 10;
    }}
    .hero-stat-row {{
      display: flex; align-items: baseline; gap: 22px; margin-bottom: 4px;
    }}
    .giant-num {{
      font-family: 'AntonLocal', sans-serif; font-size: 184px; line-height: 0.88;
      color: #EF4444; letter-spacing: -0.01em;
      text-shadow: 0 12px 42px rgba(239,68,68,0.42), 0 6px 24px rgba(0,0,0,0.9);
    }}
    .stat-side {{ display: flex; flex-direction: column; gap: 6px; }}
    .stat-kicker {{
      font-family: 'BarlowCond', sans-serif; font-size: 40px; font-weight: 800;
      color: #FCD34D; letter-spacing: 0.05em; text-transform: uppercase;
    }}
    .stat-sub {{
      font-family: 'BeVietnam', sans-serif; font-size: 24px; font-weight: 700;
      color: #CBD5E1;
    }}
    .hero-headline {{
      font-family: 'AntonLocal', sans-serif; font-size: 118px; line-height: 0.96;
      color: #FFFFFF; text-transform: uppercase; margin-top: 8px;
      text-shadow: 0 10px 30px rgba(0,0,0,0.9);
    }}
    .opta-card {{
      margin-top: 22px; width: 790px; padding: 18px 24px; border-radius: 16px;
      background: rgba(15, 23, 42, 0.86);
      border: 1px solid rgba(239, 68, 68, 0.45);
      box-shadow: 0 16px 36px rgba(0, 0, 0, 0.55);
    }}
    .opta-top {{
      display: flex; justify-content: space-between; align-items: center;
      font-family: 'JetMono', monospace; font-size: 18px; font-weight: 800;
      color: #FCA5A5; margin-bottom: 10px;
    }}
    .opta-track {{
      position: relative; width: 100%; height: 18px; border-radius: 999px;
      background: rgba(255, 255, 255, 0.12); overflow: hidden;
    }}
    .opta-fill {{
      width: 85%; height: 100%; border-radius: 999px;
      background: linear-gradient(90deg, #F59E0B, #EF4444);
      box-shadow: 0 0 18px rgba(239, 68, 68, 0.75);
    }}
    .sub-strip {{
      position: absolute; left: 64px; bottom: 46px; width: 1010px;
      display: grid; grid-template-columns: 1fr 1fr; gap: 22px; z-index: 12;
    }}
    .sub-card {{
      position: relative; height: 226px; border-radius: 18px; overflow: hidden;
      border: 2px solid rgba(255, 255, 255, 0.24);
      background: #0F172A;
      box-shadow: 0 18px 40px rgba(0, 0, 0, 0.65);
    }}
    .sub-card img {{
      width: 100%; height: 100%; object-fit: cover;
      filter: brightness(1.06) contrast(1.05);
    }}
    .sub-card .grad {{
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(6,9,17,0.08) 0%, rgba(6,9,17,0.38) 52%, rgba(6,9,17,0.95) 100%);
    }}
    .sub-tag {{
      position: absolute; top: 14px; left: 16px;
      padding: 6px 14px; border-radius: 8px;
      font-family: 'JetMono', monospace; font-size: 16px; font-weight: 800;
      letter-spacing: 0.05em; color: #FFFFFF;
    }}
    .sub-tag.gold {{ background: rgba(180, 83, 9, 0.94); border: 1px solid #FACC15; color: #FEF08A; }}
    .sub-tag.cyan {{ background: rgba(14, 116, 144, 0.92); border: 1px solid #38BDF8; }}
    .sub-title {{
      position: absolute; left: 18px; right: 18px; bottom: 16px;
      font-family: 'BarlowCond', sans-serif; font-size: 37px; font-weight: 800;
      line-height: 1.05; color: #FFFFFF; text-transform: uppercase;
      text-shadow: 0 4px 16px rgba(0,0,0,0.95);
    }}
    .sub-title .hl {{ color: #FACC15; }}
    .sub-title .cy {{ color: #38BDF8; }}
    </style></head><body><div class="canvas">
      <img class="hero-bg" src="{img_url('Tin_01_2.jpg')}" alt="">
      <div class="scrim"></div>
      <div class="red-glow"></div>
      <div class="topbar">
        <div class="top-left">
          <div class="dd-brand"><img src="{logo_url()}" alt=""><span>ĐIỂM ĐỌC • 05/12</span></div>
          <div class="alert-pill">RÒ RỈ ÁN PHẠT • 115 CÁO BUỘC NHA</div>
        </div>
      </div>
      <div class="left-col">
        <div class="hero-stat-row">
          <div class="giant-num">-60</div>
          <div class="stat-side">
            <div class="stat-kicker">ĐIỂM BỊ TRỪ?</div>
            <div class="stat-sub">MAN CITY • KỊCH BẢN LỊCH SỬ</div>
          </div>
        </div>
        <div class="hero-headline">MAN CITY NGUY CƠ?</div>
        <div class="opta-card">
          <div class="opta-top">
            <span>THE TIMES &amp; TALKSPORT TIẾT LỘ</span>
            <span>EVERTON: 10Đ • MAN CITY: 60Đ?</span>
          </div>
          <div class="opta-track"><div class="opta-fill"></div></div>
        </div>
      </div>
      <div class="sub-strip">
        <div class="sub-card">
          <img src="{img_url('Tin_03_1.jpg')}" style="object-position: center 18%;" alt="">
          <div class="grad"></div>
          <div class="sub-tag gold">988 BÀN + CÚ ĐÚP U17</div>
          <div class="sub-title">CHA CON RONALDO <span class="hl">NỔ SÚNG</span></div>
        </div>
        <div class="sub-card">
          <img src="{img_url('Tin_21_1.jpg')}" style="object-position: center 18%;" alt="">
          <div class="grad"></div>
          <div class="sub-tag cyan">TIN MỚI ĐT VIỆT NAM</div>
          <div class="sub-title">THẦY KIM <span class="cy">TÁCH U23?</span></div>
        </div>
      </div>
    </div></body></html>"""


def html_option_b() -> str:
    """Option B: Rò rỉ án trừ 60 điểm Man City, U17 Nhật Bản gây sốc và Ronaldo chạm mốc 988 bàn."""
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>{BASE_CSS}
    .etihad-bg {{
      position: absolute; inset: 0; width: 1920px; height: 1080px;
      object-fit: cover; object-position: center 35%;
      opacity: 0.22; filter: saturate(1.2) blur(2px);
    }}
    .hero-mc {{
      position: absolute; right: 0; top: 0; width: 1080px; height: 740px;
      object-fit: cover; object-position: 48% 15%;
      filter: contrast(1.06) brightness(0.95);
      -webkit-mask-image: linear-gradient(90deg, transparent 0%, rgba(0,0,0,0.6) 22%, black 52%);
      mask-image: linear-gradient(90deg, transparent 0%, rgba(0,0,0,0.6) 22%, black 52%);
    }}
    .scrim {{
      position: absolute; inset: 0;
      background:
        linear-gradient(90deg, #050A14 0%, rgba(5,10,20,0.92) 44%, rgba(5,10,20,0.34) 72%, rgba(5,10,20,0.14) 100%),
        linear-gradient(180deg, rgba(5,10,20,0.45) 0%, transparent 25%, rgba(5,10,20,0.96) 66%, #050A14 100%);
    }}
    .cyan-aura {{
      position: absolute; left: -120px; top: -80px; width: 920px; height: 680px;
      background: radial-gradient(circle, rgba(0,229,255,0.22) 0%, transparent 64%);
      pointer-events: none;
    }}
    .topbar {{
      position: absolute; top: 42px; left: 64px; right: 64px;
      display: flex; align-items: center; gap: 16px; z-index: 12;
    }}
    .cyan-pill {{
      padding: 10px 22px; border-radius: 10px;
      background: rgba(0, 229, 255, 0.16); border: 1.5px solid #00E5FF;
      color: #67E8F9; font-family: 'JetMono', monospace;
      font-size: 20px; font-weight: 800; letter-spacing: 0.08em;
    }}
    .hero-block {{
      position: absolute; left: 64px; top: 138px; width: 1040px; z-index: 12;
    }}
    .eyebrow {{
      font-family: 'BarlowCond', sans-serif; font-size: 42px; font-weight: 800;
      color: #00E5FF; letter-spacing: 0.04em; text-transform: uppercase;
      margin-bottom: 8px;
    }}
    .main-title {{
      font-family: 'AntonLocal', sans-serif; font-size: 138px; line-height: 0.94;
      color: #FFFFFF; text-transform: uppercase;
      text-shadow: 0 12px 34px rgba(0,0,0,0.9);
    }}
    .main-title .red {{ color: #EF4444; }}
    .rank-flow {{
      margin-top: 22px; display: inline-flex; align-items: center; gap: 20px;
      padding: 16px 26px; border-radius: 16px;
      background: rgba(11, 20, 38, 0.88);
      border: 1px solid rgba(0, 229, 255, 0.40);
      box-shadow: 0 14px 36px rgba(0, 0, 0, 0.55);
    }}
    .rf-box {{ display: flex; flex-direction: column; }}
    .rf-lbl {{ font-family: 'JetMono', monospace; font-size: 16px; color: #94A3B8; font-weight: 700; }}
    .rf-val {{ font-family: 'AntonLocal', sans-serif; font-size: 46px; line-height: 1.05; }}
    .rf-val.cyan {{ color: #00E5FF; }}
    .rf-val.red {{ color: #EF4444; }}
    .rf-arrow {{ font-family: 'AntonLocal', sans-serif; font-size: 42px; color: #FACC15; }}
    .bottom-duo {{
      position: absolute; left: 64px; right: 64px; bottom: 44px; height: 376px;
      display: grid; grid-template-columns: 1fr 1fr; gap: 28px; z-index: 14;
    }}
    .feat-card {{
      position: relative; border-radius: 22px; overflow: hidden;
      border: 2px solid rgba(255, 255, 255, 0.22);
      background: #0B1324;
      box-shadow: 0 22px 48px rgba(0, 0, 0, 0.68);
    }}
    .feat-card.cyan {{ border-color: rgba(0, 229, 255, 0.58); }}
    .feat-card.gold {{ border-color: rgba(250, 204, 21, 0.65); }}
    .feat-card img {{
      width: 100%; height: 100%; object-fit: cover;
      filter: brightness(1.08) contrast(1.06) saturate(1.08);
    }}
    .feat-card .shade {{
      position: absolute; inset: 0;
      background: linear-gradient(90deg, rgba(5,10,20,0.92) 0%, rgba(5,10,20,0.64) 48%, rgba(5,10,20,0.08) 84%, transparent 100%),
                  linear-gradient(180deg, rgba(5,10,20,0.08) 0%, rgba(5,10,20,0.68) 100%);
    }}
    .feat-content {{
      position: absolute; left: 32px; top: 30px; bottom: 28px; width: 520px;
      display: flex; flex-direction: column; justify-content: space-between; z-index: 2;
    }}
    .feat-kicker {{
      display: inline-block; align-self: flex-start;
      padding: 7px 16px; border-radius: 8px;
      font-family: 'JetMono', monospace; font-size: 17px; font-weight: 800;
      letter-spacing: 0.06em;
    }}
    .feat-kicker.c {{ background: #00E5FF; color: #050A14; }}
    .feat-kicker.g {{ background: #FACC15; color: #050A14; }}
    .feat-big {{
      font-family: 'AntonLocal', sans-serif; font-size: 86px; line-height: 0.94;
      color: #FFFFFF; text-transform: uppercase;
      text-shadow: 0 8px 26px rgba(0,0,0,0.9);
    }}
    .feat-big .c {{ color: #00E5FF; }}
    .feat-big .g {{ color: #FACC15; }}
    .feat-sub {{
      font-family: 'BeVietnam', sans-serif; font-size: 24px; font-weight: 700;
      color: #E2E8F0; text-shadow: 0 2px 10px rgba(0,0,0,0.95);
    }}
    </style></head><body><div class="canvas">
      <img class="etihad-bg" src="{img_url('Tin_01_4.jpg')}" alt="">
      <img class="hero-mc" src="{img_url('Tin_01_1.jpg')}" alt="">
      <div class="scrim"></div>
      <div class="cyan-aura"></div>
      <div class="topbar">
        <div class="dd-brand"><img src="{logo_url()}" alt=""><span>ĐIỂM ĐỌC • 05/12</span></div>
        <div class="cyan-pill">NGOẠI HẠNG ANH • U17 WORLD CUP • SAUDI PRO LEAGUE</div>
      </div>
      <div class="hero-block">
        <div class="eyebrow">RÒ RỈ KỊCH BẢN PHÁP LÝ MANCHESTER CITY</div>
        <div class="main-title">ÁN TRỪ <span class="red">60 ĐIỂM</span></div>
        <div class="rank-flow">
          <div class="rf-box">
            <span class="rf-lbl">HỒ SƠ TÀI CHÍNH</span>
            <span class="rf-val cyan">115 CÁO BUỘC</span>
          </div>
          <div class="rf-arrow">➔</div>
          <div class="rf-box">
            <span class="rf-lbl">MỨC PHẠT RÒ RỈ</span>
            <span class="rf-val red">-60 ĐIỂM NHA</span>
          </div>
        </div>
      </div>
      <div class="bottom-duo">
        <div class="feat-card cyan">
          <img src="{img_url('Tin_04_3.jpg')}" style="object-position: 64% 20%;" alt="">
          <div class="shade"></div>
          <div class="feat-content">
            <div class="feat-kicker c">U17 WORLD CUP 2026</div>
            <div class="feat-big">NHẬT BẢN <span class="c">2-1</span></div>
            <div class="feat-sub">Phục thù Colombia, đủ 8 đội vào tứ kết</div>
          </div>
        </div>
        <div class="feat-card gold">
          <img src="{img_url('Tin_03_2.jpg')}" style="object-position: 60% 20%;" alt="">
          <div class="shade"></div>
          <div class="feat-content">
            <div class="feat-kicker g">CỘT MỐC LỊCH SỬ</div>
            <div class="feat-big"><span class="g">988</span> BÀN</div>
            <div class="feat-sub">Ronaldo ghi bàn hạ Al Qadsiah 1-0</div>
          </div>
        </div>
      </div>
    </div></body></html>"""


def html_option_c() -> str:
    """Option C: Beckham được tiến cử mua Man Utd, Roma đứt mạch bất bại và Nam Định bị cầm hòa."""
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>{BASE_CSS}
    .grid-wrap {{
      position: relative; width: 1920px; height: 1080px;
      display: grid; grid-template-columns: 1180px 740px;
      background: #06080E;
    }}
    .left-stage {{
      position: relative; height: 1080px; overflow: hidden;
      border-right: 4px solid #00E5FF;
    }}
    .left-photo-top {{
      position: absolute; inset: 0; width: 100%; height: 100%;
      object-fit: cover; object-position: 45% 18%;
      filter: contrast(1.08) brightness(0.92);
    }}
    .left-inset {{
      position: absolute; right: 36px; top: 44px; width: 380px; height: 235px;
      border-radius: 16px; overflow: hidden;
      border: 2px solid rgba(250, 204, 21, 0.78);
      box-shadow: 0 18px 42px rgba(0, 0, 0, 0.75);
      z-index: 8;
    }}
    .left-inset img {{
      width: 100%; height: 100%; object-fit: cover; object-position: center 18%;
    }}
    .left-inset-badge {{
      position: absolute; left: 12px; bottom: 12px;
      padding: 5px 12px; border-radius: 6px;
      background: rgba(6, 8, 14, 0.90); border: 1px solid #FACC15;
      color: #FACC15; font-family: 'JetMono', monospace; font-size: 14px; font-weight: 800;
    }}
    .left-scrim {{
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(6,8,14,0.60) 0%, rgba(6,8,14,0.16) 36%, rgba(6,8,14,0.74) 64%, rgba(6,8,14,0.97) 100%);
    }}
    .left-top {{
      position: absolute; top: 44px; left: 56px; z-index: 10;
      display: flex; flex-direction: column; gap: 14px; align-items: flex-start;
    }}
    .cup-pill {{
      padding: 9px 20px; border-radius: 8px;
      background: #EF4444; color: #FFFFFF;
      font-family: 'JetMono', monospace; font-size: 19px; font-weight: 800;
      letter-spacing: 0.07em; box-shadow: 0 8px 24px rgba(239,68,68,0.45);
    }}
    .left-bot {{
      position: absolute; left: 56px; right: 56px; bottom: 48px; z-index: 10;
    }}
    .owner-tag {{
      display: inline-flex; align-items: center; gap: 16px;
      padding: 12px 24px; border-radius: 14px;
      background: rgba(10, 15, 28, 0.92);
      border: 2px solid rgba(250, 204, 21, 0.55);
      box-shadow: 0 16px 38px rgba(0, 0, 0, 0.7);
      margin-bottom: 16px;
      font-family: 'JetMono', monospace; font-size: 20px; font-weight: 800; color: #FDE047;
    }}
    .left-headline {{
      font-family: 'AntonLocal', sans-serif; font-size: 122px; line-height: 0.95;
      color: #FFFFFF; text-transform: uppercase;
      text-shadow: 0 12px 34px rgba(0,0,0,0.95);
    }}
    .left-headline .yel {{ color: #FACC15; }}
    .left-sub {{
      margin-top: 10px;
      font-family: 'BarlowCond', sans-serif; font-size: 36px; font-weight: 800;
      color: #38BDF8; letter-spacing: 0.04em; text-transform: uppercase;
    }}
    .right-col {{
      display: grid; grid-template-rows: 1fr 1fr; height: 1080px;
    }}
    .right-panel {{ position: relative; overflow: hidden; }}
    .right-panel.top {{ border-bottom: 4px solid #00E5FF; }}
    .right-panel img {{ width: 100%; height: 100%; object-fit: cover; }}
    .right-panel .shade {{
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(6,8,14,0.22) 0%, rgba(6,8,14,0.34) 45%, rgba(6,8,14,0.95) 100%);
    }}
    .rp-tag {{
      position: absolute; top: 28px; left: 34px;
      padding: 8px 18px; border-radius: 8px;
      font-family: 'JetMono', monospace; font-size: 18px; font-weight: 800;
      letter-spacing: 0.06em; color: #06080E;
    }}
    .rp-tag.gold {{ background: #FACC15; }}
    .rp-tag.cyan {{ background: #00E5FF; }}
    .rp-text {{
      position: absolute; left: 34px; right: 34px; bottom: 28px; z-index: 5;
    }}
    .rp-title {{
      font-family: 'AntonLocal', sans-serif; font-size: 62px; line-height: 1.0;
      color: #FFFFFF; text-transform: uppercase;
      text-shadow: 0 6px 22px rgba(0,0,0,0.95);
    }}
    .rp-title .g {{ color: #FACC15; }}
    .rp-title .c {{ color: #00E5FF; }}
    .rp-sub {{
      margin-top: 8px;
      font-family: 'BeVietnam', sans-serif; font-size: 24px; font-weight: 700;
      color: #E2E8F0;
    }}
    </style></head><body><div class="grid-wrap">
      <div class="left-stage">
        <img class="left-photo-top" src="{img_url('Tin_06_1.jpg')}" alt="">
        <div class="left-scrim"></div>
        <div class="left-top">
          <div class="dd-brand"><img src="{logo_url()}" alt=""><span>ĐIỂM ĐỌC • 05/12</span></div>
          <div class="cup-pill">OLD TRAFFORD • CHUYỂN GIAO QUYỀN LỰC?</div>
        </div>
        <div class="left-inset">
          <img src="{img_url('Tin_06_2.jpg')}" alt="">
          <div class="left-inset-badge">SHERINGHAM TIẾN CỬ</div>
        </div>
        <div class="left-bot">
          <div class="owner-tag">MUA LẠI TỪ GLAZER &amp; JIM RATCLIFFE</div>
          <div class="left-headline">BECKHAM <span class="yel">MUA MAN UTD?</span></div>
          <div class="left-sub">CỨU RỖI QUỶ ĐỎ GIỮA KHỦNG HOẢNG LỊCH SỬ</div>
        </div>
      </div>
      <div class="right-col">
        <div class="right-panel top">
          <img src="{img_url('Tin_07_1.jpg')}" style="object-position: center 22%;" alt="">
          <div class="shade"></div>
          <div class="rp-tag gold">SERIE A • BOLOGNA 1-0 ROMA</div>
          <div class="rp-text">
            <div class="rp-title">ROMA <span class="g">ĐỨT MẠCH</span></div>
            <div class="rp-sub">Thua trận đầu mùa, hỏng phạt đền phút 52</div>
          </div>
        </div>
        <div class="right-panel">
          <img src="{img_url('Tin_18_1.jpg')}" style="object-position: center 18%;" alt="">
          <div class="shade"></div>
          <div class="rp-tag cyan">V-LEAGUE • VÒNG 10</div>
          <div class="rp-text">
            <div class="rp-title">NAM ĐỊNH <span class="c">BỊ CẦM HÒA</span></div>
            <div class="rp-sub">Công an TP.HCM 1-1 Nam Định ngày đổi tướng</div>
          </div>
        </div>
      </div>
    </div></body></html>"""


SPECS = [
    ("Option A | Man City nguy cơ bị trừ 60 điểm, cha con Ronaldo cùng nổ súng, tin mới thầy Kim", "thumbnail_A.jpg", html_option_a),
    ("Option B | Rò rỉ án trừ 60 điểm Man City, U17 Nhật Bản gây sốc và Ronaldo chạm mốc 988 bàn", "thumbnail_B.jpg", html_option_b),
    ("Option C | Beckham được tiến cử mua Man Utd, Roma đứt mạch bất bại và Nam Định bị cầm hòa", "thumbnail_C.jpg", html_option_c),
]


def main() -> None:
    DAY_DIR.mkdir(parents=True, exist_ok=True)
    QA_DIR.mkdir(parents=True, exist_ok=True)
    CACHE_DIR.mkdir(parents=True, exist_ok=True)

    rendered = []
    js_errors = []

    import subprocess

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

    preview_p = QA_DIR / "thumbnails_preview_05_12.jpg"
    sheet.save(preview_p, quality=90)
    print(f"[QA] Đã xuất bảng so sánh 3 ảnh: {preview_p}")


if __name__ == "__main__":
    main()
