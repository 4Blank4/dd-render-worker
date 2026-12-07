#!/usr/bin/env python3
"""
Thiết kế ảnh bìa dọc 9:16 (`1080x1920`) bằng HTML/CSS riêng cho Short Tin Nhanh 26 Tin 06.12.2026,
bám sát 1-1 Tiêu đề:
  "Tin nhanh 06/12: CĐV Man Utd chặn xe, Chelsea thắng Liverpool 3-0, HAGL thua sốc | Điểm Đọc #Shorts"
Ghi đè `outputs/06.12.2026/shorts/Short_Tin_Nhanh_26_Tin_thumbnail.jpg`.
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

DAY_DIR = ROOT / "outputs/06.12.2026"
IMG_DIR = DAY_DIR / "images"
OUT_PATH = DAY_DIR / "shorts/Short_Tin_Nhanh_26_Tin_thumbnail.jpg"
CACHE_DIR = Path(os.path.expanduser("~/Library/Caches/DiemDoc/custom_short_thumb_06_12"))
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
      background: #050811;
    }}
    .hero-photo {{
      position: absolute; top: 94px; left: 0; width: 1080px; height: 840px;
      object-fit: cover; object-position: 50% 22%;
      filter: contrast(1.08) brightness(0.95);
    }}
    .hero-scrim {{
      position: absolute; top: 0; left: 0; width: 1080px; height: 1030px;
      background:
        linear-gradient(180deg, #050811 0%, #050811 8%, rgba(5,8,17,0.16) 22%, rgba(5,8,17,0.34) 56%, rgba(5,8,17,0.96) 85%, #050811 100%),
        linear-gradient(90deg, rgba(5,8,17,0.68) 0%, rgba(5,8,17,0.18) 60%, transparent 100%);
    }}
    .red-glow {{
      position: absolute; left: -120px; top: 430px; width: 880px; height: 560px;
      background: radial-gradient(circle, rgba(239,68,68,0.28) 0%, transparent 66%);
      pointer-events: none;
    }}
    /* Safe zone top >= 106px */
    .topbar {{
      position: absolute; top: 108px; left: 48px; right: 48px;
      display: flex; align-items: center; justify-content: space-between; z-index: 12;
    }}
    .dd-brand {{
      display: inline-flex; align-items: center; gap: 12px;
      padding: 10px 20px 10px 12px; border-radius: 999px;
      background: rgba(8, 12, 22, 0.90);
      border: 1.5px solid rgba(250, 204, 21, 0.50);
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
    .poch-inset {{
      position: absolute; right: 48px; top: 216px; width: 310px; height: 210px;
      border-radius: 18px; overflow: hidden;
      border: 2.5px solid #FACC15;
      box-shadow: 0 18px 40px rgba(0,0,0,0.75);
      z-index: 13;
    }}
    .poch-inset img {{
      width: 100%; height: 100%; object-fit: cover; object-position: center 16%;
    }}
    .poch-lbl {{
      position: absolute; left: 10px; bottom: 10px;
      padding: 5px 10px; border-radius: 6px;
      background: rgba(5,8,17,0.92); border: 1px solid #FACC15;
      color: #FACC15; font-family: 'JetMono', monospace; font-size: 13px; font-weight: 800;
    }}
    .mid-headline {{
      position: absolute; left: 48px; right: 110px; top: 530px; z-index: 14;
    }}
    .delay-pill {{
      display: inline-flex; align-items: center; gap: 12px;
      padding: 9px 18px; border-radius: 10px;
      background: rgba(220, 38, 38, 0.25); border: 1.5px solid #EF4444;
      color: #FECACA; font-family: 'JetMono', monospace;
      font-size: 20px; font-weight: 800; letter-spacing: 0.05em; margin-bottom: 12px;
    }}
    .delay-pill b {{ color: #FACC15; }}
    .hero-big {{
      font-family: 'AntonLocal', sans-serif; font-size: 124px; line-height: 0.94;
      color: #FFFFFF; text-transform: uppercase;
      text-shadow: 0 10px 32px rgba(0,0,0,0.95);
    }}
    .hero-big .red {{ color: #EF4444; }}
    .hero-big .gold {{ color: #FACC15; }}
    .hero-sub {{
      margin-top: 14px; display: inline-flex; align-items: center; gap: 12px;
      padding: 10px 20px; border-radius: 12px;
      background: rgba(15, 23, 42, 0.92); border: 1px solid rgba(255,255,255,0.18);
      font-family: 'BeVietnam', sans-serif; font-size: 23px; font-weight: 700; color: #E2E8F0;
    }}
    .hero-sub b {{ color: #38BDF8; }}
    /* Two stacked wide cards strictly above y=1610 and left of right icon rail */
    .stack-cards {{
      position: absolute; left: 48px; right: 110px; top: 960px; height: 560px;
      display: grid; grid-template-rows: 1fr 1fr; gap: 22px; z-index: 15;
    }}
    .wcard {{
      position: relative; border-radius: 22px; overflow: hidden;
      border: 2px solid rgba(255,255,255,0.24);
      background: #0B1324; box-shadow: 0 22px 46px rgba(0,0,0,0.75);
    }}
    .wcard.blue {{ border-color: rgba(56, 189, 248, 0.72); }}
    .wcard.amber {{ border-color: rgba(250, 204, 21, 0.72); }}
    .wcard img {{
      width: 100%; height: 100%; object-fit: cover; filter: brightness(1.06) contrast(1.06);
    }}
    .wcard .shade {{
      position: absolute; inset: 0;
      background: linear-gradient(90deg, rgba(5,8,17,0.95) 0%, rgba(5,8,17,0.72) 52%, rgba(5,8,17,0.12) 86%, transparent 100%);
    }}
    .wcard-content {{
      position: absolute; left: 26px; top: 24px; bottom: 24px; width: 520px;
      display: flex; flex-direction: column; justify-content: space-between; z-index: 4;
    }}
    .wtag {{
      align-self: flex-start; padding: 7px 15px; border-radius: 8px;
      font-family: 'JetMono', monospace; font-size: 17px; font-weight: 800; letter-spacing: 0.05em;
    }}
    .wtag.b {{ background: #38BDF8; color: #050811; }}
    .wtag.a {{ background: #FACC15; color: #050811; }}
    .wtitle {{
      font-family: 'AntonLocal', sans-serif; font-size: 72px; line-height: 0.94;
      color: #FFFFFF; text-transform: uppercase;
      text-shadow: 0 8px 24px rgba(0,0,0,0.92);
    }}
    .wtitle .b {{ color: #38BDF8; }}
    .wtitle .a {{ color: #FACC15; }}
    .wdesc {{
      font-family: 'BeVietnam', sans-serif; font-size: 22px; font-weight: 700; color: #CBD5E1;
    }}
    .footer-pill {{
      position: absolute; left: 48px; right: 110px; top: 1546px; height: 58px;
      border-radius: 14px; background: rgba(11, 20, 38, 0.92);
      border: 1px solid rgba(56, 189, 248, 0.48);
      display: flex; align-items: center; justify-content: center;
      font-family: 'JetMono', monospace; font-size: 19px; font-weight: 800;
      color: #67E8F9; letter-spacing: 0.04em; z-index: 15;
    }}
    </style></head><body><div class="canvas">
      <img class="hero-photo" src="{img_url('Tin_01_1.jpg')}" alt="">
      <div class="hero-scrim"></div>
      <div class="red-glow"></div>
      <div class="topbar">
        <div class="dd-brand"><img src="{logo_url()}" alt=""><span>ĐIỂM ĐỌC • 06/12</span></div>
        <div class="count-pill">26 TIN NHANH</div>
      </div>
      <div class="poch-inset">
        <img src="{img_url('Tin_01_4.jpg')}" alt="">
        <div class="poch-lbl">POCHETTINO ĐỐI THOẠI</div>
      </div>
      <div class="mid-headline">
        <div class="delay-pill">CARRINGTON • HOÃN <b>95 PHÚT</b></div>
        <div class="hero-big">CĐV MAN UTD<br><span class="red">CHẶN XE BUÝT</span></div>
        <div class="hero-sub"><span>Vượt tâm bão:</span> <b>MAN UTD 3-1 COVENTRY</b></div>
      </div>
      <div class="stack-cards">
        <div class="wcard blue">
          <img src="{img_url('Tin_04_1.jpg')}" style="object-position: 64% 18%;" alt="">
          <div class="shade"></div>
          <div class="wcard-content">
            <div class="wtag b">STAMFORD BRIDGE • KỶ LỤC 21 NĂM</div>
            <div class="wtitle">CHELSEA <span class="b">3-0</span><br>LIVERPOOL</div>
            <div class="wdesc">Barcola thẻ đỏ • Xabi Alonso thắng đội cũ</div>
          </div>
        </div>
        <div class="wcard amber">
          <img src="{img_url('Tin_18_1.jpg')}" style="object-position: 66% 18%;" alt="">
          <div class="shade"></div>
          <div class="wcard-content">
            <div class="wtag a">CÚ SỐC PLEIKU • V-LEAGUE</div>
            <div class="wtitle">HAGL <span class="a">THUA SỐC</span><br>ĐỒNG NAI 0-2</div>
            <div class="wdesc">Thể Công Viettel rơi xuống đáy bảng</div>
          </div>
        </div>
      </div>
      <div class="footer-pill">MAN CITY 1-1 • BARCA 4-1 • ĐẠI HỘI 2026: 163 HCV</div>
    </div></body></html>"""


def main() -> None:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    html_path = CACHE_DIR / "short_thumb_06_12.html"
    tmp_png = CACHE_DIR / "short_thumb_06_12.png"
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
