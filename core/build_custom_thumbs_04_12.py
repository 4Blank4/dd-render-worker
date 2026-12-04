#!/usr/bin/env python3
"""
Tạo bộ 3 ảnh Thumbnail 16:9 thiết kế HTML/CSS riêng biệt cho Bản tin Ngày 04.12.2026,
bám sát 1-1 theo 3 Option tiêu đề trong outputs/04.12.2026/mota.txt:
  - thumbnail_A.jpg (+ thumbnail.jpg): MU 39,4% xuống hạng, Yamal nghỉ hết năm & Frankfurt 5-2 Dortmund
  - thumbnail_B.jpg: Siêu máy tính Opta dự đoán MU thoát hiểm, 6 KLTG bơi lội & kỳ tích ĐNÁ
  - thumbnail_C.jpg: Dortmund thảm bại 2-5, Tottenham thoát thua phút 60 & bước ngoặt U17 World Cup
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

DAY_DIR = ROOT / "outputs/04.12.2026"
IMG_DIR = DAY_DIR / "images"
QA_DIR = DAY_DIR / "qa"
CACHE_DIR = Path(os.path.expanduser("~/Library/Caches/DiemDoc/custom_thumbs_04_12"))


def img_url(name: str) -> str:
    p = IMG_DIR / name
    assert p.exists(), f"Thiếu ảnh nguồn: {p}"
    return paths.file_url(str(p.resolve()))


def logo_url() -> str:
    p = ROOT / "assets/logo/diem-doc-logo-1.png"
    assert p.exists(), f"Thiếu logo: {p}"
    return paths.file_url(str(p.resolve()))


def font_css() -> str:
    f_root = ROOT / "assets/fonts"
    return f"""
    @font-face {{
      font-family: 'AntonLocal';
      src: url('{paths.file_url(str(f_root / "Anton/Anton-Regular.ttf"))}') format('truetype');
      font-weight: 400; font-style: normal;
    }}
    @font-face {{
      font-family: 'BarlowCond';
      src: url('{paths.file_url(str(f_root / "Barlow_Condensed/BarlowCondensed-Bold.ttf"))}') format('truetype');
      font-weight: 700; font-style: normal;
    }}
    @font-face {{
      font-family: 'BarlowCond';
      src: url('{paths.file_url(str(f_root / "Barlow_Condensed/BarlowCondensed-ExtraBold.ttf"))}') format('truetype');
      font-weight: 800; font-style: normal;
    }}
    @font-face {{
      font-family: 'BeVietnam';
      src: url('{paths.file_url(str(f_root / "Be_Vietnam_Pro/BeVietnamPro-SemiBold.ttf"))}') format('truetype');
      font-weight: 600; font-style: normal;
    }}
    @font-face {{
      font-family: 'BeVietnam';
      src: url('{paths.file_url(str(f_root / "Be_Vietnam_Pro/BeVietnamPro-Bold.ttf"))}') format('truetype');
      font-weight: 700; font-style: normal;
    }}
    @font-face {{
      font-family: 'JetMono';
      src: url('{paths.file_url(str(f_root / "JetBrains_Mono/JetBrainsMono-VariableFont_wght.ttf"))}') format('truetype');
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
  background: rgba(8, 12, 22, 0.86);
  border: 1px solid rgba(255, 255, 255, 0.18);
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.45);
}}
.dd-brand img {{ width: 34px; height: 34px; border-radius: 50%; object-fit: cover; }}
.dd-brand span {{
  font-family: 'JetMono', monospace; font-size: 19px; font-weight: 800;
  letter-spacing: 0.08em; color: #F8FAFC;
}}
"""


def html_option_a() -> str:
    """Option A: Dark Crimson Crisis — MU 39,4% xuống hạng + Yamal nghỉ hết năm + Frankfurt 5-2 Dortmund."""
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>{BASE_CSS}
    .hero-bg {{
      position: absolute; right: -20px; top: 0; width: 1220px; height: 1080px;
      object-fit: cover; object-position: 52% 20%;
      filter: contrast(1.08) saturate(1.06) brightness(0.95);
      -webkit-mask-image: linear-gradient(90deg, transparent 0%, rgba(0,0,0,0.45) 18%, black 44%, black 100%);
      mask-image: linear-gradient(90deg, transparent 0%, rgba(0,0,0,0.45) 18%, black 44%, black 100%);
    }}
    .scrim {{
      position: absolute; inset: 0;
      background:
        linear-gradient(90deg, #07090F 0%, rgba(7,9,15,0.92) 38%, rgba(7,9,15,0.42) 60%, rgba(7,9,15,0.06) 100%),
        linear-gradient(180deg, rgba(7,9,15,0.42) 0%, transparent 25%, transparent 66%, rgba(7,9,15,0.94) 100%);
    }}
    .red-glow {{
      position: absolute; left: -140px; top: -80px; width: 900px; height: 760px;
      background: radial-gradient(circle, rgba(220,38,38,0.28) 0%, transparent 65%);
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
      position: absolute; left: 64px; top: 146px; width: 880px; z-index: 10;
    }}
    .hero-stat-row {{
      display: flex; align-items: baseline; gap: 20px; margin-bottom: 4px;
    }}
    .giant-num {{
      font-family: 'AntonLocal', sans-serif; font-size: 186px; line-height: 0.88;
      color: #EF4444; letter-spacing: -0.01em;
      text-shadow: 0 12px 42px rgba(239,68,68,0.42), 0 6px 24px rgba(0,0,0,0.9);
    }}
    .stat-side {{
      display: flex; flex-direction: column; gap: 6px;
    }}
    .stat-kicker {{
      font-family: 'BarlowCond', sans-serif; font-size: 38px; font-weight: 800;
      color: #FCD34D; letter-spacing: 0.05em; text-transform: uppercase;
    }}
    .stat-sub {{
      font-family: 'BeVietnam', sans-serif; font-size: 24px; font-weight: 700;
      color: #CBD5E1;
    }}
    .hero-headline {{
      font-family: 'AntonLocal', sans-serif; font-size: 122px; line-height: 0.96;
      color: #FFFFFF; text-transform: uppercase; margin-top: 6px;
      text-shadow: 0 10px 30px rgba(0,0,0,0.9);
    }}
    .opta-card {{
      margin-top: 22px; width: 760px; padding: 18px 24px; border-radius: 16px;
      background: rgba(15, 23, 42, 0.84);
      border: 1px solid rgba(239, 68, 68, 0.42);
      box-shadow: 0 16px 36px rgba(0, 0, 0, 0.55);
    }}
    .opta-top {{
      display: flex; justify-content: space-between; align-items: center;
      font-family: 'JetMono', monospace; font-size: 18px; font-weight: 800;
      color: #FCA5A5; margin-bottom: 10px;
    }}
    .opta-track {{
      width: 100%; height: 18px; border-radius: 999px;
      background: rgba(255, 255, 255, 0.12); overflow: hidden;
    }}
    .opta-fill {{
      width: 39.42%; height: 100%; border-radius: 999px;
      background: linear-gradient(90deg, #F59E0B, #EF4444);
      box-shadow: 0 0 18px rgba(239, 68, 68, 0.75);
    }}
    .sub-strip {{
      position: absolute; left: 64px; bottom: 48px; width: 960px;
      display: grid; grid-template-columns: 1fr 1fr; gap: 22px; z-index: 12;
    }}
    .sub-card {{
      position: relative; height: 226px; border-radius: 18px; overflow: hidden;
      border: 2px solid rgba(255, 255, 255, 0.22);
      background: #0F172A;
      box-shadow: 0 18px 40px rgba(0, 0, 0, 0.65);
    }}
    .sub-card img {{
      width: 100%; height: 100%; object-fit: cover;
      filter: brightness(1.08) contrast(1.05);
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
    .sub-tag.blue {{ background: rgba(14, 116, 144, 0.92); border: 1px solid #38BDF8; }}
    .sub-tag.gold {{ background: rgba(180, 83, 9, 0.94); border: 1px solid #FACC15; color: #FEF08A; }}
    .sub-title {{
      position: absolute; left: 18px; right: 18px; bottom: 16px;
      font-family: 'BarlowCond', sans-serif; font-size: 38px; font-weight: 800;
      line-height: 1.05; color: #FFFFFF; text-transform: uppercase;
      text-shadow: 0 4px 16px rgba(0,0,0,0.95);
    }}
    .sub-title .hl {{ color: #FACC15; }}
    </style></head><body><div class="canvas">
      <img class="hero-bg" src="{img_url('Tin_03_2.jpg')}" alt="">
      <div class="scrim"></div>
      <div class="red-glow"></div>
      <div class="topbar">
        <div class="top-left">
          <div class="dd-brand"><img src="{logo_url()}" alt=""><span>ĐIỂM ĐỌC • 04/12</span></div>
          <div class="alert-pill">BÁO ĐỘNG ĐỎ • SIÊU MÁY TÍNH OPTA</div>
        </div>
      </div>
      <div class="left-col">
        <div class="hero-stat-row">
          <div class="giant-num">39,4%</div>
          <div class="stat-side">
            <div class="stat-kicker">NGUY CƠ RỚT HẠNG</div>
            <div class="stat-sub">MAN UTD • HẠNG 19 NHA</div>
          </div>
        </div>
        <div class="hero-headline">MU XUỐNG HẠNG?</div>
        <div class="opta-card">
          <div class="opta-top">
            <span>MÔ PHỎNG OPTA (10.000 LẦN)</span>
            <span>HẠNG 19 • 8 ĐIỂM • 39,42%</span>
          </div>
          <div class="opta-track"><div class="opta-fill"></div></div>
        </div>
      </div>
      <div class="sub-strip">
        <div class="sub-card">
          <img src="{img_url('Tin_04_2.jpg')}" style="object-position: center 22%;" alt="">
          <div class="grad"></div>
          <div class="sub-tag blue">BARCELONA • CHẤN THƯƠNG</div>
          <div class="sub-title">YAMAL <span class="hl">NGHỈ HẾT NĂM</span></div>
        </div>
        <div class="sub-card">
          <img src="{img_url('Tin_01_4.jpg')}" style="object-position: 38% 18%;" alt="">
          <div class="grad"></div>
          <div class="sub-tag gold">ĐỊA CHẤN CÚP ĐỨC</div>
          <div class="sub-title">FRANKFURT <span class="hl">5-2</span> DORTMUND</div>
        </div>
      </div>
    </div></body></html>"""


def html_option_b() -> str:
    """Option B: Electric Cyan Data-Spotlight — MU thoát hiểm hạng 17 + 6 KLTG bơi lội + Kỳ tích ĐNÁ."""
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>{BASE_CSS}
    .cube-bg {{
      position: absolute; inset: 0; width: 1920px; height: 1080px;
      object-fit: cover; object-position: center 45%;
      opacity: 0.20; filter: saturate(1.3) blur(2px);
    }}
    .hero-mu {{
      position: absolute; right: 0; top: 0; width: 1080px; height: 740px;
      object-fit: cover; object-position: 45% 18%;
      filter: contrast(1.06) brightness(0.95);
      -webkit-mask-image: linear-gradient(90deg, transparent 0%, rgba(0,0,0,0.6) 22%, black 52%),
                          linear-gradient(180deg, black 62%, transparent 100%);
      -webkit-mask-composite: source-in;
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
      background: radial-gradient(circle, rgba(0,229,255,0.20) 0%, transparent 64%);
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
      position: absolute; left: 64px; top: 138px; width: 1020px; z-index: 12;
    }}
    .eyebrow {{
      font-family: 'BarlowCond', sans-serif; font-size: 42px; font-weight: 800;
      color: #00E5FF; letter-spacing: 0.04em; text-transform: uppercase;
      margin-bottom: 8px;
    }}
    .main-title {{
      font-family: 'AntonLocal', sans-serif; font-size: 146px; line-height: 0.94;
      color: #FFFFFF; text-transform: uppercase;
      text-shadow: 0 12px 34px rgba(0,0,0,0.9);
    }}
    .main-title .gold {{ color: #FACC15; }}
    .rank-flow {{
      margin-top: 22px; display: inline-flex; align-items: center; gap: 20px;
      padding: 16px 26px; border-radius: 16px;
      background: rgba(11, 20, 38, 0.88);
      border: 1px solid rgba(0, 229, 255, 0.40);
      box-shadow: 0 14px 36px rgba(0, 0, 0, 0.55);
    }}
    .rf-box {{ display: flex; flex-direction: column; }}
    .rf-lbl {{ font-family: 'JetMono', monospace; font-size: 16px; color: #94A3B8; font-weight: 700; }}
    .rf-val {{ font-family: 'AntonLocal', sans-serif; font-size: 48px; line-height: 1.05; }}
    .rf-val.red {{ color: #EF4444; }}
    .rf-val.cyan {{ color: #00E5FF; }}
    .rf-arrow {{
      font-family: 'AntonLocal', sans-serif; font-size: 42px; color: #FACC15;
    }}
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
    .feat-card.cyan {{ border-color: rgba(0, 229, 255, 0.55); }}
    .feat-card.gold {{ border-color: rgba(250, 204, 21, 0.62); }}
    .feat-card img {{
      width: 100%; height: 100%; object-fit: cover;
      filter: brightness(1.08) contrast(1.06) saturate(1.08);
    }}
    .feat-card .shade {{
      position: absolute; inset: 0;
      background: linear-gradient(90deg, rgba(5,10,20,0.90) 0%, rgba(5,10,20,0.62) 45%, rgba(5,10,20,0.06) 82%, transparent 100%),
                  linear-gradient(180deg, rgba(5,10,20,0.08) 0%, rgba(5,10,20,0.68) 100%);
    }}
    .feat-content {{
      position: absolute; left: 32px; top: 30px; bottom: 28px; width: 490px;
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
      font-family: 'AntonLocal', sans-serif; font-size: 92px; line-height: 0.94;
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
      <img class="cube-bg" src="{img_url('Tin_12_1.jpg')}" alt="">
      <img class="hero-mu" src="{img_url('Tin_02_2.jpg')}" alt="">
      <div class="scrim"></div>
      <div class="cyan-aura"></div>
      <div class="topbar">
        <div class="dd-brand"><img src="{logo_url()}" alt=""><span>ĐIỂM ĐỌC • 04/12</span></div>
        <div class="cyan-pill">DỮ LIỆU OPTA • BƠI LỘI THẾ GIỚI • CÚP C2 CHÂU Á</div>
      </div>
      <div class="hero-block">
        <div class="eyebrow">SIÊU MÁY TÍNH DỰ ĐOÁN NGOẠI HẠNG ANH</div>
        <div class="main-title">MU <span class="gold">THOÁT HIỂM</span></div>
        <div class="rank-flow">
          <div class="rf-box">
            <span class="rf-lbl">HIỆN TẠI</span>
            <span class="rf-val red">HẠNG 19</span>
          </div>
          <div class="rf-arrow">➔</div>
          <div class="rf-box">
            <span class="rf-lbl">DỰ ĐOÁN CUỐI MÙA</span>
            <span class="rf-val cyan">TRỤ HẠNG #17</span>
          </div>
        </div>
      </div>
      <div class="bottom-duo">
        <div class="feat-card cyan">
          <img src="{img_url('Tin_12_4.jpg')}" style="object-position: 62% 18%;" alt="">
          <div class="shade"></div>
          <div class="feat-content">
            <div class="feat-kicker c">BƠI LỘI BẮC KINH</div>
            <div class="feat-big"><span class="c">+6 KLTG</span></div>
            <div class="feat-sub">Phá tổng cộng 19 kỷ lục thế giới</div>
          </div>
        </div>
        <div class="feat-card gold">
          <img src="{img_url('Tin_17_2.jpg')}" style="object-position: center 22%;" alt="">
          <div class="shade"></div>
          <div class="feat-content">
            <div class="feat-kicker g">LỊCH SỬ ĐÔNG NAM Á</div>
            <div class="feat-big"><span class="g">KỲ TÍCH ĐNÁ</span></div>
            <div class="feat-sub">Phnom Penh Crown vào 1/8 Cúp C2</div>
          </div>
        </div>
      </div>
    </div></body></html>"""


def html_option_c() -> str:
    """Option C: Matchday Broadcast Scoreboard — Dortmund thảm bại 2-5 + Tottenham 1-1 phút 60 + U17 WC."""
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
      object-fit: cover; object-position: 68% 18%;
      filter: contrast(1.08) brightness(0.92);
    }}
    .left-inset {{
      position: absolute; right: 36px; top: 44px; width: 410px; height: 245px;
      border-radius: 16px; overflow: hidden;
      border: 2px solid rgba(250, 204, 21, 0.72);
      box-shadow: 0 18px 42px rgba(0, 0, 0, 0.75);
      z-index: 8;
    }}
    .left-inset img {{
      width: 100%; height: 100%; object-fit: cover; object-position: center 20%;
    }}
    .left-inset-badge {{
      position: absolute; left: 12px; bottom: 12px;
      padding: 5px 12px; border-radius: 6px;
      background: rgba(6, 8, 14, 0.88); border: 1px solid #FACC15;
      color: #FACC15; font-family: 'JetMono', monospace; font-size: 14px; font-weight: 800;
    }}
    .left-scrim {{
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(6,8,14,0.62) 0%, rgba(6,8,14,0.16) 36%, rgba(6,8,14,0.72) 64%, rgba(6,8,14,0.97) 100%);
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
    .score-board {{
      display: inline-flex; align-items: center; gap: 20px;
      padding: 14px 28px; border-radius: 16px;
      background: rgba(10, 15, 28, 0.92);
      border: 2px solid rgba(255, 255, 255, 0.22);
      box-shadow: 0 16px 38px rgba(0, 0, 0, 0.7);
      margin-bottom: 18px;
    }}
    .team-name {{
      font-family: 'BarlowCond', sans-serif; font-size: 38px; font-weight: 800;
      letter-spacing: 0.04em; text-transform: uppercase;
    }}
    .team-name.f {{ color: #FCA5A5; }}
    .team-name.d {{ color: #FDE047; }}
    .score-nums {{
      font-family: 'AntonLocal', sans-serif; font-size: 74px; line-height: 1;
      color: #FFFFFF; padding: 4px 18px; border-radius: 10px;
      background: linear-gradient(90deg, #DC2626, #B45309);
    }}
    .left-headline {{
      font-family: 'AntonLocal', sans-serif; font-size: 126px; line-height: 0.95;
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
    .right-panel {{
      position: relative; overflow: hidden;
    }}
    .right-panel.top {{ border-bottom: 4px solid #00E5FF; }}
    .right-panel img {{
      width: 100%; height: 100%; object-fit: cover;
    }}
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
    .rp-tag.cyan {{ background: #00E5FF; }}
    .rp-tag.gold {{ background: #FACC15; }}
    .rp-text {{
      position: absolute; left: 34px; right: 34px; bottom: 28px; z-index: 5;
    }}
    .rp-title {{
      font-family: 'AntonLocal', sans-serif; font-size: 64px; line-height: 1.0;
      color: #FFFFFF; text-transform: uppercase;
      text-shadow: 0 6px 22px rgba(0,0,0,0.95);
    }}
    .rp-title .c {{ color: #00E5FF; }}
    .rp-title .g {{ color: #FACC15; }}
    .rp-sub {{
      margin-top: 8px;
      font-family: 'BeVietnam', sans-serif; font-size: 24px; font-weight: 700;
      color: #E2E8F0;
    }}
    </style></head><body><div class="grid-wrap">
      <div class="left-stage">
        <img class="left-photo-top" src="{img_url('Tin_01_4.jpg')}" alt="">
        <div class="left-scrim"></div>
        <div class="left-top">
          <div class="dd-brand"><img src="{logo_url()}" alt=""><span>ĐIỂM ĐỌC • 04/12</span></div>
          <div class="cup-pill">VÒNG 1/8 CÚP QUỐC GIA ĐỨC</div>
        </div>
        <div class="left-inset">
          <img src="{img_url('Tin_01_2.jpg')}" alt="">
          <div class="left-inset-badge">DORTMUND RỜI CÚP ĐỨC</div>
        </div>
        <div class="left-bot">
          <div class="score-board">
            <span class="team-name f">FRANKFURT</span>
            <span class="score-nums">5 - 2</span>
            <span class="team-name d">DORTMUND</span>
          </div>
          <div class="left-headline">DORTMUND <span class="yel">THẢM BẠI</span></div>
          <div class="left-sub">HAT-TRICK EBNOUTALIB • ĐỊA CHẤN VÒNG 1/8</div>
        </div>
      </div>
      <div class="right-col">
        <div class="right-panel top">
          <img src="{img_url('Tin_05_1.jpg')}" style="object-position: 36% 18%;" alt="">
          <div class="shade"></div>
          <div class="rp-tag cyan">NGOẠI HẠNG ANH • 1-1</div>
          <div class="rp-text">
            <div class="rp-title">TOTTENHAM <span class="c">THOÁT THUA</span></div>
            <div class="rp-sub">Bergvall cứu rỗi phút 60 trước Fulham</div>
          </div>
        </div>
        <div class="right-panel">
          <img src="{img_url('Tin_07_3.jpg')}" style="object-position: center 22%;" alt="">
          <div class="shade"></div>
          <div class="rp-tag gold">TỨ KẾT U17 WORLD CUP</div>
          <div class="rp-text">
            <div class="rp-title">BƯỚC NGOẶT <span class="g">TỨ KẾT</span></div>
            <div class="rp-sub">Argentina • Brazil • Ý • Tây Ban Nha đi tiếp</div>
          </div>
        </div>
      </div>
    </div></body></html>"""


SPECS = [
    ("Option A | MU 39,4% xuống hạng, Yamal nghỉ hết năm & Frankfurt 5-2 Dortmund", "thumbnail_A.jpg", html_option_a),
    ("Option B | Siêu máy tính dự đoán MU thoát hiểm, 6 KLTG bơi lội & Kỳ tích ĐNÁ", "thumbnail_B.jpg", html_option_b),
    ("Option C | Dortmund thảm bại 2-5, Tottenham thoát thua phút 60 & U17 World Cup", "thumbnail_C.jpg", html_option_c),
]


def main() -> None:
    DAY_DIR.mkdir(parents=True, exist_ok=True)
    QA_DIR.mkdir(parents=True, exist_ok=True)
    CACHE_DIR.mkdir(parents=True, exist_ok=True)

    rendered = []
    js_errors = []

    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,
            args=["--no-sandbox", "--allow-file-access-from-files", "--disable-dev-shm-usage"],
        )
        ctx = browser.new_context(viewport={"width": 1920, "height": 1080}, device_scale_factor=1)
        page = ctx.new_page()
        page.on("pageerror", lambda e: js_errors.append(str(e)))

        for label, fname, builder in SPECS:
            html_path = CACHE_DIR / f"{Path(fname).stem}.html"
            html_path.write_text(builder(), encoding="utf-8")
            page.goto(paths.file_url(str(html_path)), wait_until="load", timeout=60000)
            page.evaluate(
                """async () => {
                    if (document.fonts && document.fonts.ready) await document.fonts.ready;
                    const imgs = Array.from(document.images);
                    await Promise.all(imgs.map(i => i.complete ? 1 : new Promise(r => { i.onload = i.onerror = r; })));
                }"""
            )
            broken = page.evaluate(
                "() => Array.from(document.images).filter(i => !i.complete || i.naturalWidth === 0).map(i => i.src)"
            )
            assert not broken, f"Ảnh lỗi trong {fname}: {broken}"

            out_jpg = DAY_DIR / fname
            page.screenshot(path=str(out_jpg), type="jpeg", quality=92)
            with Image.open(out_jpg) as im:
                assert im.size == (1920, 1080), f"Kích thước sai {fname}: {im.size}"
            print(f"[ok] {label} -> {out_jpg.name} ({out_jpg.stat().st_size // 1024} KB)")
            rendered.append((label, out_jpg))

        browser.close()

    assert not js_errors, f"Lỗi JS: {js_errors}"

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

    preview_p = QA_DIR / "thumbnails_preview_04_12.jpg"
    sheet.save(preview_p, quality=90)
    print(f"[QA] Đã xuất bảng so sánh 3 ảnh: {preview_p}")


if __name__ == "__main__":
    main()
