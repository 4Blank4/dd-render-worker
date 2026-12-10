#!/usr/bin/env python3
"""
Tạo ảnh Thumbnail dọc 9:16 (1080x1920) thiết kế HTML/CSS riêng biệt cho Video Short Tin Nhanh 10.12.2026,
bám sát 1-1 với Tiêu đề SEO:
  "Tin nhanh 10/12: Mbappé hạ Arsenal, Liverpool thua sốc & Man Utd đổi chủ? | Điểm Đọc #Shorts"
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

DAY_DIR = ROOT / "outputs/10.12.2026"
IMG_DIR = DAY_DIR / "images"
SHORTS_DIR = DAY_DIR / "shorts"
OUT_THUMB = SHORTS_DIR / "Short_Tin_Nhanh_24_Tin_thumbnail.jpg"
CACHE_DIR = Path(os.path.expanduser("~/Library/Caches/DiemDoc/custom_short_thumb_10_12"))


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


def build_html() -> str:
    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<style>
@font-face {{
  font-family: 'AntonLocal';
  src: url('{_font_url("Anton/Anton-Regular.ttf")}') format('truetype');
  font-weight: 400; font-style: normal;
}}
@font-face {{
  font-family: 'BarlowCond';
  src: url('{_font_url("Barlow_Condensed/BarlowCondensed-ExtraBold.ttf")}') format('truetype');
  font-weight: 800; font-style: normal;
}}
@font-face {{
  font-family: 'BeVietnam';
  src: url('{_font_url("Be_Vietnam_Pro/BeVietnamPro-Bold.ttf")}') format('truetype');
  font-weight: 700; font-style: normal;
}}
@font-face {{
  font-family: 'BeVietnam';
  src: url('{_font_url("Be_Vietnam_Pro/BeVietnamPro-SemiBold.ttf")}') format('truetype');
  font-weight: 600; font-style: normal;
}}
@font-face {{
  font-family: 'JetMono';
  src: url('{_font_url("JetBrains_Mono/JetBrainsMono-VariableFont_wght.ttf")}') format('truetype');
  font-weight: 100 900; font-style: normal;
}}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{
  width: 1080px; height: 1920px; overflow: hidden;
  background: #060911; color: #F8FAFC;
  font-family: 'BeVietnam', sans-serif;
  -webkit-font-smoothing: antialiased;
}}
.canvas {{
  position: relative; width: 1080px; height: 1920px; overflow: hidden;
  background:
    radial-gradient(circle at 24% 20%, rgba(0, 229, 255, 0.18) 0%, transparent 45%),
    radial-gradient(circle at 80% 62%, rgba(250, 204, 21, 0.15) 0%, transparent 42%),
    linear-gradient(180deg, #091326 0%, #050811 100%);
}}
.grid-bg {{
  position: absolute; inset: 0;
  background-image:
    linear-gradient(to right, rgba(0,229,255,0.055) 1px, transparent 1px),
    linear-gradient(to bottom, rgba(0,229,255,0.055) 1px, transparent 1px);
  background-size: 56px 56px;
  pointer-events: none;
}}

/* Top safe zone >= 108px tránh UI YouTube Shorts / TikTok */
.top-bar {{
  position: absolute; top: 108px; left: 44px; right: 44px;
  display: flex; align-items: center; justify-content: space-between;
  z-index: 20;
}}
.dd-brand {{
  display: inline-flex; align-items: center; gap: 12px;
  padding: 10px 20px 10px 12px; border-radius: 999px;
  background: rgba(8, 13, 24, 0.94);
  border: 2px solid rgba(0, 229, 255, 0.6);
  box-shadow: 0 10px 28px rgba(0,0,0,0.55);
}}
.dd-brand img {{ width: 38px; height: 38px; border-radius: 50%; object-fit: cover; }}
.dd-brand span {{
  font-family: 'JetMono', monospace; font-size: 21px; font-weight: 800;
  letter-spacing: 0.08em; color: #F8FAFC;
}}
.top-right {{ display: flex; align-items: center; gap: 12px; }}
.day-pill {{
  padding: 11px 20px; border-radius: 12px;
  background: rgba(0, 229, 255, 0.16);
  border: 2px solid #00E5FF;
  color: #00E5FF; font-family: 'JetMono', monospace;
  font-size: 21px; font-weight: 800; letter-spacing: 0.05em;
}}
.count-pill {{
  padding: 11px 20px; border-radius: 12px;
  background: #FACC15; color: #0B1120;
  font-family: 'JetMono', monospace; font-size: 21px; font-weight: 900;
  box-shadow: 0 10px 24px rgba(250, 204, 21, 0.35);
}}

/* Hero card nửa trên: Real Madrid hạ Arsenal 4-2, Mbappé phá kỷ lục Messi */
.hero-card {{
  position: absolute; top: 196px; left: 44px; right: 44px; height: 752px;
  border-radius: 28px; overflow: hidden;
  border: 2.5px solid rgba(0, 229, 255, 0.6);
  box-shadow: 0 28px 64px rgba(0,0,0,0.78);
  background: #0B1325;
}}
.hero-card img {{
  width: 100%; height: 100%; object-fit: cover; object-position: 50% 18%;
  filter: contrast(1.08) brightness(0.95);
}}
.hero-scrim {{
  position: absolute; inset: 0;
  background: linear-gradient(180deg, rgba(6,9,17,0.14) 0%, rgba(6,9,17,0.22) 42%, rgba(6,9,17,0.97) 100%);
}}
.hero-tag {{
  position: absolute; top: 24px; left: 24px;
  padding: 10px 20px; border-radius: 10px;
  background: #00E5FF; color: #06101D;
  font-family: 'JetMono', monospace; font-size: 21px; font-weight: 900;
  letter-spacing: 0.06em; box-shadow: 0 10px 26px rgba(0,229,255,0.42);
}}
.score-chip {{
  position: absolute; top: 24px; right: 24px;
  padding: 10px 20px; border-radius: 10px;
  background: rgba(15, 23, 42, 0.90);
  border: 2px solid #FACC15;
  color: #FACC15; font-family: 'JetMono', monospace;
  font-size: 22px; font-weight: 900; letter-spacing: 0.05em;
}}
.hero-caption {{
  position: absolute; left: 32px; right: 32px; bottom: 28px; z-index: 5;
}}
.hero-kicker {{
  display: inline-block; padding: 6px 14px; border-radius: 8px;
  background: rgba(0, 229, 255, 0.16); border: 1.5px solid rgba(0, 229, 255, 0.65);
  color: #67E8F9; font-family: 'JetMono', monospace;
  font-size: 20px; font-weight: 800; margin-bottom: 12px;
}}
.hero-title {{
  font-family: 'AntonLocal', sans-serif;
  font-size: 102px; line-height: 0.95; letter-spacing: 0.015em;
  color: #FFFFFF; text-transform: uppercase;
  text-shadow: 0 8px 26px rgba(0,0,0,0.88);
}}
.hero-title .hl {{ color: #FACC15; }}
.hero-title .cyan {{ color: #00E5FF; }}
.hero-sub {{
  margin-top: 12px; font-size: 28px; font-weight: 700;
  line-height: 1.28; color: #E2E8F0;
}}

/* Hàng 2 thẻ tin nổi bật bên dưới — chừa lề phải >= 112px và bottom >= 340px tránh UI Shorts */
.sub-grid {{
  position: absolute; top: 974px; left: 44px; right: 112px; height: 482px;
  display: grid; grid-template-columns: 1fr 1fr; gap: 22px; z-index: 10;
}}
.sub-card {{
  position: relative; border-radius: 22px; overflow: hidden;
  background: #0C1529;
  border: 2px solid rgba(148, 163, 184, 0.36);
  box-shadow: 0 20px 48px rgba(0,0,0,0.62);
}}
.sub-card.red {{ border-color: rgba(239, 68, 68, 0.72); }}
.sub-card.gold {{ border-color: rgba(250, 204, 21, 0.68); }}
.sub-card img {{
  width: 100%; height: 100%; object-fit: cover; object-position: 50% 18%;
}}
.sub-scrim {{
  position: absolute; inset: 0;
  background: linear-gradient(180deg, rgba(6,9,17,0.12) 0%, rgba(6,9,17,0.30) 40%, rgba(6,9,17,0.97) 100%);
}}
.sub-pill {{
  position: absolute; top: 18px; left: 18px;
  padding: 7px 14px; border-radius: 8px;
  font-family: 'JetMono', monospace; font-size: 18px; font-weight: 900;
  letter-spacing: 0.04em;
}}
.sub-pill.red {{ background: #EF4444; color: #FFFFFF; }}
.sub-pill.gold {{ background: #FACC15; color: #0B1120; }}
.sub-body {{
  position: absolute; left: 20px; right: 20px; bottom: 20px; z-index: 4;
}}
.sub-headline {{
  font-family: 'BarlowCond', sans-serif;
  font-size: 44px; font-weight: 800; line-height: 1.02;
  color: #FFFFFF; text-transform: uppercase;
  text-shadow: 0 4px 16px rgba(0,0,0,0.85);
}}
.sub-headline .r {{ color: #F87171; }}
.sub-headline .y {{ color: #FACC15; }}
.sub-note {{
  margin-top: 8px; font-size: 21px; font-weight: 600;
  line-height: 1.25; color: #CBD5E1;
}}

/* Footer strip nằm trên safe boundary bottom <= 1580px */
.bottom-strip {{
  position: absolute; top: 1482px; left: 44px; right: 112px; height: 96px;
  border-radius: 18px; padding: 0 24px;
  background: rgba(11, 18, 36, 0.94);
  border: 1.5px solid rgba(0, 229, 255, 0.45);
  display: flex; align-items: center; justify-content: space-between;
  box-shadow: 0 14px 36px rgba(0,0,0,0.55);
}}
.strip-left {{
  display: flex; align-items: center; gap: 14px;
  font-size: 23px; font-weight: 700; color: #F8FAFC;
}}
.strip-dot {{
  width: 14px; height: 14px; border-radius: 50%;
  background: #00E5FF; box-shadow: 0 0 14px #00E5FF;
}}
.strip-badge {{
  padding: 9px 18px; border-radius: 10px;
  background: rgba(250, 204, 21, 0.16);
  border: 1.5px solid #FACC15;
  color: #FACC15; font-family: 'JetMono', monospace;
  font-size: 20px; font-weight: 800;
}}
</style>
</head>
<body>
  <div class="canvas">
    <div class="grid-bg"></div>

    <div class="top-bar">
      <div class="dd-brand">
        <img src="{logo_url()}" alt="">
        <span>ĐIỂM ĐỌC SHORTS</span>
      </div>
      <div class="top-right">
        <div class="day-pill">10/12</div>
        <div class="count-pill">24 TIN NHANH</div>
      </div>
    </div>

    <div class="hero-card">
      <img src="{img_url('Tin_01_1.jpg')}" alt="">
      <div class="hero-scrim"></div>
      <div class="hero-tag">LƯỢT 6 • CHAMPIONS LEAGUE</div>
      <div class="score-chip">EMIRATES • 4-2</div>
      <div class="hero-caption">
        <div class="hero-kicker">CÚ ĐÚP PHÁ KỶ LỤC 78 BÀN CỦA MESSI</div>
        <div class="hero-title"><span class="hl">MBAPPÉ</span> HẠ<br><span class="cyan">ARSENAL 4-2</span></div>
        <div class="hero-sub">Real Madrid toàn thắng 6 trận, thành đội đầu tiên vào thẳng vòng 1/8</div>
      </div>
    </div>

    <div class="sub-grid">
      <div class="sub-card red">
        <img src="{img_url('Tin_03_1.jpg')}" alt="">
        <div class="sub-scrim"></div>
        <div class="sub-pill red">ANFIELD THẤT THỦ</div>
        <div class="sub-body">
          <div class="sub-headline">LIVERPOOL <span class="r">THUA SỐC</span><br>PORTO <span class="y">1-2</span></div>
          <div class="sub-note">Thủng lưới phút 80 &amp; 89</div>
        </div>
      </div>

      <div class="sub-card gold">
        <img src="{img_url('Tin_05_1.jpg')}" alt="" style="object-position: 50% 22%;">
        <div class="sub-scrim"></div>
        <div class="sub-pill gold">OLD TRAFFORD</div>
        <div class="sub-body">
          <div class="sub-headline">MAN UTD <span class="y">ĐỔI CHỦ?</span><br>10 TỶ USD</div>
          <div class="sub-note">Arab Saudi thăm dò mua CLB</div>
        </div>
      </div>
    </div>

    <div class="bottom-strip">
      <div class="strip-left">
        <span class="strip-dot"></span>
        <span>Eriksen giải nghệ • TP.HCM 532 HC • Quốc tế &amp; VN</span>
      </div>
      <div class="strip-badge">#SHORTS</div>
    </div>
  </div>
</body>
</html>"""


def main() -> None:
    SHORTS_DIR.mkdir(parents=True, exist_ok=True)
    CACHE_DIR.mkdir(parents=True, exist_ok=True)

    html_path = CACHE_DIR / "short_thumb_10_12.html"
    tmp_png = CACHE_DIR / "short_thumb_10_12.png"
    tmp_jpg = CACHE_DIR / "Short_Tin_Nhanh_24_Tin_thumbnail.jpg"

    html_path.write_text(build_html(), encoding="utf-8")

    chrome_bin = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    cmd = [
        chrome_bin,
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

    shutil.copy2(tmp_jpg, OUT_THUMB)
    print(f"[ok] Đã tạo ảnh bìa Short 9:16: {OUT_THUMB} ({OUT_THUMB.stat().st_size // 1024} KB)", flush=True)


if __name__ == "__main__":
    main()
