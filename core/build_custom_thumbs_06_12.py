#!/usr/bin/env python3
"""
Tạo bộ 3 ảnh Thumbnail 16:9 thiết kế HTML/CSS riêng biệt cho Bản tin Ngày 06.12.2026,
bám sát 1-1 theo 3 Option tiêu đề trong outputs/06.12.2026/mota.txt:
  - thumbnail_A.jpg (+ thumbnail.jpg): CĐV Man Utd chặn xe Pochettino, Chelsea thắng Liverpool 3-0, HAGL thua sốc
  - thumbnail_B.jpg: Bão biểu tình ở Carrington, Chelsea vùi dập Liverpool, biến động đáy bảng V-League
  - thumbnail_C.jpg: Man Utd vượt bão biểu tình, Man City sảy chân phút 88, Thể Công rơi xuống đáy bảng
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

DAY_DIR = ROOT / "outputs/06.12.2026"
IMG_DIR = DAY_DIR / "images"
QA_DIR = DAY_DIR / "qa"
CACHE_DIR = Path(os.path.expanduser("~/Library/Caches/DiemDoc/custom_thumbs_06_12"))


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
  background: rgba(8, 12, 22, 0.90);
  border: 1px solid rgba(255, 255, 255, 0.22);
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.45);
}}
.dd-brand img {{ width: 34px; height: 34px; border-radius: 50%; object-fit: cover; }}
.dd-brand span {{
  font-family: 'JetMono', monospace; font-size: 19px; font-weight: 800;
  letter-spacing: 0.08em; color: #F8FAFC;
}}
"""


def html_option_a() -> str:
    """Option A: CĐV Man Utd chặn xe Pochettino, Chelsea thắng Liverpool 3-0, HAGL thua sốc."""
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>{BASE_CSS}
    .hero-bg {{
      position: absolute; right: 0; top: 0; width: 1280px; height: 1080px;
      object-fit: cover; object-position: 50% 20%;
      filter: contrast(1.08) brightness(0.95);
      -webkit-mask-image: linear-gradient(90deg, transparent 0%, rgba(0,0,0,0.48) 18%, black 44%, black 100%);
      mask-image: linear-gradient(90deg, transparent 0%, rgba(0,0,0,0.48) 18%, black 44%, black 100%);
    }}
    .inset-poch {{
      position: absolute; right: 54px; top: 48px; width: 370px; height: 240px;
      border-radius: 18px; overflow: hidden;
      border: 2.5px solid #FACC15;
      box-shadow: 0 20px 44px rgba(0,0,0,0.75);
      z-index: 12;
    }}
    .inset-poch img {{
      width: 100%; height: 100%; object-fit: cover; object-position: center 16%;
    }}
    .inset-badge {{
      position: absolute; left: 12px; bottom: 12px;
      padding: 5px 12px; border-radius: 7px;
      background: rgba(7, 10, 18, 0.92); border: 1px solid #FACC15;
      color: #FACC15; font-family: 'JetMono', monospace; font-size: 14px; font-weight: 800;
    }}
    .scrim {{
      position: absolute; inset: 0;
      background:
        linear-gradient(90deg, #070910 0%, rgba(7,9,16,0.95) 38%, rgba(7,9,16,0.42) 64%, rgba(7,9,16,0.08) 100%),
        linear-gradient(180deg, rgba(7,9,16,0.42) 0%, transparent 26%, transparent 66%, rgba(7,9,16,0.96) 100%);
    }}
    .amber-glow {{
      position: absolute; left: -120px; top: -60px; width: 860px; height: 720px;
      background: radial-gradient(circle, rgba(239,68,68,0.28) 0%, transparent 65%);
      pointer-events: none;
    }}
    .topbar {{
      position: absolute; top: 44px; left: 64px;
      display: flex; align-items: center; gap: 16px; z-index: 12;
    }}
    .alert-pill {{
      padding: 11px 22px; border-radius: 10px;
      background: #DC2626; color: #FFFFFF;
      font-family: 'JetMono', monospace; font-size: 20px; font-weight: 800;
      letter-spacing: 0.08em; box-shadow: 0 10px 28px rgba(220,38,38,0.45);
    }}
    .left-col {{
      position: absolute; left: 64px; top: 142px; width: 920px; z-index: 12;
    }}
    .stat-row {{
      display: flex; align-items: baseline; gap: 22px; margin-bottom: 4px;
    }}
    .giant-num {{
      font-family: 'AntonLocal', sans-serif; font-size: 168px; line-height: 0.88;
      color: #FACC15; letter-spacing: -0.01em;
      text-shadow: 0 12px 38px rgba(250,204,21,0.34), 0 6px 24px rgba(0,0,0,0.9);
    }}
    .stat-side {{ display: flex; flex-direction: column; gap: 6px; }}
    .stat-kicker {{
      font-family: 'BarlowCond', sans-serif; font-size: 40px; font-weight: 800;
      color: #FCA5A5; letter-spacing: 0.05em; text-transform: uppercase;
    }}
    .stat-sub {{
      font-family: 'BeVietnam', sans-serif; font-size: 24px; font-weight: 700;
      color: #E2E8F0;
    }}
    .hero-headline {{
      font-family: 'AntonLocal', sans-serif; font-size: 112px; line-height: 0.96;
      color: #FFFFFF; text-transform: uppercase; margin-top: 8px;
      text-shadow: 0 10px 30px rgba(0,0,0,0.92);
    }}
    .hero-headline .red {{ color: #EF4444; }}
    .sub-strip {{
      position: absolute; left: 64px; bottom: 44px; width: 1090px;
      display: grid; grid-template-columns: 1fr 1fr; gap: 22px; z-index: 12;
    }}
    .sub-card {{
      position: relative; height: 240px; border-radius: 18px; overflow: hidden;
      border: 2px solid rgba(255, 255, 255, 0.24);
      background: #0F172A; box-shadow: 0 18px 40px rgba(0,0,0,0.7);
    }}
    .sub-card.blue {{ border-color: rgba(56, 189, 248, 0.7); }}
    .sub-card.amber {{ border-color: rgba(250, 204, 21, 0.7); }}
    .sub-card img {{
      width: 100%; height: 100%; object-fit: cover;
      filter: brightness(1.05) contrast(1.06);
    }}
    .sub-card .grad {{
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(6,9,17,0.08) 0%, rgba(6,9,17,0.40) 52%, rgba(6,9,17,0.96) 100%);
    }}
    .sub-tag {{
      position: absolute; top: 14px; left: 16px;
      padding: 6px 14px; border-radius: 8px;
      font-family: 'JetMono', monospace; font-size: 16px; font-weight: 800;
      letter-spacing: 0.05em; color: #FFFFFF;
    }}
    .sub-tag.blue {{ background: rgba(29, 78, 216, 0.94); border: 1px solid #60A5FA; }}
    .sub-tag.amber {{ background: rgba(180, 83, 9, 0.94); border: 1px solid #FACC15; color: #FEF08A; }}
    .sub-title {{
      position: absolute; left: 18px; right: 18px; bottom: 16px;
      font-family: 'BarlowCond', sans-serif; font-size: 38px; font-weight: 800;
      line-height: 1.05; color: #FFFFFF; text-transform: uppercase;
      text-shadow: 0 4px 16px rgba(0,0,0,0.95);
    }}
    .sub-title .cy {{ color: #38BDF8; }}
    .sub-title .hl {{ color: #FACC15; }}
    </style></head><body><div class="canvas">
      <img class="hero-bg" src="{img_url('Tin_01_1.jpg')}" alt="">
      <div class="scrim"></div>
      <div class="amber-glow"></div>
      <div class="inset-poch">
        <img src="{img_url('Tin_01_4.jpg')}" alt="">
        <div class="inset-badge">POCHETTINO ĐỐI THOẠI CĐV</div>
      </div>
      <div class="topbar">
        <div class="dd-brand"><img src="{logo_url()}" alt=""><span>ĐIỂM ĐỌC • 06/12</span></div>
        <div class="alert-pill">BIẾN ĐỘNG CARRINGTON • VÒNG 14 NHA</div>
      </div>
      <div class="left-col">
        <div class="stat-row">
          <div class="giant-num">95'</div>
          <div class="stat-side">
            <div class="stat-kicker">TRẬN ĐẤU BỊ HOÃN</div>
            <div class="stat-sub">HƠN 100 CĐV CHẶN XE BUÝT MAN UTD</div>
          </div>
        </div>
        <div class="hero-headline">CHẶN XE <span class="red">POCHETTINO</span></div>
      </div>
      <div class="sub-strip">
        <div class="sub-card blue">
          <img src="{img_url('Tin_04_1.jpg')}" style="object-position: center 16%;" alt="">
          <div class="grad"></div>
          <div class="sub-tag blue">STAMFORD BRIDGE • KỶ LỤC 21 NĂM</div>
          <div class="sub-title">CHELSEA THẮNG LIVERPOOL <span class="cy">3-0</span></div>
        </div>
        <div class="sub-card amber">
          <img src="{img_url('Tin_18_1.jpg')}" style="object-position: center 20%;" alt="">
          <div class="grad"></div>
          <div class="sub-tag amber">CÚ SỐC PLEIKU • VÒNG 10 V-LEAGUE</div>
          <div class="sub-title">HAGL THUA SỐC ĐỒNG NAI <span class="hl">0-2</span></div>
        </div>
      </div>
    </div></body></html>"""


def html_option_b() -> str:
    """Option B: Bão biểu tình ở Carrington, Chelsea vùi dập Liverpool, biến động đáy bảng V-League."""
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>{BASE_CSS}
    .canvas {{ background: #050912; }}
    .top-banner {{
      position: relative; width: 1920px; height: 590px; overflow: hidden;
      border-bottom: 4px solid #00E5FF;
    }}
    .top-bg {{
      position: absolute; right: 0; top: 0; width: 1220px; height: 590px;
      object-fit: cover; object-position: 50% 25%;
      filter: contrast(1.08) brightness(0.95);
      -webkit-mask-image: linear-gradient(90deg, transparent 0%, rgba(0,0,0,0.5) 20%, black 52%);
      mask-image: linear-gradient(90deg, transparent 0%, rgba(0,0,0,0.5) 20%, black 52%);
    }}
    .top-scrim {{
      position: absolute; inset: 0;
      background: linear-gradient(90deg, #050912 0%, rgba(5,9,18,0.94) 40%, rgba(5,9,18,0.30) 72%, transparent 100%);
    }}
    .topbar {{
      position: absolute; top: 38px; left: 60px; display: flex; align-items: center; gap: 16px; z-index: 10;
    }}
    .cyan-pill {{
      padding: 10px 20px; border-radius: 10px;
      background: rgba(0, 229, 255, 0.16); border: 1.5px solid #00E5FF;
      color: #67E8F9; font-family: 'JetMono', monospace; font-size: 19px; font-weight: 800;
      letter-spacing: 0.06em;
    }}
    .hero-copy {{
      position: absolute; left: 60px; top: 132px; width: 960px; z-index: 10;
    }}
    .hero-kicker {{
      font-family: 'BarlowCond', sans-serif; font-size: 40px; font-weight: 800;
      color: #FACC15; letter-spacing: 0.05em; text-transform: uppercase;
      margin-bottom: 6px;
    }}
    .hero-big {{
      font-family: 'AntonLocal', sans-serif; font-size: 124px; line-height: 0.94;
      color: #FFFFFF; text-transform: uppercase;
      text-shadow: 0 10px 30px rgba(0,0,0,0.9);
    }}
    .hero-big .red {{ color: #EF4444; }}
    .hero-note {{
      margin-top: 18px; display: inline-flex; align-items: center; gap: 14px;
      padding: 12px 22px; border-radius: 12px;
      background: rgba(15, 23, 42, 0.88); border: 1px solid rgba(239, 68, 68, 0.55);
      font-family: 'BeVietnam', sans-serif; font-size: 24px; font-weight: 700; color: #E2E8F0;
    }}
    .hero-note b {{ color: #FCA5A5; }}
    .bottom-grid {{
      position: absolute; left: 56px; right: 56px; top: 622px; bottom: 38px;
      display: grid; grid-template-columns: 1fr 1fr; gap: 28px;
    }}
    .bcard {{
      position: relative; border-radius: 22px; overflow: hidden;
      border: 2px solid rgba(255,255,255,0.22);
      background: #0B1324; box-shadow: 0 20px 44px rgba(0,0,0,0.68);
    }}
    .bcard.c {{ border-color: rgba(0, 229, 255, 0.65); }}
    .bcard.r {{ border-color: rgba(239, 68, 68, 0.65); }}
    .bcard img {{
      width: 100%; height: 100%; object-fit: cover; filter: brightness(1.06) contrast(1.05);
    }}
    .bcard .shade {{
      position: absolute; inset: 0;
      background: linear-gradient(90deg, rgba(5,9,18,0.95) 0%, rgba(5,9,18,0.72) 52%, rgba(5,9,18,0.12) 86%, transparent 100%);
    }}
    .bcard-inner {{
      position: absolute; left: 32px; top: 28px; bottom: 28px; width: 530px;
      display: flex; flex-direction: column; justify-content: space-between; z-index: 4;
    }}
    .btag {{
      align-self: flex-start; padding: 7px 16px; border-radius: 8px;
      font-family: 'JetMono', monospace; font-size: 16px; font-weight: 800; letter-spacing: 0.05em;
    }}
    .btag.c {{ background: #00E5FF; color: #050912; }}
    .btag.r {{ background: #EF4444; color: #FFFFFF; }}
    .btitle {{
      font-family: 'AntonLocal', sans-serif; font-size: 80px; line-height: 0.94;
      color: #FFFFFF; text-transform: uppercase;
      text-shadow: 0 8px 24px rgba(0,0,0,0.92);
    }}
    .btitle .c {{ color: #00E5FF; }}
    .btitle .y {{ color: #FACC15; }}
    .bsub {{
      font-family: 'BeVietnam', sans-serif; font-size: 24px; font-weight: 700; color: #CBD5E1;
    }}
    </style></head><body><div class="canvas">
      <div class="top-banner">
        <img class="top-bg" src="{img_url('Tin_01_5.jpg')}" alt="">
        <div class="top-scrim"></div>
        <div class="topbar">
          <div class="dd-brand"><img src="{logo_url()}" alt=""><span>ĐIỂM ĐỌC • 06/12</span></div>
          <div class="cyan-pill">TIN NÓNG CHÂU ÂU &amp; V-LEAGUE</div>
        </div>
        <div class="hero-copy">
          <div class="hero-kicker">CẢNH SÁT MỞ ĐƯỜNG TỚI OLD TRAFFORD</div>
          <div class="hero-big">BÃO BIỂU TÌNH <span class="red">CARRINGTON</span></div>
          <div class="hero-note"><span>CHẬM <b>95 PHÚT</b></span><span>•</span><span>MAN UTD VẪN HẠ COVENTRY <b>3-1</b></span></div>
        </div>
      </div>
      <div class="bottom-grid">
        <div class="bcard c">
          <img src="{img_url('Tin_04_5.jpg')}" style="object-position: 62% 20%;" alt="">
          <div class="shade"></div>
          <div class="bcard-inner">
            <div class="btag c">THẮNG ĐẬM NHẤT SAU 21 NĂM</div>
            <div class="btitle">CHELSEA <span class="c">3-0</span><br>LIVERPOOL</div>
            <div class="bsub">Barcola thẻ đỏ • Xabi Alonso hạ đội cũ</div>
          </div>
        </div>
        <div class="bcard r">
          <img src="{img_url('Tin_18_2.jpg')}" style="object-position: 66% 18%;" alt="">
          <div class="shade"></div>
          <div class="bcard-inner">
            <div class="btag r">BIẾN ĐỘNG ĐÁY BẢNG V-LEAGUE</div>
            <div class="btitle">THỂ CÔNG <span class="y">RỚT ĐÁY</span></div>
            <div class="bsub">Đồng Nai thắng HAGL 2-0 để thoát chót bảng</div>
          </div>
        </div>
      </div>
    </div></body></html>"""


def html_option_c() -> str:
    """Option C: Man Utd vượt bão biểu tình, Man City sảy chân phút 88, Thể Công rơi xuống đáy bảng."""
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>{BASE_CSS}
    .split-grid {{
      position: relative; width: 1920px; height: 1080px;
      display: grid; grid-template-columns: 1120px 800px;
      background: #060912;
    }}
    .left-hero {{
      position: relative; height: 1080px; overflow: hidden;
      border-right: 4px solid #FACC15;
    }}
    .left-hero-img {{
      position: absolute; inset: 0; width: 100%; height: 100%;
      object-fit: cover; object-position: 42% 18%;
      filter: contrast(1.08) brightness(0.95);
    }}
    .left-scrim {{
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(6,9,18,0.68) 0%, rgba(6,9,18,0.16) 36%, rgba(6,9,18,0.78) 65%, rgba(6,9,18,0.97) 100%);
    }}
    .left-top {{
      position: absolute; top: 44px; left: 54px; display: flex; align-items: center; gap: 14px; z-index: 10;
    }}
    .red-badge {{
      padding: 10px 20px; border-radius: 10px; background: #DC2626; color: #FFFFFF;
      font-family: 'JetMono', monospace; font-size: 19px; font-weight: 800; letter-spacing: 0.06em;
      box-shadow: 0 10px 24px rgba(220,38,38,0.45);
    }}
    .inset-bus {{
      position: absolute; right: 32px; top: 132px; width: 350px; height: 215px;
      border-radius: 16px; overflow: hidden; border: 2.5px solid #EF4444;
      box-shadow: 0 16px 38px rgba(0,0,0,0.78); z-index: 10;
    }}
    .inset-bus img {{ width: 100%; height: 100%; object-fit: cover; object-position: center 25%; }}
    .inset-bus-lbl {{
      position: absolute; left: 10px; bottom: 10px; padding: 5px 10px; border-radius: 6px;
      background: rgba(6,9,18,0.92); border: 1px solid #EF4444; color: #FCA5A5;
      font-family: 'JetMono', monospace; font-size: 13px; font-weight: 800;
    }}
    .left-bottom {{
      position: absolute; left: 54px; right: 54px; bottom: 48px; z-index: 10;
    }}
    .left-kicker {{
      font-family: 'BarlowCond', sans-serif; font-size: 38px; font-weight: 800;
      color: #FACC15; text-transform: uppercase; letter-spacing: 0.04em; margin-bottom: 6px;
    }}
    .left-title {{
      font-family: 'AntonLocal', sans-serif; font-size: 110px; line-height: 0.95;
      color: #FFFFFF; text-transform: uppercase;
      text-shadow: 0 10px 30px rgba(0,0,0,0.95);
    }}
    .left-title .y {{ color: #FACC15; }}
    .left-sub {{
      margin-top: 14px; font-family: 'BeVietnam', sans-serif; font-size: 26px; font-weight: 700; color: #E2E8F0;
    }}
    .right-stack {{
      display: grid; grid-template-rows: 1fr 1fr; height: 1080px;
    }}
    .rcard {{
      position: relative; overflow: hidden;
    }}
    .rcard:first-child {{ border-bottom: 4px solid #00E5FF; }}
    .rcard img {{
      width: 100%; height: 100%; object-fit: cover; filter: brightness(1.04) contrast(1.06);
    }}
    .rcard .shade {{
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(6,9,18,0.42) 0%, rgba(6,9,18,0.22) 38%, rgba(6,9,18,0.96) 100%);
    }}
    .rcard-top {{
      position: absolute; top: 26px; left: 32px; right: 32px;
      display: flex; justify-content: space-between; align-items: center; z-index: 6;
    }}
    .rpill {{
      padding: 7px 16px; border-radius: 8px;
      font-family: 'JetMono', monospace; font-size: 16px; font-weight: 800;
    }}
    .rpill.c {{ background: #00E5FF; color: #060912; }}
    .rpill.r {{ background: #EF4444; color: #FFFFFF; }}
    .rclock {{
      padding: 7px 16px; border-radius: 8px;
      background: rgba(6,9,18,0.90); border: 1.5px solid #FACC15; color: #FACC15;
      font-family: 'JetMono', monospace; font-size: 18px; font-weight: 800;
    }}
    .rcard-bot {{
      position: absolute; left: 34px; right: 34px; bottom: 28px; z-index: 6;
    }}
    .rtitle {{
      font-family: 'AntonLocal', sans-serif; font-size: 68px; line-height: 0.96;
      color: #FFFFFF; text-transform: uppercase;
      text-shadow: 0 6px 22px rgba(0,0,0,0.95);
    }}
    .rtitle .c {{ color: #00E5FF; }}
    .rtitle .r {{ color: #FCA5A5; }}
    .rsub {{
      margin-top: 8px; font-family: 'BeVietnam', sans-serif; font-size: 22px; font-weight: 700; color: #CBD5E1;
    }}
    </style></head><body><div class="canvas">
      <div class="split-grid">
        <div class="left-hero">
          <img class="left-hero-img" src="{img_url('Tin_02_1.jpg')}" alt="">
          <div class="left-scrim"></div>
          <div class="left-top">
            <div class="dd-brand"><img src="{logo_url()}" alt=""><span>ĐIỂM ĐỌC • 06/12</span></div>
            <div class="red-badge">DỨT CHUỖI 11 TRẬN</div>
          </div>
          <div class="inset-bus">
            <img src="{img_url('Tin_01_2.jpg')}" alt="">
            <div class="inset-bus-lbl">CĐV CHẶN XE CARRINGTON</div>
          </div>
          <div class="left-bottom">
            <div class="left-kicker">THẮNG LỢI ĐẦU TAY CỦA POCHETTINO</div>
            <div class="left-title">MAN UTD <span class="y">VƯỢT BÃO</span><br>HẠ COVENTRY 3-1</div>
            <div class="left-sub">Cunha lập cú đúp • Bruno Fernandes vào ngôi đền 75+75</div>
          </div>
        </div>
        <div class="right-stack">
          <div class="rcard">
            <img src="{img_url('Tin_05_1.jpg')}" style="object-position: center 18%;" alt="">
            <div class="shade"></div>
            <div class="rcard-top">
              <div class="rpill c">MAN CITY 1-1 BRENTFORD</div>
              <div class="rclock">PHÚT 87'49"</div>
            </div>
            <div class="rcard-bot">
              <div class="rtitle">MAN CITY <span class="c">SẢY CHÂN</span></div>
              <div class="rsub">Sai lầm kép Guéhi – Dias lỡ cơ hội áp sát Arsenal</div>
            </div>
          </div>
          <div class="rcard">
            <img src="{img_url('Tin_18_3.jpg')}" style="object-position: center 22%;" alt="">
            <div class="shade"></div>
            <div class="rcard-top">
              <div class="rpill r">V-LEAGUE VÒNG 10</div>
              <div class="rclock">CÒN 6 ĐIỂM</div>
            </div>
            <div class="rcard-bot">
              <div class="rtitle">THỂ CÔNG <span class="r">XUỐNG ĐÁY</span></div>
              <div class="rsub">Đồng Nai thắng HAGL 2-0 ngay tại Pleiku</div>
            </div>
          </div>
        </div>
      </div>
    </div></body></html>"""


SPECS = [
    ("Option A | CĐV Man Utd chặn xe Pochettino, Chelsea thắng Liverpool 3-0, HAGL thua sốc", "thumbnail_A.jpg", html_option_a),
    ("Option B | Bão biểu tình ở Carrington, Chelsea vùi dập Liverpool, biến động đáy bảng V-League", "thumbnail_B.jpg", html_option_b),
    ("Option C | Man Utd vượt bão biểu tình, Man City sảy chân phút 88, Thể Công rơi xuống đáy bảng", "thumbnail_C.jpg", html_option_c),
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

    preview_p = QA_DIR / "thumbnails_preview_06_12.jpg"
    sheet.save(preview_p, quality=90)
    print(f"[QA] Đã xuất bảng so sánh 3 ảnh: {preview_p}")


if __name__ == "__main__":
    main()
