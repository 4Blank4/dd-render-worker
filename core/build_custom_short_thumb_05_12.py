#!/usr/bin/env python3
"""
Thiết kế ảnh bìa dọc 9:16 (`1080x1920`) bằng HTML/CSS riêng cho Short Tin Nhanh 26 Tin 05.12.2026,
bám sát 1-1 Tiêu đề:
  "Tin nhanh 05/12: Man City nguy cơ trừ 60 điểm, Ronaldo 988 bàn, tin thầy Kim | Điểm Đọc #Shorts"
Ghi đè `outputs/05.12.2026/shorts/Short_Tin_Nhanh_26_Tin_thumbnail.jpg`.
"""
import sys

sys.dont_write_bytecode = True

import os
import shutil
import subprocess
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "core/diemdoc"))

import paths  # noqa: E402

DAY_DIR = ROOT / "outputs/05.12.2026"
IMG_DIR = DAY_DIR / "images"
OUT_PATH = DAY_DIR / "shorts/Short_Tin_Nhanh_26_Tin_thumbnail.jpg"
CACHE_DIR = Path(os.path.expanduser("~/Library/Caches/DiemDoc/custom_short_thumb_05_12"))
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
      background: #060911; color: #F8FAFC;
      font-family: 'BeVietnam', sans-serif;
      -webkit-font-smoothing: antialiased;
    }}
    {font_css()}
    .canvas {{
      position: relative; width: 1080px; height: 1920px; overflow: hidden;
      background: #060911;
    }}
    .hero-photo {{
      position: absolute; top: 96px; left: 0; width: 1080px; height: 960px;
      object-fit: cover; object-position: 56% 16%;
      filter: contrast(1.09) brightness(0.95) saturate(1.06);
    }}
    .hero-scrim {{
      position: absolute; top: 0; left: 0; width: 1080px; height: 1120px;
      background:
        linear-gradient(180deg, #060911 0%, #060911 9%, rgba(6,9,17,0.18) 20%, rgba(6,9,17,0.36) 52%, rgba(6,9,17,0.96) 86%, #060911 100%),
        linear-gradient(90deg, rgba(6,9,17,0.72) 0%, rgba(6,9,17,0.22) 55%, rgba(6,9,17,0.06) 100%);
    }}
    .red-aura {{
      position: absolute; left: -140px; top: 470px; width: 920px; height: 640px;
      background: radial-gradient(circle, rgba(220,38,38,0.30) 0%, transparent 66%);
      pointer-events: none;
    }}
    .cyan-aura {{
      position: absolute; right: -140px; top: 1220px; width: 780px; height: 520px;
      background: radial-gradient(circle, rgba(0,229,255,0.14) 0%, transparent 65%);
      pointer-events: none;
    }}
    /* Safe zone top >= 100px */
    .topbar {{
      position: absolute; top: 108px; left: 48px; right: 48px;
      display: flex; align-items: center; justify-content: space-between; z-index: 12;
    }}
    .dd-brand {{
      display: inline-flex; align-items: center; gap: 12px;
      padding: 10px 20px 10px 12px; border-radius: 999px;
      background: rgba(8, 12, 22, 0.90);
      border: 1.5px solid rgba(0, 229, 255, 0.42);
      box-shadow: 0 10px 26px rgba(0,0,0,0.55);
    }}
    .dd-brand img {{ width: 36px; height: 36px; border-radius: 50%; object-fit: cover; }}
    .dd-brand span {{
      font-family: 'JetMono', monospace; font-size: 20px; font-weight: 800;
      letter-spacing: 0.08em; color: #F8FAFC;
    }}
    .count-pill {{
      padding: 11px 22px; border-radius: 12px;
      background: #DC2626; color: #FFFFFF;
      font-family: 'JetMono', monospace; font-size: 21px; font-weight: 800;
      letter-spacing: 0.07em; box-shadow: 0 10px 28px rgba(220,38,38,0.52);
      border: 1px solid rgba(254,202,202,0.45);
    }}
    /* Mid headline block */
    .mid-headline {{
      position: absolute; left: 48px; right: 110px; top: 586px; z-index: 14;
    }}
    .case-kicker {{
      display: inline-block;
      padding: 8px 18px; border-radius: 8px;
      background: rgba(220, 38, 38, 0.25); border: 1.5px solid #EF4444;
      color: #FECACA; font-family: 'JetMono', monospace;
      font-size: 20px; font-weight: 800; letter-spacing: 0.06em;
      margin-bottom: 10px;
    }}
    .stat-hero-row {{
      display: flex; align-items: baseline; gap: 18px;
    }}
    .giant-num {{
      font-family: 'AntonLocal', sans-serif; font-size: 188px; line-height: 0.88;
      color: #EF4444;
      text-shadow: 0 12px 40px rgba(239,68,68,0.50), 0 8px 28px rgba(0,0,0,0.96);
    }}
    .num-side {{
      display: flex; flex-direction: column; gap: 4px;
    }}
    .num-lbl {{
      font-family: 'BarlowCond', sans-serif; font-size: 50px; font-weight: 800;
      color: #FACC15; text-transform: uppercase; line-height: 1.0;
      text-shadow: 0 4px 16px rgba(0,0,0,0.95);
    }}
    .num-sub {{
      font-family: 'BeVietnam', sans-serif; font-size: 24px; font-weight: 700;
      color: #E2E8F0;
    }}
    .mc-big {{
      font-family: 'AntonLocal', sans-serif; font-size: 122px; line-height: 0.96;
      color: #FFFFFF; text-transform: uppercase; margin-top: 8px;
      text-shadow: 0 10px 34px rgba(0,0,0,0.96);
    }}
    .penalty-box {{
      margin-top: 16px; padding: 16px 22px; border-radius: 16px;
      background: rgba(15, 23, 42, 0.92);
      border: 1.5px solid rgba(239, 68, 68, 0.50);
      box-shadow: 0 16px 36px rgba(0,0,0,0.68);
    }}
    .penalty-meta {{
      display: flex; justify-content: space-between;
      font-family: 'JetMono', monospace; font-size: 18px; font-weight: 800;
      color: #FECACA; margin-bottom: 10px;
    }}
    .penalty-track {{
      position: relative; width: 100%; height: 18px; border-radius: 999px;
      background: rgba(255,255,255,0.12); overflow: hidden;
    }}
    .penalty-fill {{
      width: 86%; height: 100%; border-radius: 999px;
      background: linear-gradient(90deg, #FACC15 0%, #F97316 32%, #EF4444 100%);
      box-shadow: 0 0 16px rgba(239,68,68,0.85);
    }}
    .everton-mark {{
      position: absolute; left: 16%; top: 0; bottom: 0; width: 3px;
      background: #00E5FF; box-shadow: 0 0 8px #00E5FF;
    }}
    /* Duo cards kept strictly above y=1620px and left of right icon rail */
    .duo-grid {{
      position: absolute; left: 48px; right: 110px; top: 1094px; height: 426px;
      display: grid; grid-template-columns: 1fr 1fr; gap: 20px; z-index: 15;
    }}
    .sub-card {{
      position: relative; border-radius: 22px; overflow: hidden;
      border: 2px solid rgba(255,255,255,0.22);
      background: #0F172A;
      box-shadow: 0 22px 48px rgba(0,0,0,0.74);
    }}
    .sub-card.gold {{ border-color: rgba(250, 204, 21, 0.68); }}
    .sub-card.cyan {{ border-color: rgba(0, 229, 255, 0.68); }}
    .sub-card img {{
      width: 100%; height: 100%; object-fit: cover;
      filter: brightness(1.06) contrast(1.06);
    }}
    .sub-card .grad {{
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(6,9,17,0.12) 0%, rgba(6,9,17,0.34) 44%, rgba(6,9,17,0.96) 100%);
    }}
    .card-pill {{
      position: absolute; top: 16px; left: 16px;
      padding: 7px 14px; border-radius: 9px;
      font-family: 'JetMono', monospace; font-size: 17px; font-weight: 800;
      letter-spacing: 0.05em; color: #060911;
    }}
    .card-pill.g {{ background: #FACC15; }}
    .card-pill.c {{ background: #00E5FF; }}
    .card-bot {{
      position: absolute; left: 18px; right: 18px; bottom: 18px; z-index: 4;
    }}
    .card-head {{
      font-family: 'AntonLocal', sans-serif; font-size: 46px; line-height: 0.98;
      color: #FFFFFF; text-transform: uppercase;
      text-shadow: 0 6px 20px rgba(0,0,0,0.95);
    }}
    .card-head .g {{ color: #FACC15; }}
    .card-head .c {{ color: #00E5FF; }}
    .card-desc {{
      margin-top: 7px; font-family: 'BeVietnam', sans-serif;
      font-size: 20px; font-weight: 700; color: #E2E8F0; line-height: 1.25;
    }}
    /* Footer strip still safely ending at y=1604 <= 1620px */
    .footer-pill {{
      position: absolute; left: 48px; right: 110px; top: 1544px; height: 58px;
      border-radius: 14px;
      background: rgba(11, 20, 38, 0.92);
      border: 1px solid rgba(0, 229, 255, 0.45);
      display: flex; align-items: center; justify-content: center;
      font-family: 'JetMono', monospace; font-size: 19px; font-weight: 800;
      color: #67E8F9; letter-spacing: 0.04em; z-index: 15;
    }}
    </style></head><body><div class="canvas">
      <img class="hero-photo" src="{img_url('Tin_01_2.jpg')}" alt="">
      <div class="hero-scrim"></div>
      <div class="red-aura"></div>
      <div class="cyan-aura"></div>
      <div class="topbar">
        <div class="dd-brand"><img src="{logo_url()}" alt=""><span>ĐIỂM ĐỌC • 05/12</span></div>
        <div class="count-pill">26 TIN NHANH</div>
      </div>
      <div class="mid-headline">
        <div class="case-kicker">115 CÁO BUỘC • RÒ RỈ ÁN PHẠT NHA</div>
        <div class="stat-hero-row">
          <div class="giant-num">-60</div>
          <div class="num-side">
            <div class="num-lbl">ĐIỂM BỊ TRỪ?</div>
            <div class="num-sub">MAN CITY ĐỐI MẶT KỊCH BẢN LỊCH SỬ</div>
          </div>
        </div>
        <div class="mc-big">MAN CITY NGUY CƠ?</div>
        <div class="penalty-box">
          <div class="penalty-meta">
            <span>MỐC EVERTON: 10 ĐIỂM</span>
            <span>MAN CITY RÒ RỈ: 60 ĐIỂM?</span>
          </div>
          <div class="penalty-track">
            <div class="penalty-fill"></div>
            <div class="everton-mark"></div>
          </div>
        </div>
      </div>
      <div class="duo-grid">
        <div class="sub-card gold">
          <img src="{img_url('Tin_03_1.jpg')}" style="object-position: center 18%;" alt="">
          <div class="grad"></div>
          <div class="card-pill g">CỘT MỐC LỊCH SỬ</div>
          <div class="card-bot">
            <div class="card-head">RONALDO <span class="g">988 BÀN</span></div>
            <div class="card-desc">Cha con CR7 cùng nổ súng rực sáng</div>
          </div>
        </div>
        <div class="sub-card cyan">
          <img src="{img_url('Tin_21_1.jpg')}" style="object-position: center 18%;" alt="">
          <div class="grad"></div>
          <div class="card-pill c">TIN MỚI ĐT VIỆT NAM</div>
          <div class="card-bot">
            <div class="card-head">THẦY KIM <span class="c">TÁCH U23?</span></div>
            <div class="card-desc">Bước ngoặt đàm phán hợp đồng VFF</div>
          </div>
        </div>
      </div>
      <div class="footer-pill">U17 NHẬT BẢN TỨ KẾT • BECKHAM MUA MU • V-LEAGUE 1-1</div>
    </div></body></html>"""


def main() -> None:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    html_path = CACHE_DIR / "short_thumb_05_12.html"
    tmp_png = CACHE_DIR / "short_thumb_05_12.png"
    tmp_jpg = CACHE_DIR / "Short_Tin_Nhanh_26_Tin_thumbnail.jpg"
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
