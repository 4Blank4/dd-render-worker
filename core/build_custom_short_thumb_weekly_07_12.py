#!/usr/bin/env python3
"""
Thiết kế ảnh bìa dọc 9:16 (`1080x1920`) bằng HTML/CSS riêng cho Short Tin Nhanh Tuần Weekly-07.12.2026,
bám sát 1-1 Tiêu đề:
  "Thể thao tuần qua | Hồ sơ 958 trang Man City, F1 hạ màn & TP.HCM 172 HCV | Điểm Đọc #Shorts"
Ghi đè `outputs/Weekly-07.12.2026/shorts/Short_Tin_Nhanh_Tuan_07_12_thumbnail.jpg`.
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "core/diemdoc"))

import paths  # noqa: E402

DAY_DIR = ROOT / "outputs/Weekly-07.12.2026"
IMG_DIR = DAY_DIR / "images"
OUT_PATH = DAY_DIR / "shorts/Short_Tin_Nhanh_Tuan_07_12_thumbnail.jpg"
CACHE_DIR = Path(os.path.expanduser("~/Library/Caches/DiemDoc/custom_short_thumb_weekly_07_12"))
CHROME_BIN = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def _stage(src: Path, dst_name: str) -> str:
    assert src.exists(), f"Thiếu tệp nguồn: {src}"
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    dst = CACHE_DIR / dst_name
    if not dst.exists() or dst.stat().st_size != src.stat().st_size:
        shutil.copyfile(src, dst)
    return paths.file_url(str(dst.resolve()))


def img_url(name: str) -> str:
    return _stage(IMG_DIR / name, name)


def logo_url() -> str:
    return _stage(ROOT / "assets/logo/diem-doc-logo-1.png", "diem-doc-logo-1.png")


def _font_url(rel: str) -> str:
    return _stage(ROOT / "assets/fonts" / rel, Path(rel).name)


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


def build_html() -> str:
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    html, body {{
      width: 1080px; height: 1920px; overflow: hidden;
      background: #050811; color: #F8FAFC;
      font-family: 'BeVietnam', sans-serif;
      -webkit-font-smoothing: antialiased;
    }}
    {font_css()}
    .canvas {{
      position: relative; width: 1080px; height: 1920px; overflow: hidden;
      background: radial-gradient(circle at 30% 25%, #0e1d38 0%, #050811 70%);
    }}
    /* Top hero photo zone */
    .hero-photo {{
      position: absolute; top: 88px; left: 0; width: 1080px; height: 790px;
      object-fit: cover; object-position: 50% 22%;
      filter: contrast(1.09) brightness(0.92);
    }}
    .hero-scrim {{
      position: absolute; top: 0; left: 0; width: 1080px; height: 960px;
      background:
        linear-gradient(180deg, #050811 0%, rgba(5,8,17,0.88) 9%, rgba(5,8,17,0.18) 28%, rgba(5,8,17,0.34) 55%, rgba(5,8,17,0.96) 86%, #050811 100%),
        linear-gradient(90deg, rgba(5,8,17,0.72) 0%, rgba(5,8,17,0.22) 60%, transparent 100%);
    }}
    .cyan-glow {{
      position: absolute; left: -120px; top: 380px; width: 900px; height: 560px;
      background: radial-gradient(circle, rgba(0,229,255,0.22) 0%, transparent 66%);
      pointer-events: none;
    }}
    /* Safe zone topbar */
    .topbar {{
      position: absolute; top: 106px; left: 48px; right: 48px;
      display: flex; align-items: center; justify-content: space-between; z-index: 12;
    }}
    .dd-brand {{
      display: inline-flex; align-items: center; gap: 12px;
      padding: 10px 22px 10px 12px; border-radius: 999px;
      background: rgba(8, 12, 22, 0.92);
      border: 1.5px solid rgba(0, 229, 255, 0.58);
      box-shadow: 0 10px 26px rgba(0,0,0,0.55);
    }}
    .dd-brand img {{ width: 38px; height: 38px; border-radius: 50%; object-fit: cover; }}
    .dd-brand span {{
      font-family: 'JetMono', monospace; font-size: 19px; font-weight: 800;
      letter-spacing: 0.06em; color: #F8FAFC;
    }}
    .count-pill {{
      padding: 11px 22px; border-radius: 12px;
      background: #00E5FF; color: #050811;
      font-family: 'JetMono', monospace; font-size: 20px; font-weight: 900;
      letter-spacing: 0.06em; box-shadow: 0 10px 28px rgba(0,229,255,0.42);
    }}
    /* Dossier floating stat badge */
    .dossier-stamp {{
      position: absolute; right: 48px; top: 206px; width: 292px;
      padding: 16px 18px; border-radius: 18px;
      background: rgba(8, 12, 24, 0.92);
      border: 2px solid #EF4444;
      box-shadow: 0 18px 40px rgba(0,0,0,0.75);
      z-index: 13;
    }}
    .dossier-stamp .st-k {{
      font-family: 'JetMono', monospace; font-size: 14px; font-weight: 800;
      color: #FCA5A5; letter-spacing: 0.06em; margin-bottom: 4px;
    }}
    .dossier-stamp .st-big {{
      font-family: 'AntonLocal', sans-serif; font-size: 54px; line-height: 1.0;
      color: #FFFFFF;
    }}
    .dossier-stamp .st-big span {{ color: #EF4444; }}
    .dossier-stamp .st-sub {{
      font-family: 'BeVietnam', sans-serif; font-size: 16px; font-weight: 700;
      color: #CBD5E1; margin-top: 4px;
    }}
    /* Main Top Headline */
    .mid-headline {{
      position: absolute; left: 48px; right: 112px; top: 470px; z-index: 14;
    }}
    .kicker-pill {{
      display: inline-flex; align-items: center; gap: 10px;
      padding: 9px 18px; border-radius: 10px;
      background: rgba(239, 68, 68, 0.25); border: 1.5px solid #EF4444;
      color: #FECACA; font-family: 'JetMono', monospace;
      font-size: 20px; font-weight: 800; letter-spacing: 0.05em; margin-bottom: 12px;
    }}
    .kicker-pill b {{ color: #FACC15; }}
    .hero-big {{
      font-family: 'AntonLocal', sans-serif; font-size: 116px; line-height: 0.95;
      color: #FFFFFF; text-transform: uppercase;
      text-shadow: 0 10px 32px rgba(0,0,0,0.95);
    }}
    .hero-big .cyan {{ color: #00E5FF; }}
    .hero-big .red {{ color: #EF4444; }}
    .hero-sub {{
      margin-top: 14px; display: inline-flex; align-items: center; gap: 12px;
      padding: 10px 20px; border-radius: 12px;
      background: rgba(15, 23, 42, 0.92); border: 1px solid rgba(0,229,255,0.36);
      font-family: 'BeVietnam', sans-serif; font-size: 22px; font-weight: 700; color: #E2E8F0;
    }}
    .hero-sub b {{ color: #FACC15; }}

    /* Safe middle-lower visual cards: y=910 -> y=1520, right=112px */
    .duo-grid {{
      position: absolute; left: 48px; right: 112px; top: 910px; height: 615px;
      display: grid; grid-template-rows: 1fr 1fr; gap: 22px; z-index: 15;
    }}
    .dcard {{
      position: relative; border-radius: 22px; overflow: hidden;
      border: 2px solid rgba(255,255,255,0.22);
      background: #0B1324; box-shadow: 0 22px 46px rgba(0,0,0,0.75);
    }}
    .dcard.f1 {{ border-color: rgba(0, 229, 255, 0.78); }}
    .dcard.gold {{ border-color: rgba(250, 204, 21, 0.80); }}
    .dcard img {{
      width: 100%; height: 100%; object-fit: cover; filter: brightness(1.04) contrast(1.06);
    }}
    .dcard .shade {{
      position: absolute; inset: 0;
      background: linear-gradient(90deg, rgba(5,8,17,0.96) 0%, rgba(5,8,17,0.78) 54%, rgba(5,8,17,0.16) 88%, transparent 100%);
    }}
    .dcard-content {{
      position: absolute; left: 26px; top: 22px; bottom: 22px; width: 570px;
      display: flex; flex-direction: column; justify-content: space-between; z-index: 4;
    }}
    .dtag {{
      align-self: flex-start; padding: 7px 15px; border-radius: 8px;
      font-family: 'JetMono', monospace; font-size: 16px; font-weight: 800; letter-spacing: 0.05em;
    }}
    .dtag.c {{ background: #00E5FF; color: #050811; }}
    .dtag.g {{ background: #FACC15; color: #050811; }}
    .dtitle {{
      font-family: 'AntonLocal', sans-serif; font-size: 64px; line-height: 0.96;
      color: #FFFFFF; text-transform: uppercase;
      text-shadow: 0 8px 24px rgba(0,0,0,0.92);
    }}
    .dtitle .c {{ color: #00E5FF; }}
    .dtitle .g {{ color: #FACC15; }}
    .medal-bars {{
      display: flex; align-items: center; gap: 14px;
      font-family: 'JetMono', monospace; font-size: 19px; font-weight: 800; color: #E2E8F0;
    }}
    .m-pill {{
      padding: 6px 12px; border-radius: 8px; background: rgba(250,204,21,0.18);
      border: 1px solid rgba(250,204,21,0.55); color: #FDE047;
    }}
    .m-pill.hcm {{ background: rgba(0,229,255,0.18); border-color: rgba(0,229,255,0.6); color: #67E8F9; }}

    .footer-pill {{
      position: absolute; left: 48px; right: 112px; top: 1550px; height: 58px;
      border-radius: 14px; background: rgba(11, 20, 38, 0.94);
      border: 1px solid rgba(0, 229, 255, 0.50);
      display: flex; align-items: center; justify-content: center;
      font-family: 'JetMono', monospace; font-size: 18px; font-weight: 800;
      color: #67E8F9; letter-spacing: 0.04em; z-index: 15;
    }}
    </style></head><body><div class="canvas">
      <img class="hero-photo" src="{img_url('Tin_01_1.jpg')}" alt="">
      <div class="hero-scrim"></div>
      <div class="cyan-glow"></div>

      <div class="topbar">
        <div class="dd-brand"><img src="{logo_url()}" alt=""><span>THỂ THAO TUẦN QUA • 07/12</span></div>
        <div class="count-pill">25 TIN NÓNG</div>
      </div>

      <div class="dossier-stamp">
        <div class="st-k">PHÁN QUYẾT ĐỘC LẬP</div>
        <div class="st-big">114<span>/115</span></div>
        <div class="st-sub">NGUY CƠ TRỪ TỚI 60 ĐIỂM</div>
      </div>

      <div class="mid-headline">
        <div class="kicker-pill">MAN CITY • HỒ SƠ <b>958 TRANG</b></div>
        <div class="hero-big"><span class="cyan">HỒ SƠ 958 TRANG</span><br>CHẤN ĐỘNG <span class="red">MAN CITY</span></div>
        <div class="hero-sub"><span>Kế hoạch 920 triệu bảng &amp;</span> <b>ÁN PHẠT NẶNG CHỜ SẴN</b></div>
      </div>

      <div class="duo-grid">
        <div class="dcard f1">
          <img src="{img_url('Tin_11_1.jpg')}" style="object-position: 62% 28%;" alt="">
          <div class="shade"></div>
          <div class="dcard-content">
            <div class="dtag c">F1 GP ABU DHABI • VÒNG ÁP CHÓT</div>
            <div class="dtitle" style="font-size: 56px;"><span class="c">F1 HẠ MÀN:</span> VERSTAPPEN<br>MERCEDES <span class="c">VÔ ĐỊCH 2026</span></div>
            <div class="medal-bars">
              <span>Vượt Piastri vòng áp chót • Antonelli hạng 3</span>
            </div>
          </div>
        </div>

        <div class="dcard gold">
          <img src="{img_url('Tin_20_1.jpg')}" style="object-position: 82% 18%;" alt="">
          <div class="shade"></div>
          <div class="dcard-content">
            <div class="dtag g">ĐẠI HỘI TDTT TOÀN QUỐC 2026</div>
            <div class="dtitle" style="font-size: 62px;">ĐOÀN <span class="g">TP.HCM</span><br>CHẠM MỐC <span class="g">172 HCV</span></div>
            <div class="medal-bars">
              <span class="m-pill hcm">1. TP.HCM: 172 HCV</span>
              <span class="m-pill">2. HÀ NỘI: 142 HCV</span>
            </div>
          </div>
        </div>
      </div>

      <div class="footer-pill">MAN UTD 95' • BETIS 6-5 ATLETICO • PHẠM VĂN MÁCH VÔ ĐỊCH LẦN 8</div>
    </div></body></html>"""


def main() -> None:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    html_path = CACHE_DIR / "short_thumb_weekly_07_12.html"
    tmp_png = CACHE_DIR / "short_thumb_weekly_07_12.png"
    tmp_jpg = CACHE_DIR / "Short_Tin_Nhanh_Tuan_07_12_thumbnail.jpg"
    html_path.write_text(build_html(), encoding="utf-8")

    cmd = [
        CHROME_BIN,
        "--headless=new",
        "--no-sandbox",
        "--disable-gpu",
        "--window-size=1080,1920",
        "--hide-scrollbars",
        "--allow-file-access-from-files",
        "--virtual-time-budget=2000",
        f"--screenshot={tmp_png}",
        paths.file_url(str(html_path)),
    ]
    subprocess.run(cmd, check=True, timeout=30, capture_output=True)
    with Image.open(tmp_png) as im:
        assert im.size == (1080, 1920), f"Kích thước sai: {im.size}"
        im.convert("RGB").save(tmp_jpg, "JPEG", quality=92)

    shutil.copyfile(tmp_jpg, OUT_PATH)
    print(f"[ok] Đã xuất Thumbnail 9:16 riêng theo Tiêu đề: {OUT_PATH} ({OUT_PATH.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
