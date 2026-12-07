#!/usr/bin/env python3
"""
Tạo bộ 3 ảnh Thumbnail 16:9 thiết kế HTML/CSS riêng biệt cho Bản Tin Tuần Weekly-07.12.2026,
bám sát 1-1 theo 3 Option tiêu đề Form mới trong outputs/Weekly-07.12.2026/mota.txt:
  - thumbnail_A.jpg (+ thumbnail.jpg): Thể thao tuần qua | Man City lộ hồ sơ 958 trang, Real hụt hơi & CAHN áp sát đỉnh V-League
  - thumbnail_B.jpg: Thể thao tuần qua | Arsenal hòa 4 trận liền, Man Utd vượt bão & TP.HCM chạm mốc 172 HCV
  - thumbnail_C.jpg: Thể thao tuần qua | F1 Verstappen hạ màn kịch tính, Betis thắng 6-5 & Phạm Văn Mách vô địch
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

DAY_DIR = ROOT / "outputs/Weekly-07.12.2026"
IMG_DIR = DAY_DIR / "images"
QA_DIR = DAY_DIR / "qa"
CACHE_DIR = Path(os.path.expanduser("~/Library/Caches/DiemDoc/custom_thumbs_weekly_07_12"))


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
    """Option A: Man City lộ hồ sơ 958 trang, Real hụt hơi & CAHN áp sát đỉnh V-League."""
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
    {BASE_CSS}
    .grid {{
      display: grid; grid-template-columns: 1120px 1fr; gap: 18px;
      width: 1920px; height: 1080px; padding: 20px;
      background: radial-gradient(circle at 20% 15%, rgba(0,229,255,0.16), transparent 55%), #050811;
    }}
    .hero {{
      position: relative; border-radius: 26px; overflow: hidden;
      border: 2px solid rgba(0, 229, 255, 0.45);
      box-shadow: 0 24px 64px rgba(0, 0, 0, 0.72);
    }}
    .hero img.bg {{
      width: 100%; height: 100%; object-fit: cover; object-position: center 35%;
      filter: contrast(1.08) saturate(1.12);
    }}
    .hero .scrim {{
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(6,9,17,0.78) 0%, rgba(6,9,17,0.16) 44%, rgba(6,9,17,0.95) 100%);
    }}
    .hero-top {{
      position: absolute; top: 28px; left: 30px; right: 30px; z-index: 6;
      display: flex; justify-content: space-between; align-items: center;
    }}
    .week-pill {{
      padding: 10px 22px; border-radius: 999px;
      background: linear-gradient(90deg, #00E5FF, #38BDF8);
      color: #030712; font-family: 'BarlowCond', sans-serif;
      font-size: 26px; font-weight: 800; letter-spacing: 0.06em; text-transform: uppercase;
    }}
    .dossier-card {{
      position: absolute; top: 104px; left: 30px; z-index: 6;
      display: flex; align-items: stretch; gap: 16px;
      padding: 16px 22px; border-radius: 18px;
      background: rgba(8, 13, 25, 0.88);
      border: 1px solid rgba(0, 229, 255, 0.45);
      backdrop-filter: blur(8px);
    }}
    .d-stat {{
      padding-right: 18px; border-right: 1px solid rgba(255,255,255,0.16);
    }}
    .d-stat:last-child {{ padding-right: 0; border-right: none; }}
    .d-num {{
      font-family: 'AntonLocal', sans-serif; font-size: 48px; line-height: 1; color: #00E5FF;
    }}
    .d-num.warn {{ color: #FACC15; }}
    .d-num.red {{ color: #FB7185; }}
    .d-lbl {{
      margin-top: 4px; font-family: 'JetMono', monospace; font-size: 16px; font-weight: 700; color: #CBD5E1;
    }}
    .hero-bot {{
      position: absolute; left: 32px; right: 32px; bottom: 28px; z-index: 6;
    }}
    .kicker {{
      font-family: 'BarlowCond', sans-serif; font-size: 30px; font-weight: 800;
      letter-spacing: 0.08em; color: #FACC15; text-transform: uppercase; margin-bottom: 6px;
    }}
    .title {{
      font-family: 'AntonLocal', sans-serif; font-size: 104px; line-height: 0.94;
      color: #FFFFFF; text-transform: uppercase; text-shadow: 0 8px 30px rgba(0,0,0,0.95);
    }}
    .title .c {{ color: #00E5FF; }}
    .title .y {{ color: #FACC15; }}
    .sub {{
      margin-top: 12px; font-size: 27px; font-weight: 700; color: #E2E8F0;
    }}
    .right {{
      display: grid; grid-template-rows: 1fr 1fr; gap: 18px;
    }}
    .side {{
      position: relative; border-radius: 24px; overflow: hidden;
      border: 2px solid rgba(255, 255, 255, 0.16);
      box-shadow: 0 18px 46px rgba(0,0,0,0.65);
    }}
    .side.top {{ border-color: rgba(251, 146, 60, 0.55); }}
    .side.bot {{ border-color: rgba(239, 68, 68, 0.55); }}
    .side img {{
      width: 100%; height: 100%; object-fit: cover; object-position: center 20%;
      filter: contrast(1.08) saturate(1.1);
    }}
    .side .shade {{
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(6,9,17,0.72) 0%, rgba(6,9,17,0.18) 46%, rgba(6,9,17,0.95) 100%);
    }}
    .side-top {{
      position: absolute; top: 22px; left: 24px; right: 24px; z-index: 6;
      display: flex; justify-content: space-between; align-items: center;
    }}
    .spill {{
      padding: 8px 18px; border-radius: 10px;
      font-family: 'BarlowCond', sans-serif; font-size: 24px; font-weight: 800; letter-spacing: 0.05em;
    }}
    .spill.or {{ background: #F59E0B; color: #030712; }}
    .spill.rd {{ background: #EF4444; color: #FFFFFF; }}
    .sbadge {{
      padding: 7px 14px; border-radius: 10px; background: rgba(8,12,22,0.86);
      border: 1px solid rgba(255,255,255,0.22);
      font-family: 'JetMono', monospace; font-size: 20px; font-weight: 800; color: #F8FAFC;
    }}
    .side-bot {{
      position: absolute; left: 24px; right: 24px; bottom: 24px; z-index: 6;
    }}
    .stitle {{
      font-family: 'AntonLocal', sans-serif; font-size: 64px; line-height: 0.96;
      color: #FFFFFF; text-transform: uppercase; text-shadow: 0 6px 20px rgba(0,0,0,0.95);
    }}
    .stitle .o {{ color: #FBBF24; }}
    .stitle .r {{ color: #FCA5A5; }}
    .ssub {{
      margin-top: 8px; font-size: 22px; font-weight: 700; color: #CBD5E1;
    }}
    </style></head><body><div class="canvas">
      <div class="grid">
        <div class="hero">
          <img class="bg" src="{img_url('Tin_01_1.jpg')}" alt="">
          <div class="scrim"></div>
          <div class="hero-top">
            <div class="dd-brand"><img src="{logo_url()}" alt=""><span>THỂ THAO TUẦN QUA</span></div>
            <div class="week-pill">TUẦN 30/11 – 06/12</div>
          </div>
          <div class="dossier-card">
            <div class="d-stat"><div class="d-num">958</div><div class="d-lbl">TRANG HỒ SƠ</div></div>
            <div class="d-stat"><div class="d-num warn">114/115</div><div class="d-lbl">KẾT LUẬN VI PHẠM</div></div>
            <div class="d-stat"><div class="d-num red">-60 Đ</div><div class="d-lbl">NGUY CƠ ÁN PHẠT</div></div>
          </div>
          <div class="hero-bot">
            <div class="kicker">RÚNG ĐỘNG NGOẠI HẠNG ANH</div>
            <div class="title">MAN CITY LỘ<br><span class="c">HỒ SƠ 958 TRANG</span></div>
            <div class="sub">Phanh phui kế hoạch tài trợ ~920 triệu bảng từ 2009–2018</div>
          </div>
        </div>
        <div class="right">
          <div class="side top">
            <img src="{img_url('Tin_05_1.jpg')}" alt="">
            <div class="shade"></div>
            <div class="side-top">
              <div class="spill or">LA LIGA • SAN MAMÉS</div>
              <div class="sbadge">KÉM BARCA 8 ĐIỂM</div>
            </div>
            <div class="side-bot">
              <div class="stitle">REAL MADRID <span class="o">HỤT HƠI</span></div>
              <div class="ssub">Thẻ đỏ Tchouaméni khiến Real hòa Athletic Club 1-1</div>
            </div>
          </div>
          <div class="side bot">
            <img src="{img_url('Tin_16_1.jpg')}" alt="">
            <div class="shade"></div>
            <div class="side-top">
              <div class="spill rd">V-LEAGUE VÒNG 10</div>
              <div class="sbadge">18 ĐIỂM • TOP 3</div>
            </div>
            <div class="side-bot">
              <div class="stitle">CAHN <span class="r">ÁP SÁT ĐỈNH</span></div>
              <div class="ssub">Thắng Ninh Bình 1-0 nhưng Quang Hải dính chấn thương</div>
            </div>
          </div>
        </div>
      </div>
    </div></body></html>"""


def html_option_b() -> str:
    """Option B: Arsenal hòa 4 trận liền, Man Utd vượt bão & TP.HCM chạm mốc 172 HCV."""
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
    {BASE_CSS}
    .wrap {{
      width: 1920px; height: 1080px; padding: 22px;
      display: flex; flex-direction: column; gap: 16px;
      background: linear-gradient(135deg, #070B14 0%, #0D1425 55%, #060911 100%);
    }}
    .topbar {{
      height: 84px; padding: 0 26px; border-radius: 20px;
      background: rgba(15, 23, 42, 0.90);
      border: 1.5px solid rgba(0, 229, 255, 0.38);
      display: flex; align-items: center; justify-content: space-between;
    }}
    .top-mid {{
      font-family: 'BarlowCond', sans-serif; font-size: 38px; font-weight: 800;
      letter-spacing: 0.06em; text-transform: uppercase; color: #FACC15;
    }}
    .top-date {{
      padding: 8px 18px; border-radius: 10px;
      background: rgba(0,229,255,0.14); border: 1px solid rgba(0,229,255,0.45);
      font-family: 'JetMono', monospace; font-size: 20px; font-weight: 800; color: #00E5FF;
    }}
    .cols {{
      flex: 1; display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px;
    }}
    .col {{
      position: relative; border-radius: 24px; overflow: hidden;
      border: 2px solid rgba(255,255,255,0.18);
      box-shadow: 0 22px 50px rgba(0,0,0,0.68);
    }}
    .col.c1 {{ border-color: rgba(248, 113, 113, 0.55); }}
    .col.c2 {{ border-color: rgba(250, 204, 21, 0.65); }}
    .col.c3 {{ border-color: rgba(0, 229, 255, 0.60); }}
    .col img {{
      width: 100%; height: 100%; object-fit: cover; object-position: center 22%;
      filter: contrast(1.08) saturate(1.1);
    }}
    .col .scrim {{
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(6,9,17,0.75) 0%, rgba(6,9,17,0.10) 42%, rgba(6,9,17,0.97) 100%);
    }}
    .col-top {{
      position: absolute; top: 22px; left: 22px; right: 22px; z-index: 6;
      display: flex; justify-content: space-between; align-items: center;
    }}
    .tag {{
      padding: 8px 16px; border-radius: 10px;
      font-family: 'BarlowCond', sans-serif; font-size: 23px; font-weight: 800; letter-spacing: 0.05em;
    }}
    .tag.r {{ background: #EF4444; color: #FFFFFF; }}
    .tag.y {{ background: #FACC15; color: #030712; }}
    .tag.c {{ background: #00E5FF; color: #030712; }}
    .col-bot {{
      position: absolute; left: 24px; right: 24px; bottom: 24px; z-index: 6;
    }}
    .big-num {{
      font-family: 'AntonLocal', sans-serif; font-size: 62px; line-height: 1;
      margin-bottom: 6px;
    }}
    .big-num.r {{ color: #FCA5A5; }}
    .big-num.y {{ color: #FACC15; }}
    .big-num.c {{ color: #00E5FF; }}
    .ctitle {{
      font-family: 'AntonLocal', sans-serif; font-size: 68px; line-height: 0.96;
      color: #FFFFFF; text-transform: uppercase; text-shadow: 0 6px 22px rgba(0,0,0,0.95);
    }}
    .csub {{
      margin-top: 10px; font-size: 22px; font-weight: 700; color: #E2E8F0; line-height: 1.3;
    }}
    .medal-bars {{
      margin-top: 14px; padding: 12px 14px; border-radius: 14px;
      background: rgba(8,12,22,0.88); border: 1px solid rgba(0,229,255,0.35);
      display: flex; flex-direction: column; gap: 6px;
    }}
    .mbar {{
      display: flex; justify-content: space-between; font-family: 'JetMono', monospace;
      font-size: 18px; font-weight: 800;
    }}
    </style></head><body><div class="canvas">
      <div class="wrap">
        <div class="topbar">
          <div class="dd-brand"><img src="{logo_url()}" alt=""><span>THỂ THAO TUẦN QUA</span></div>
          <div class="top-mid">3 TÂM ĐIỂM RÚNG ĐỘNG TUẦN 30/11 – 06/12</div>
          <div class="top-date">CẬP NHẬT 07.12.2026</div>
        </div>
        <div class="cols">
          <div class="col c1">
            <img src="{img_url('Tin_03_1.jpg')}" style="object-position: center 15%;" alt="">
            <div class="scrim"></div>
            <div class="col-top"><div class="tag r">NGOẠI HẠNG ANH</div></div>
            <div class="col-bot">
              <div class="big-num r">4 TRẬN HÒA LIỀN</div>
              <div class="ctitle">ARSENAL<br>CHỮNG LẠI</div>
              <div class="csub">Gabriel gỡ hòa 1-1 phút 74 trước Spurs, vẫn giữ ngôi đầu</div>
            </div>
          </div>
          <div class="col c2">
            <img src="{img_url('Tin_02_1.jpg')}" style="object-position: center 28%;" alt="">
            <div class="scrim"></div>
            <div class="col-top"><div class="tag y">HOÃN 95 PHÚT</div></div>
            <div class="col-bot">
              <div class="big-num y">THẮNG 3-1</div>
              <div class="ctitle">MAN UTD<br>VƯỢT BÃO</div>
              <div class="csub">CĐV chặn xe Carrington, Pochettino thắng trận đầu tay</div>
            </div>
          </div>
          <div class="col c3">
            <img src="{img_url('Tin_22_2.jpg')}" style="object-position: 42% 16%;" alt="">
            <div class="scrim"></div>
            <div class="col-top"><div class="tag c">ĐẠI HỘI 2026</div></div>
            <div class="col-bot">
              <div class="big-num c">172 HCV</div>
              <div class="ctitle">TP.HCM<br>BỨT PHÁ</div>
              <div class="medal-bars">
                <div class="mbar" style="color:#00E5FF;"><span>1. TP.HCM</span><span>172 HCV</span></div>
                <div class="mbar" style="color:#FACC15;"><span>2. HÀ NỘI</span><span>142 HCV</span></div>
                <div class="mbar" style="color:#94A3B8;"><span>3. QUÂN ĐỘI</span><span>69 HCV</span></div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div></body></html>"""


def html_option_c() -> str:
    """Option C: F1 Verstappen hạ màn kịch tính, Betis thắng 6-5 & Phạm Văn Mách vô địch."""
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
    {BASE_CSS}
    .canvas {{
      background: radial-gradient(circle at 25% 20%, rgba(239,68,68,0.22), transparent 55%), #050811;
    }}
    .left-panel {{
      position: absolute; top: 0; left: 0; bottom: 0; width: 1180px; overflow: hidden;
      clip-path: polygon(0 0, 100% 0, 88% 100%, 0 100%);
    }}
    .left-panel img {{
      width: 100%; height: 100%; object-fit: cover; object-position: center 16%;
      filter: contrast(1.08) saturate(1.12);
    }}
    .left-scrim {{
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(6,9,17,0.74) 0%, rgba(6,9,17,0.12) 45%, rgba(6,9,17,0.96) 100%);
    }}
    .diag-line {{
      position: absolute; top: 0; bottom: 0; left: 1108px; width: 10px; z-index: 8;
      background: linear-gradient(180deg, #00E5FF, #F59E0B, #EF4444);
      transform: skewX(-7.4deg);
      box-shadow: 0 0 28px rgba(0, 229, 255, 0.7);
    }}
    .left-top {{
      position: absolute; top: 32px; left: 36px; z-index: 9;
      display: flex; align-items: center; gap: 14px;
    }}
    .f1-pill {{
      padding: 10px 20px; border-radius: 10px; background: #EF4444; color: #FFFFFF;
      font-family: 'BarlowCond', sans-serif; font-size: 26px; font-weight: 800; letter-spacing: 0.06em;
    }}
    .left-bot {{
      position: absolute; left: 40px; right: 215px; bottom: 38px; z-index: 9;
    }}
    .lkick {{
      font-family: 'BarlowCond', sans-serif; font-size: 30px; font-weight: 800;
      color: #00E5FF; letter-spacing: 0.06em; text-transform: uppercase;
    }}
    .ltitle {{
      margin-top: 6px; font-family: 'AntonLocal', sans-serif; font-size: 94px; line-height: 0.94;
      color: #FFFFFF; text-transform: uppercase; text-shadow: 0 8px 28px rgba(0,0,0,0.95);
    }}
    .ltitle .y {{ color: #FACC15; }}
    .lsub {{
      margin-top: 12px; font-size: 27px; font-weight: 700; color: #E2E8F0;
    }}
    .right-zone {{
      position: absolute; top: 24px; right: 24px; bottom: 24px; left: 1090px; z-index: 5;
      display: flex; flex-direction: column; gap: 18px; padding-left: 72px;
    }}
    .rcard {{
      position: relative; flex: 1; border-radius: 24px; overflow: hidden;
      border: 2px solid rgba(255,255,255,0.18);
      box-shadow: 0 20px 46px rgba(0,0,0,0.68);
    }}
    .rcard.g {{ border-color: rgba(34, 197, 94, 0.55); }}
    .rcard.y {{ border-color: rgba(250, 204, 21, 0.65); }}
    .rcard img {{
      width: 100%; height: 100%; object-fit: cover; object-position: center 16%;
    }}
    .rcard .shade {{
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(6,9,17,0.70) 0%, rgba(6,9,17,0.14) 42%, rgba(6,9,17,0.96) 100%);
    }}
    .rtop {{
      position: absolute; top: 20px; left: 22px; right: 22px; z-index: 6;
      display: flex; justify-content: space-between; align-items: center;
    }}
    .rpill {{
      padding: 7px 16px; border-radius: 10px;
      font-family: 'BarlowCond', sans-serif; font-size: 23px; font-weight: 800;
    }}
    .rpill.g {{ background: #22C55E; color: #030712; }}
    .rpill.y {{ background: #FACC15; color: #030712; }}
    .rtag {{
      padding: 6px 14px; border-radius: 10px; background: rgba(8,12,22,0.86);
      border: 1px solid rgba(255,255,255,0.22);
      font-family: 'JetMono', monospace; font-size: 19px; font-weight: 800; color: #F8FAFC;
    }}
    .rbot {{
      position: absolute; left: 24px; right: 24px; bottom: 22px; z-index: 6;
    }}
    .rtitle {{
      font-family: 'AntonLocal', sans-serif; font-size: 56px; line-height: 0.98;
      color: #FFFFFF; text-transform: uppercase; text-shadow: 0 6px 20px rgba(0,0,0,0.95);
    }}
    .rtitle .g {{ color: #4ADE80; }}
    .rtitle .y {{ color: #FACC15; }}
    .rsub {{
      margin-top: 8px; font-size: 21px; font-weight: 700; color: #CBD5E1;
    }}
    </style></head><body><div class="canvas">
      <div class="left-panel">
        <img src="{img_url('Tin_11_1.jpg')}" alt="">
        <div class="left-scrim"></div>
      </div>
      <div class="diag-line"></div>
      <div class="left-top">
        <div class="dd-brand"><img src="{logo_url()}" alt=""><span>THỂ THAO TUẦN QUA</span></div>
        <div class="f1-pill">F1 GP ABU DHABI 2026</div>
      </div>
      <div class="left-bot">
        <div class="lkick">VƯỢT MẶT Ở VÒNG ÁP CHÓT • MERCEDES VÔ ĐỊCH</div>
        <div class="ltitle">VERSTAPPEN<br><span class="y">HẠ MÀN KỊCH TÍNH</span></div>
        <div class="lsub">Thắng Piastri vòng cuối, Red Bull vượt McLaren đúng 1 điểm</div>
      </div>
      <div class="right-zone">
        <div class="rcard g">
          <img src="{img_url('Tin_06_1.jpg')}" alt="">
          <div class="shade"></div>
          <div class="rtop">
            <div class="rpill g">LA LIGA • 11 BÀN THẮNG</div>
            <div class="rtag">PHÚT 90+9</div>
          </div>
          <div class="rbot">
            <div class="rtitle">BETIS THẮNG <span class="g">6-5</span></div>
            <div class="rsub">Màn rượt đuổi điên rồ trên sân Atlético Madrid</div>
          </div>
        </div>
        <div class="rcard y">
          <img src="{img_url('Tin_24_2.jpg')}" alt="">
          <div class="shade"></div>
          <div class="rtop">
            <div class="rpill y">THỂ HÌNH THẾ GIỚI</div>
            <div class="rtag">TUỔI 50</div>
          </div>
          <div class="rbot">
            <div class="rtitle">PHẠM VĂN MÁCH<br><span class="y">VÔ ĐỊCH LẦN 8</span></div>
            <div class="rsub">Giành HCV hạng 55kg nam tại Lào sau 25 năm</div>
          </div>
        </div>
      </div>
    </div></body></html>"""


SPECS = [
    ("Option A | Thể thao tuần qua | Man City lộ hồ sơ 958 trang, Real hụt hơi & CAHN áp sát đỉnh V-League", "thumbnail_A.jpg", html_option_a),
    ("Option B | Thể thao tuần qua | Arsenal hòa 4 trận liền, Man Utd vượt bão & TP.HCM chạm mốc 172 HCV", "thumbnail_B.jpg", html_option_b),
    ("Option C | Thể thao tuần qua | F1 Verstappen hạ màn kịch tính, Betis thắng 6-5 & Phạm Văn Mách vô địch", "thumbnail_C.jpg", html_option_c),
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
    pil_font = ImageFont.truetype(str(font_path), 20)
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

    preview_p = QA_DIR / "thumbnails_preview_weekly_07_12.jpg"
    sheet.save(preview_p, quality=90)
    print(f"[QA] Đã xuất bảng so sánh 3 ảnh: {preview_p}")


if __name__ == "__main__":
    main()
