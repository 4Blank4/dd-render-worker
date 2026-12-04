#!/usr/bin/env python3
"""
Tạo 6 ảnh Thumbnail 16:9 thiết kế riêng (2 phương án cho mỗi Tiêu đề A / B / C)
cho chuyên đề: Di sản Man Utd & Kỷ lục 105 năm Mauricio Pochettino.
Không dùng lại 3 mẫu chuẩn có sẵn (cyber_split, magazine_bento, clash_diagonal).
"""
import sys

sys.dont_write_bytecode = True

import os
from pathlib import Path
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "core/diemdoc"))

import paths  # noqa: E402

DAY_DIR = ROOT / "outputs/Orther/03.12.2026_MU_Pochettino"
IMG_DIR = DAY_DIR / "images"
OUT_DIR = DAY_DIR / "thumbnails_custom"
QA_DIR = DAY_DIR / "qa"
CACHE_DIR = Path(os.path.expanduser("~/Library/Caches/DiemDoc/custom_thumbs_mu"))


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
  background: #06080E; color: #F8FAFC;
  font-family: 'BeVietnam', sans-serif;
  -webkit-font-smoothing: antialiased;
}}
{font_css()}
.canvas {{
  position: relative; width: 1920px; height: 1080px; overflow: hidden;
  background: #06080E;
}}
.dd-brand {{
  display: inline-flex; align-items: center; gap: 12px;
  padding: 9px 18px 9px 12px; border-radius: 999px;
  background: rgba(8, 12, 22, 0.84);
  border: 1px solid rgba(255, 255, 255, 0.16);
  backdrop-filter: blur(8px);
}}
.dd-brand img {{ width: 32px; height: 32px; border-radius: 50%; object-fit: cover; }}
.dd-brand span {{
  font-family: 'JetMono', monospace; font-size: 18px; font-weight: 800;
  letter-spacing: 0.08em; color: #F8FAFC;
}}
"""


def html_a1() -> str:
    """Option A-1: ĐÁY 105 NĂM + Biểu đồ rơi đỏ từ Đế chế 20 VĐQG xuống Hạng 19."""
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>{BASE_CSS}
    .bg-stadium {{
      position: absolute; left: 0; top: 0; width: 1120px; height: 1080px;
      object-fit: cover; object-position: center 45%;
      filter: brightness(0.85) saturate(1.2) contrast(1.06);
      opacity: 0.88;
    }}
    .bg-trophy {{
      position: absolute; left: 540px; top: 20px; width: 500px; height: 740px;
      object-fit: cover; object-position: center 20%;
      opacity: 0.48; mix-blend-mode: screen;
      -webkit-mask-image: radial-gradient(ellipse at 50% 42%, black 34%, transparent 74%);
      mask-image: radial-gradient(ellipse at 50% 42%, black 34%, transparent 74%);
    }}
    .bg-poch {{
      position: absolute; right: 0; top: 0; width: 1160px; height: 1080px;
      object-fit: cover; object-position: 60% 18%;
      filter: contrast(1.08) saturate(0.95) brightness(0.96);
      -webkit-mask-image: linear-gradient(90deg, transparent 0%, rgba(0,0,0,0.45) 18%, black 42%, black 100%);
      mask-image: linear-gradient(90deg, transparent 0%, rgba(0,0,0,0.45) 18%, black 42%, black 100%);
    }}
    .scrim-left {{
      position: absolute; inset: 0;
      background: linear-gradient(90deg, rgba(6,8,14,0.90) 0%, rgba(6,8,14,0.74) 40%, rgba(6,8,14,0.28) 64%, rgba(6,8,14,0.06) 100%),
                  linear-gradient(180deg, rgba(6,8,14,0.45) 0%, transparent 25%, transparent 75%, rgba(6,8,14,0.88) 100%);
    }}
    .crimson-aura {{
      position: absolute; left: -120px; bottom: -120px; width: 820px; height: 640px;
      background: radial-gradient(circle, rgba(220,38,38,0.28) 0%, transparent 65%);
      pointer-events: none;
    }}
    .topbar {{
      position: absolute; top: 44px; left: 68px; right: 68px;
      display: flex; align-items: center; gap: 18px; z-index: 10;
    }}
    .alert-pill {{
      padding: 10px 22px; border-radius: 8px;
      background: #DC2626; color: #FFFFFF;
      font-family: 'JetMono', monospace; font-size: 20px; font-weight: 800;
      letter-spacing: 0.08em; box-shadow: 0 10px 28px rgba(220,38,38,0.45);
    }}
    .left-col {{
      position: absolute; left: 68px; top: 158px; width: 920px; z-index: 10;
    }}
    .eyebrow {{
      font-family: 'BarlowCond', sans-serif; font-size: 46px; font-weight: 800;
      letter-spacing: 0.04em; color: #FCD34D; text-transform: uppercase;
      margin-bottom: 10px; text-shadow: 0 4px 18px rgba(0,0,0,0.9);
    }}
    .hero-title {{
      font-family: 'AntonLocal', sans-serif; font-size: 164px; line-height: 0.94;
      letter-spacing: 0.01em; color: #FFFFFF; text-transform: uppercase;
      text-shadow: 0 12px 36px rgba(0,0,0,0.9);
    }}
    .hero-title .red {{
      color: #EF4444;
      text-shadow: 0 0 42px rgba(239,68,68,0.45), 0 12px 32px rgba(0,0,0,0.95);
    }}
    .sub-line {{
      margin-top: 18px; font-size: 32px; font-weight: 700; color: #E2E8F0;
      letter-spacing: 0.01em; text-shadow: 0 4px 16px rgba(0,0,0,0.9);
    }}
    .chart-box {{
      margin-top: 34px; width: 790px; height: 220px;
      border-radius: 18px; padding: 20px 28px;
      background: rgba(10, 14, 24, 0.84);
      border: 1px solid rgba(239, 68, 68, 0.42);
      box-shadow: 0 22px 48px rgba(0,0,0,0.72);
      position: relative;
    }}
    .chart-lbl-top {{
      position: absolute; left: 32px; top: 20px;
      font-family: 'BarlowCond', sans-serif; font-size: 32px; font-weight: 800;
      color: #FCD34D; letter-spacing: 0.03em;
    }}
    .chart-lbl-bot {{
      position: absolute; right: 32px; bottom: 20px;
      font-family: 'BarlowCond', sans-serif; font-size: 40px; font-weight: 800;
      color: #FCA5A5; background: rgba(220,38,38,0.28); border: 1px solid #EF4444;
      padding: 4px 16px; border-radius: 8px;
    }}
    </style></head><body><div class="canvas">
      <img class="bg-stadium" src="{img_url('old_trafford_gold.jpg')}" alt="">
      <img class="bg-trophy" src="{img_url('premier_league_trophy.jpg')}" alt="">
      <img class="bg-poch" src="{img_url('mu_newcastle_1.jpg')}" alt="">
      <div class="scrim-left"></div>
      <div class="crimson-aura"></div>
      <div class="topbar">
        <div class="dd-brand"><img src="{logo_url()}" alt=""><span>ĐIỂM ĐỌC</span></div>
        <div class="alert-pill">KỶ LỤC BUỒN 1921 – 2026</div>
      </div>
      <div class="left-col">
        <div class="eyebrow">TỪ ĐẾ CHẾ 20 LẦN VÔ ĐỊCH ANH</div>
        <div class="hero-title">CHẠM ĐÁY<br><span class="red">105 NĂM</span></div>
        <div class="sub-line">Bi kịch Pochettino & nhìn lại 20 chức vô địch Anh</div>
        <div class="chart-box">
          <div class="chart-lbl-top">20 VÔ ĐỊCH ANH • 68 DANH HIỆU</div>
          <svg viewBox="0 0 730 165" width="100%" height="100%" style="overflow:visible">
            <defs>
              <linearGradient id="dropGrad" x1="0%" y1="0%" x2="100%" y2="0%">
                <stop offset="0%" stop-color="#F59E0B"/>
                <stop offset="55%" stop-color="#F97316"/>
                <stop offset="100%" stop-color="#EF4444"/>
              </linearGradient>
              <linearGradient id="areaGrad" x1="0%" y1="0%" x2="0%" y2="100%">
                <stop offset="0%" stop-color="rgba(239,68,68,0.34)"/>
                <stop offset="100%" stop-color="rgba(239,68,68,0.0)"/>
              </linearGradient>
            </defs>
            <line x1="20" y1="44" x2="700" y2="44" stroke="rgba(148,163,184,0.16)" stroke-dasharray="6 6"/>
            <line x1="20" y1="98" x2="700" y2="98" stroke="rgba(148,163,184,0.16)" stroke-dasharray="6 6"/>
            <line x1="20" y1="146" x2="700" y2="146" stroke="rgba(239,68,68,0.28)" stroke-dasharray="6 6"/>
            <path d="M 30 48 L 190 42 L 320 52 L 450 86 L 560 112 L 660 144 L 660 165 L 30 165 Z" fill="url(#areaGrad)"/>
            <path d="M 30 48 L 190 42 L 320 52 L 450 86 L 560 112 L 660 144" fill="none" stroke="url(#dropGrad)" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
            <circle cx="30" cy="48" r="10" fill="#FCD34D" stroke="#06080E" stroke-width="4"/>
            <circle cx="320" cy="52" r="9" fill="#F59E0B" stroke="#06080E" stroke-width="4"/>
            <circle cx="660" cy="144" r="16" fill="rgba(239,68,68,0.28)"/>
            <circle cx="660" cy="144" r="10" fill="#EF4444" stroke="#FFFFFF" stroke-width="3"/>
          </svg>
          <div class="chart-lbl-bot">HẠNG 19 NHA • 12/2026</div>
        </div>
      </div>
    </div></body></html>"""


def html_a2() -> str:
    """Option A-2: Bìa tạp chí chia sáng vàng (Sir Alex + Cúp) / tối lạnh (Pochettino) + số 105 khổng lồ."""
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>{BASE_CSS}
    .left-glory {{
      position: absolute; left: 0; top: 0; width: 1080px; height: 1080px; overflow: hidden;
    }}
    .left-glory img.saf {{
      position: absolute; inset: 0; width: 100%; height: 100%;
      object-fit: cover; object-position: center 14%;
      filter: contrast(1.06) saturate(1.12) brightness(0.92);
    }}
    .left-glory img.pl {{
      position: absolute; left: 24px; top: 80px; width: 420px; height: 640px;
      object-fit: cover; object-position: center 18%;
      opacity: 0.56; mix-blend-mode: lighten;
      -webkit-mask-image: radial-gradient(ellipse at 48% 46%, black 34%, transparent 74%);
      mask-image: radial-gradient(ellipse at 48% 46%, black 34%, transparent 74%);
    }}
    .right-crisis {{
      position: absolute; right: 0; top: 0; width: 1040px; height: 1080px; overflow: hidden;
      -webkit-mask-image: linear-gradient(90deg, transparent 0%, black 18%, black 100%);
      mask-image: linear-gradient(90deg, transparent 0%, black 18%, black 100%);
    }}
    .right-crisis img {{
      position: absolute; inset: 0; width: 100%; height: 100%;
      object-fit: cover; object-position: 54% 16%;
      filter: contrast(1.15) saturate(0.76) brightness(0.88);
    }}
    .gold-beam {{
      position: absolute; left: 960px; top: 0; width: 4px; height: 1080px;
      background: linear-gradient(180deg, transparent 0%, rgba(252,211,77,0.85) 35%, rgba(239,68,68,0.9) 78%, transparent 100%);
      box-shadow: 0 0 28px rgba(245,158,11,0.55); z-index: 6;
    }}
    .bottom-stage {{
      position: absolute; left: 0; right: 0; bottom: 0; height: 500px;
      background: linear-gradient(180deg, rgba(6,8,14,0.0) 0%, rgba(6,8,14,0.78) 38%, rgba(6,8,14,0.97) 100%);
      z-index: 7;
    }}
    .topbar {{
      position: absolute; top: 42px; left: 60px; right: 60px;
      display: flex; justify-content: space-between; align-items: center; z-index: 12;
    }}
    .era-tag {{
      padding: 10px 22px; border-radius: 8px;
      background: rgba(245,158,11,0.94); color: #06080E;
      font-family: 'BarlowCond', sans-serif; font-size: 30px; font-weight: 800; letter-spacing: 0.04em;
    }}
    .headline-wrap {{
      position: absolute; left: 64px; right: 64px; bottom: 52px; z-index: 12;
    }}
    .kicker {{
      display: inline-block; padding: 9px 22px; border-radius: 8px;
      background: #DC2626; color: #FFFFFF; margin-bottom: 16px;
      font-family: 'JetMono', monospace; font-size: 22px; font-weight: 800; letter-spacing: 0.06em;
    }}
    .h1 {{
      font-family: 'AntonLocal', sans-serif; font-size: 120px; line-height: 1.02;
      color: #FCD34D; text-transform: uppercase;
      text-shadow: 0 10px 30px rgba(0,0,0,0.95);
    }}
    .h2 {{
      font-family: 'AntonLocal', sans-serif; font-size: 112px; line-height: 1.02;
      color: #FFFFFF; text-transform: uppercase; margin-top: 6px;
      text-shadow: 0 10px 30px rgba(0,0,0,0.95);
    }}
    .h2 .acc {{ color: #FCA5A5; }}
    </style></head><body><div class="canvas">
      <div class="left-glory">
        <img class="saf" src="{img_url('sir_alex_ferguson.jpg')}" alt="">
        <img class="pl" src="{img_url('premier_league_trophy.jpg')}" alt="">
      </div>
      <div class="right-crisis">
        <img src="{img_url('poch_tactics.jpg')}" alt="">
      </div>
      <div class="gold-beam"></div>
      <div class="bottom-stage"></div>
      <div class="topbar">
        <div class="era-tag">20 LẦN VÔ ĐỊCH ANH • DI SẢN ĐỎ</div>
        <div class="dd-brand"><img src="{logo_url()}" alt=""><span>ĐIỂM ĐỌC • PHÂN TÍCH</span></div>
      </div>
      <div class="headline-wrap">
        <div class="kicker">MU CHẠM ĐÁY 105 NĂM CÙNG POCHETTINO</div>
        <div class="h1">ĐẾ CHẾ 20 LẦN VÔ ĐỊCH</div>
        <div class="h2">VÀ <span class="acc">CÚ RƠI CHẠM ĐÁY LỊCH SỬ</span></div>
      </div>
    </div></body></html>"""


def html_b1() -> str:
    """Option B-1: Dải phim Trước/Sau 1999 -> Hạng 19 (trên) + Chân dung Pochettino & Câu hỏi lớn (dưới)."""
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>{BASE_CSS}
    .top-strip {{
      position: absolute; top: 0; left: 0; right: 0; height: 590px;
      display: grid; grid-template-columns: 1fr 1fr; background: #04060A;
    }}
    .era-panel {{ position: relative; overflow: hidden; }}
    .era-panel img {{
      width: 100%; height: 100%; object-fit: cover;
    }}
    .era-1999 img {{ object-position: center 42%; filter: contrast(1.06) saturate(1.18) brightness(0.92); }}
    .era-2026 img {{ object-position: center 22%; filter: contrast(1.12) saturate(0.85) brightness(0.82); }}
    .era-scrim {{
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(6,8,14,0.55) 0%, transparent 35%, rgba(6,8,14,0.92) 100%);
    }}
    .era-badge {{
      position: absolute; top: 34px; padding: 10px 22px; border-radius: 8px;
      font-family: 'BarlowCond', sans-serif; font-size: 32px; font-weight: 800; letter-spacing: 0.04em; z-index: 5;
    }}
    .badge-99 {{ left: 52px; background: #F59E0B; color: #06080E; box-shadow: 0 10px 24px rgba(245,158,11,0.35); }}
    .badge-26 {{ right: 52px; background: #DC2626; color: #FFFFFF; box-shadow: 0 10px 24px rgba(220,38,38,0.45); }}
    .arrow-bridge {{
      position: absolute; top: 245px; left: 50%; transform: translate(-50%, -50%);
      z-index: 12; display: flex; align-items: center; gap: 14px;
      padding: 16px 34px; border-radius: 999px;
      background: rgba(6, 8, 14, 0.94); border: 3px solid #F59E0B;
      box-shadow: 0 18px 46px rgba(0,0,0,0.85);
      font-family: 'AntonLocal', sans-serif; font-size: 54px; letter-spacing: 0.03em;
    }}
    .arrow-bridge .y99 {{ color: #FCD34D; }}
    .arrow-bridge .arr {{ color: #FFFFFF; }}
    .arrow-bridge .r19 {{ color: #EF4444; }}
    .bot-stage {{
      position: absolute; left: 0; right: 0; bottom: 0; height: 500px;
      background: linear-gradient(180deg, rgba(6,8,14,0.92) 0%, #070A12 22%, #090D18 100%);
      border-top: 3px solid rgba(245,158,11,0.35);
    }}
    .poch-cutout {{
      position: absolute; right: 0; bottom: 0; width: 690px; height: 500px; z-index: 9;
      overflow: hidden;
      -webkit-mask-image: linear-gradient(90deg, transparent 0%, black 28%, black 100%);
      mask-image: linear-gradient(90deg, transparent 0%, black 28%, black 100%);
    }}
    .poch-cutout img {{
      width: 100%; height: 100%; object-fit: cover; object-position: 62% 20%;
      filter: contrast(1.12) brightness(0.94);
    }}
    .q-block {{
      position: absolute; left: 64px; bottom: 52px; width: 1320px; z-index: 10;
    }}
    .q-meta {{
      display: flex; align-items: center; gap: 16px; margin-bottom: 18px;
    }}
    .q-sub {{
      font-family: 'JetMono', monospace; font-size: 21px; font-weight: 700;
      color: #FCA5A5; letter-spacing: 0.06em; text-transform: uppercase;
    }}
    .q-title {{
      font-family: 'AntonLocal', sans-serif; font-size: 132px; line-height: 0.98;
      color: #FFFFFF; text-transform: uppercase; text-shadow: 0 10px 30px rgba(0,0,0,0.95);
    }}
    .q-title .red {{ color: #EF4444; }}
    .q-title .gold {{ color: #FCD34D; }}
    </style></head><body><div class="canvas">
      <div class="top-strip">
        <div class="era-panel era-1999">
          <img src="{img_url('treble_1999.jpg')}" alt="">
          <div class="era-scrim"></div>
          <div class="era-badge badge-99">1999 • CÚ ĂN BA CAMP NOU</div>
        </div>
        <div class="era-panel era-2026">
          <img src="{img_url('mu_newcastle_3.jpg')}" alt="">
          <div class="era-scrim"></div>
          <div class="era-badge badge-26">2026 • THUA NEWCASTLE 1-2</div>
        </div>
      </div>
      <div class="arrow-bridge">
        <span class="y99">1999</span><span class="arr">→</span><span class="r19">HẠNG 19</span>
      </div>
      <div class="bot-stage"></div>
      <div class="poch-cutout">
        <img src="{img_url('mu_newcastle_1.jpg')}" alt="">
      </div>
      <div class="q-block">
        <div class="q-meta">
          <div class="dd-brand"><img src="{logo_url()}" alt=""><span>ĐIỂM ĐỌC</span></div>
          <div class="q-sub">PHÂN TÍCH TỪ ĐỈNH CAO TỚI KHỦNG HOẢNG</div>
        </div>
        <div class="q-title">VÌ SAO POCHETTINO<br><span class="red">BẤT LỰC</span> <span class="gold">TẠI MAN UTD?</span></div>
      </div>
    </div></body></html>"""


def html_b2() -> str:
    """Option B-2: Cận mặt Pochettino + Bảng xếp hạng Hạng 19 thu nhỏ + VÌ SAO BẤT LỰC?"""
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>{BASE_CSS}
    .bg-trophy {{
      position: absolute; left: -60px; top: 0; width: 780px; height: 1080px;
      object-fit: cover; object-position: center 20%;
      opacity: 0.22; filter: sepia(0.35) brightness(0.75);
      -webkit-mask-image: linear-gradient(90deg, black 10%, transparent 92%);
      mask-image: linear-gradient(90deg, black 10%, transparent 92%);
    }}
    .bg-poch {{
      position: absolute; right: 0; top: 0; width: 1120px; height: 1080px;
      object-fit: cover; object-position: 56% 18%;
      filter: contrast(1.12) saturate(0.86);
      -webkit-mask-image: linear-gradient(90deg, transparent 0%, rgba(0,0,0,0.45) 18%, black 42%, black 100%);
      mask-image: linear-gradient(90deg, transparent 0%, rgba(0,0,0,0.45) 18%, black 42%, black 100%);
    }}
    .scrim {{
      position: absolute; inset: 0;
      background: linear-gradient(90deg, rgba(6,8,14,0.97) 0%, rgba(6,8,14,0.88) 42%, rgba(6,8,14,0.22) 72%, rgba(6,8,14,0.08) 100%);
    }}
    .topbar {{
      position: absolute; top: 44px; left: 68px; right: 68px;
      display: flex; align-items: center; justify-content: space-between; z-index: 10;
    }}
    .route-pill {{
      padding: 12px 24px; border-radius: 10px;
      background: rgba(15, 23, 42, 0.9); border: 1px solid rgba(245, 158, 11, 0.45);
      font-family: 'BarlowCond', sans-serif; font-size: 32px; font-weight: 800; letter-spacing: 0.04em;
    }}
    .route-pill .g {{ color: #FCD34D; }}
    .route-pill .r {{ color: #EF4444; }}
    .left-col {{
      position: absolute; left: 68px; top: 150px; width: 880px; z-index: 10;
    }}
    .q-giant {{
      font-family: 'AntonLocal', sans-serif; font-size: 168px; line-height: 0.92;
      color: #FFFFFF; text-transform: uppercase; text-shadow: 0 12px 32px rgba(0,0,0,0.95);
    }}
    .q-giant .hot {{
      color: #EF4444; display: block; font-size: 184px;
      text-shadow: 0 0 42px rgba(239,68,68,0.4), 0 12px 32px rgba(0,0,0,0.95);
    }}
    .table-card {{
      margin-top: 34px; width: 760px; border-radius: 18px; overflow: hidden;
      background: rgba(11, 16, 28, 0.92);
      border: 1px solid rgba(148, 163, 184, 0.28);
      box-shadow: 0 24px 56px rgba(0,0,0,0.85);
    }}
    .t-head {{
      padding: 12px 24px; background: rgba(30, 41, 59, 0.9);
      font-family: 'JetMono', monospace; font-size: 18px; font-weight: 800; color: #94A3B8;
      display: flex; justify-content: space-between; letter-spacing: 0.06em;
    }}
    .t-row {{
      padding: 16px 24px; display: flex; align-items: center; justify-content: space-between;
      font-family: 'BarlowCond', sans-serif; font-size: 36px; font-weight: 700; color: #94A3B8;
      border-top: 1px solid rgba(148, 163, 184, 0.12);
    }}
    .t-row.danger {{
      background: linear-gradient(90deg, rgba(220,38,38,0.88) 0%, rgba(153,27,27,0.88) 100%);
      color: #FFFFFF; font-weight: 800; font-size: 42px;
      box-shadow: inset 6px 0 0 #FCD34D;
    }}
    .t-badge {{
      padding: 4px 14px; border-radius: 6px; background: #06080E; color: #FCD34D;
      font-family: 'JetMono', monospace; font-size: 20px; font-weight: 800;
    }}
    </style></head><body><div class="canvas">
      <img class="bg-trophy" src="{img_url('ucl_trophy_hands.jpg')}" alt="">
      <img class="bg-poch" src="{img_url('poch_tactics.jpg')}" alt="">
      <div class="scrim"></div>
      <div class="topbar">
        <div class="route-pill"><span class="g">TỪ CÚ ĂN BA 1999</span> → <span class="r">HẠNG 19 NGOẠI HẠNG ANH</span></div>
        <div class="dd-brand"><img src="{logo_url()}" alt=""><span>ĐIỂM ĐỌC</span></div>
      </div>
      <div class="left-col">
        <div class="q-giant">VÌ SAO<span class="hot">BẤT LỰC?</span></div>
        <div class="table-card">
          <div class="t-head"><span>BẢNG XẾP HẠNG NGOẠI HẠNG ANH</span><span>TRẠNG THÁI</span></div>
          <div class="t-row"><span>18. NHÓM TRỤ HẠNG SÁT VÁCH</span><span>ÁP LỰC LỚN</span></div>
          <div class="t-row danger"><span>19. MANCHESTER UNITED</span><span class="t-badge">11 TRẬN KHÔNG THẮNG</span></div>
          <div class="t-row"><span>20. NHÓM ĐÁY BẢNG XẾP HẠNG</span><span>BÁO ĐỘNG ĐỎ</span></div>
        </div>
      </div>
    </div></body></html>"""


def html_c1() -> str:
    """Option C-1: Tượng đài Holy Trinity bên trái nhìn sang Pochettino bên phải + DI SẢN HUY HOÀNG."""
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>{BASE_CSS}
    .bg-statue {{
      position: absolute; left: 0; top: 0; width: 1120px; height: 1080px;
      object-fit: cover; object-position: 38% 18%;
      filter: contrast(1.12) sepia(0.32) saturate(1.3) brightness(0.92);
    }}
    .bg-poch {{
      position: absolute; right: 0; top: 0; width: 1120px; height: 1080px;
      object-fit: cover; object-position: 62% 16%;
      filter: contrast(1.12) brightness(0.92);
      -webkit-mask-image: linear-gradient(90deg, transparent 0%, rgba(0,0,0,0.45) 22%, black 46%, black 100%);
      mask-image: linear-gradient(90deg, transparent 0%, rgba(0,0,0,0.45) 22%, black 46%, black 100%);
    }}
    .gold-glow {{
      position: absolute; left: 120px; top: 100px; width: 760px; height: 640px;
      background: radial-gradient(circle, rgba(245,158,11,0.36) 0%, transparent 65%);
      mix-blend-mode: screen; pointer-events: none;
    }}
    .bottom-scrim {{
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(6,8,14,0.32) 0%, transparent 32%, rgba(6,8,14,0.78) 65%, rgba(6,8,14,0.97) 100%),
                  linear-gradient(90deg, rgba(6,8,14,0.68) 0%, rgba(6,8,14,0.22) 55%, transparent 100%);
    }}
    .topbar {{
      position: absolute; top: 44px; left: 68px; right: 68px;
      display: flex; justify-content: space-between; align-items: center; z-index: 10;
    }}
    .legacy-badge {{
      padding: 11px 24px; border-radius: 999px;
      background: rgba(245, 158, 11, 0.94); color: #06080E;
      font-family: 'JetMono', monospace; font-size: 20px; font-weight: 800; letter-spacing: 0.06em;
      box-shadow: 0 10px 28px rgba(245,158,11,0.4);
    }}
    .hero-bot {{
      position: absolute; left: 68px; width: 1080px; bottom: 48px; z-index: 10;
    }}
    .h-gold {{
      font-family: 'AntonLocal', sans-serif; font-size: 132px; line-height: 0.96;
      color: #FCD34D; text-transform: uppercase;
      text-shadow: 0 12px 34px rgba(0,0,0,0.95);
    }}
    .h-white {{
      font-family: 'AntonLocal', sans-serif; font-size: 106px; line-height: 1.04;
      color: #FFFFFF; text-transform: uppercase; margin-top: 10px;
      text-shadow: 0 12px 34px rgba(0,0,0,0.95);
    }}
    .h-white .bar {{
      display: inline-block; padding: 6px 24px; background: #DC2626; border-radius: 10px;
      box-shadow: 0 12px 32px rgba(220,38,38,0.48);
    }}
    .h-poch-sub {{
      margin-top: 16px; font-family: 'JetMono', monospace; font-size: 28px; font-weight: 800;
      color: #E2E8F0; letter-spacing: 0.06em; text-transform: uppercase;
    }}
    </style></head><body><div class="canvas">
      <img class="bg-statue" src="{img_url('holy_trinity_statue.jpg')}" alt="">
      <img class="bg-poch" src="{img_url('mu_newcastle_1.jpg')}" alt="">
      <div class="gold-glow"></div>
      <div class="bottom-scrim"></div>
      <div class="topbar">
        <div class="legacy-badge">68 DANH HIỆU • 3 CÚP C1 • 20 VĐQG ANH</div>
        <div class="dd-brand"><img src="{logo_url()}" alt=""><span>ĐIỂM ĐỌC • HỒ SƠ DI SẢN</span></div>
      </div>
      <div class="hero-bot">
        <div class="h-gold">DI SẢN HUY HOÀNG</div>
        <div class="h-white"><span class="bar">& BÀI TOÁN SỐNG CÒN</span></div>
        <div class="h-poch-sub">THỬ THÁCH TỐI THƯỢNG CHO MAURICIO POCHETTINO</div>
      </div>
    </div></body></html>"""


def html_c2() -> str:
    """Option C-2: Poster 3 huyền thoại (Best - Sir Alex - Rooney) phủ ánh vàng trên Old Trafford + CÁI BÓNG QUÁ LỚN."""
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>{BASE_CSS}
    .ot-base {{
      position: absolute; inset: 0; width: 100%; height: 100%;
      object-fit: cover; object-position: center 45%;
      opacity: 0.28; filter: contrast(1.1) saturate(0.7);
    }}
    .legends-row {{
      position: absolute; top: 0; left: 0; width: 1460px; height: 740px;
      display: grid; grid-template-columns: 1fr 1.15fr 1fr; gap: 4px; z-index: 2;
      -webkit-mask-image: linear-gradient(180deg, black 55%, transparent 98%);
      mask-image: linear-gradient(180deg, black 55%, transparent 98%);
    }}
    .leg {{
      position: relative; overflow: hidden;
    }}
    .leg img {{
      width: 100%; height: 100%; object-fit: cover;
      filter: sepia(0.24) contrast(1.08) brightness(1.02) saturate(1.08);
    }}
    .leg-best img {{ object-position: center 14%; }}
    .leg-saf img {{ object-position: center 14%; }}
    .leg-roo img {{ object-position: center 12%; }}
    .poch-right {{
      position: absolute; right: 0; bottom: 0; width: 780px; height: 740px; z-index: 6;
      -webkit-mask-image: linear-gradient(90deg, transparent 0%, black 26%, black 100%),
                          linear-gradient(180deg, transparent 0%, black 22%, black 100%);
      -webkit-mask-composite: source-in;
    }}
    .poch-right img {{
      width: 100%; height: 100%; object-fit: cover; object-position: 54% 16%;
      filter: contrast(1.14) saturate(0.84) brightness(0.95);
    }}
    .scrim {{
      position: absolute; inset: 0; z-index: 7;
      background: linear-gradient(180deg, rgba(6,8,14,0.22) 0%, rgba(6,8,14,0.12) 40%, rgba(6,8,14,0.88) 74%, rgba(6,8,14,0.98) 100%),
                  linear-gradient(90deg, rgba(6,8,14,0.52) 0%, rgba(6,8,14,0.15) 55%, transparent 100%);
    }}
    .topbar {{
      position: absolute; top: 40px; left: 64px; right: 64px;
      display: flex; justify-content: space-between; align-items: center; z-index: 12;
    }}
    .top-pill {{
      padding: 10px 22px; border-radius: 8px;
      background: rgba(6,8,14,0.84); border: 1px solid rgba(252,211,77,0.6);
      color: #FCD34D; font-family: 'JetMono', monospace; font-size: 20px; font-weight: 800; letter-spacing: 0.06em;
    }}
    .bot-left {{
      position: absolute; left: 64px; bottom: 52px; width: 1200px; z-index: 12;
    }}
    .eye {{
      font-family: 'BarlowCond', sans-serif; font-size: 42px; font-weight: 800;
      color: #E2E8F0; letter-spacing: 0.04em; text-transform: uppercase; margin-bottom: 10px;
    }}
    .big-shadow {{
      font-family: 'AntonLocal', sans-serif; font-size: 152px; line-height: 0.94;
      color: #FFFFFF; text-transform: uppercase; text-shadow: 0 12px 34px rgba(0,0,0,0.96);
    }}
    .big-shadow .g {{ color: #FCD34D; }}
    .cta-bar {{
      margin-top: 22px; display: inline-block; padding: 14px 30px; border-radius: 10px;
      background: #DC2626; color: #FFFFFF;
      font-family: 'BarlowCond', sans-serif; font-size: 48px; font-weight: 800; letter-spacing: 0.03em;
      box-shadow: 0 14px 36px rgba(220,38,38,0.48);
    }}
    </style></head><body><div class="canvas">
      <img class="ot-base" src="{img_url('old_trafford_aerial.jpg')}" alt="">
      <div class="legends-row">
        <div class="leg leg-best"><img src="{img_url('george_best.jpg')}" alt=""></div>
        <div class="leg leg-saf"><img src="{img_url('sir_alex_ferguson.jpg')}" alt=""></div>
        <div class="leg leg-roo"><img src="{img_url('wayne_rooney.jpg')}" alt=""></div>
      </div>
      <div class="poch-right"><img src="{img_url('poch_tactics.jpg')}" alt=""></div>
      <div class="scrim"></div>
      <div class="topbar">
        <div class="top-pill">BEST • SIR ALEX • ROONEY → POCHETTINO</div>
        <div class="dd-brand"><img src="{logo_url()}" alt=""><span>ĐIỂM ĐỌC</span></div>
      </div>
      <div class="bot-left">
        <div class="eye">DI SẢN HUY HOÀNG CỦA MANCHESTER UNITED</div>
        <div class="big-shadow"><span class="g">CÁI BÓNG</span> QUÁ LỚN</div>
        <div class="cta-bar">BÀI TOÁN SỐNG CÒN CHO POCHETTINO</div>
      </div>
    </div></body></html>"""


SPECS = [
    ("Option A-1 | Đáy 105 năm + Biểu đồ rơi", "thumb_A1_empire_fall.jpg", html_a1),
    ("Option A-2 | Đế chế 20 cúp vs Khủng hoảng", "thumb_A2_trophy_vs_crisis.jpg", html_a2),
    ("Option B-1 | 1999 -> Hạng 19 + Vì sao bất lực", "thumb_B1_1999_to_19.jpg", html_b1),
    ("Option B-2 | BXH Hạng 19 + Vì sao bất lực", "thumb_B2_why_helpless.jpg", html_b2),
    ("Option C-1 | Di sản Holy Trinity & Pochettino", "thumb_C1_legacy_monument.jpg", html_c1),
    ("Option C-2 | Cái bóng huyền thoại & Bài toán", "thumb_C2_hall_of_fame_collage.jpg", html_c2),
]


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    QA_DIR.mkdir(parents=True, exist_ok=True)
    CACHE_DIR.mkdir(parents=True, exist_ok=True)

    rendered = []
    js_errors = []
    broken_total = 0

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
            broken_total += len(broken)
            assert not broken, f"Ảnh lỗi trong {fname}: {broken}"

            out_jpg = OUT_DIR / fname
            page.screenshot(path=str(out_jpg), type="jpeg", quality=92)
            with Image.open(out_jpg) as im:
                assert im.size == (1920, 1080), f"Kích thước sai {fname}: {im.size}"
            print(f"[ok] {label} -> {out_jpg.name} ({out_jpg.stat().st_size // 1024} KB)")
            rendered.append((label, out_jpg))

        browser.close()

    assert not js_errors, f"Lỗi JS: {js_errors}"
    assert broken_total == 0

    # Ghép bảng xem trước 2 cột x 3 hàng có thanh nhãn riêng phía trên mỗi ảnh (không che góc ảnh)
    tw, th, bar_h = 960, 540, 44
    cell_h = th + bar_h
    sheet = Image.new("RGB", (tw * 2, cell_h * 3), (8, 12, 20))
    draw = ImageDraw.Draw(sheet)
    for idx, (label, jp) in enumerate(rendered):
        im = Image.open(jp).convert("RGB").resize((tw, th), Image.Resampling.LANCZOS)
        x = (idx % 2) * tw
        y = (idx // 2) * cell_h
        draw.rectangle([x, y, x + tw, y + bar_h], fill=(15, 23, 42))
        draw.text((x + 16, y + 14), label, fill=(252, 211, 77))
        sheet.paste(im, (x, y + bar_h))

    preview_p = QA_DIR / "thumbnails_custom_preview.jpg"
    sheet.save(preview_p, quality=90)
    print(f"[QA] Đã xuất bảng so sánh 6 ảnh: {preview_p}")


if __name__ == "__main__":
    main()
