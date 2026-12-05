#!/usr/bin/env python3
"""
Thiết kế lại ảnh bìa dọc 9:16 (`1080x1920`) bằng HTML/CSS riêng cho Short Tin Nhanh 24 Tin 04.12.2026,
bám sát 100% Tiêu đề:
  "Tin nhanh 04/12: MU 39,4% xuống hạng, Yamal nghỉ hết năm và địa chấn Cúp Đức | Điểm Đọc #Shorts"
Ghi đè `outputs/04.12.2026/shorts/Short_Tin_Nhanh_24_Tin_thumbnail.jpg`.
"""
import sys

sys.dont_write_bytecode = True

import os
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "core/diemdoc"))

import paths  # noqa: E402

DAY_DIR = ROOT / "outputs/04.12.2026"
IMG_DIR = DAY_DIR / "images"
OUT_PATH = DAY_DIR / "shorts/Short_Tin_Nhanh_24_Tin_thumbnail.jpg"
CACHE_DIR = Path(os.path.expanduser("~/Library/Caches/DiemDoc/custom_short_thumb_04_12"))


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
      src: url('{paths.file_url(str(f_root / "Be_Vietnam_Pro/BeVietnamPro-Bold.ttf"))}') format('truetype');
      font-weight: 700; font-style: normal;
    }}
    @font-face {{
      font-family: 'JetMono';
      src: url('{paths.file_url(str(f_root / "JetBrains_Mono/JetBrainsMono-VariableFont_wght.ttf"))}') format('truetype');
      font-weight: 100 900; font-style: normal;
    }}
    """


def build_html() -> str:
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    html, body {{
      width: 1080px; height: 1920px; overflow: hidden;
      background: #07090F; color: #F8FAFC;
      font-family: 'BeVietnam', sans-serif;
      -webkit-font-smoothing: antialiased;
    }}
    {font_css()}
    .canvas {{
      position: relative; width: 1080px; height: 1920px; overflow: hidden;
      background: #07090F;
    }}
    .hero-photo {{
      position: absolute; top: 105px; left: 0; width: 1080px; height: 1035px;
      object-fit: cover; object-position: 54% 12%;
      filter: contrast(1.08) brightness(0.96) saturate(1.06);
    }}
    .hero-scrim {{
      position: absolute; top: 0; left: 0; width: 1080px; height: 1160px;
      background:
        linear-gradient(180deg, #07090F 0%, #07090F 9%, rgba(7,9,15,0.22) 20%, rgba(7,9,15,0.42) 55%, rgba(7,9,15,0.98) 88%, #07090F 100%),
        linear-gradient(90deg, rgba(7,9,15,0.68) 0%, rgba(7,9,15,0.16) 55%, rgba(7,9,15,0.05) 100%);
    }}
    .red-aura {{
      position: absolute; left: -120px; top: 520px; width: 900px; height: 640px;
      background: radial-gradient(circle, rgba(220,38,38,0.28) 0%, transparent 66%);
      pointer-events: none;
    }}
    .topbar {{
      position: absolute; top: 68px; left: 52px; right: 52px;
      display: flex; align-items: center; justify-content: space-between; z-index: 12;
    }}
    .dd-brand {{
      display: inline-flex; align-items: center; gap: 12px;
      padding: 10px 20px 10px 12px; border-radius: 999px;
      background: rgba(8, 12, 22, 0.88);
      border: 1.5px solid rgba(255, 255, 255, 0.22);
      box-shadow: 0 10px 26px rgba(0,0,0,0.55);
    }}
    .dd-brand img {{ width: 36px; height: 36px; border-radius: 50%; object-fit: cover; }}
    .dd-brand span {{
      font-family: 'JetMono', monospace; font-size: 20px; font-weight: 800;
      letter-spacing: 0.08em; color: #F8FAFC;
    }}
    .count-pill {{
      padding: 12px 24px; border-radius: 12px;
      background: #DC2626; color: #FFFFFF;
      font-family: 'JetMono', monospace; font-size: 22px; font-weight: 800;
      letter-spacing: 0.08em; box-shadow: 0 12px 30px rgba(220,38,38,0.52);
    }}
    .mid-headline {{
      position: absolute; left: 52px; right: 52px; top: 660px; z-index: 14;
    }}
    .opta-kicker {{
      display: inline-block;
      padding: 8px 18px; border-radius: 8px;
      background: rgba(239, 68, 68, 0.22); border: 1.5px solid #EF4444;
      color: #FCA5A5; font-family: 'JetMono', monospace;
      font-size: 21px; font-weight: 800; letter-spacing: 0.06em;
      margin-bottom: 10px;
    }}
    .stat-hero-row {{
      display: flex; align-items: baseline; gap: 18px;
    }}
    .giant-pct {{
      font-family: 'AntonLocal', sans-serif; font-size: 196px; line-height: 0.88;
      color: #EF4444;
      text-shadow: 0 12px 40px rgba(239,68,68,0.45), 0 8px 28px rgba(0,0,0,0.95);
    }}
    .pct-side {{
      display: flex; flex-direction: column; gap: 4px;
    }}
    .pct-lbl {{
      font-family: 'BarlowCond', sans-serif; font-size: 46px; font-weight: 800;
      color: #FACC15; text-transform: uppercase; line-height: 1.0;
      text-shadow: 0 4px 16px rgba(0,0,0,0.95);
    }}
    .pct-sub {{
      font-family: 'BeVietnam', sans-serif; font-size: 25px; font-weight: 700;
      color: #E2E8F0;
    }}
    .mu-big {{
      font-family: 'AntonLocal', sans-serif; font-size: 132px; line-height: 0.96;
      color: #FFFFFF; text-transform: uppercase; margin-top: 8px;
      text-shadow: 0 10px 34px rgba(0,0,0,0.95);
    }}
    .opta-box {{
      margin-top: 18px; padding: 18px 24px; border-radius: 16px;
      background: rgba(15, 23, 42, 0.90);
      border: 1.5px solid rgba(239, 68, 68, 0.45);
      box-shadow: 0 16px 36px rgba(0,0,0,0.65);
    }}
    .opta-meta {{
      display: flex; justify-content: space-between;
      font-family: 'JetMono', monospace; font-size: 19px; font-weight: 800;
      color: #FCA5A5; margin-bottom: 10px;
    }}
    .opta-track {{
      width: 100%; height: 18px; border-radius: 999px;
      background: rgba(255,255,255,0.12); overflow: hidden;
    }}
    .opta-fill {{
      width: 39.42%; height: 100%; border-radius: 999px;
      background: linear-gradient(90deg, #F59E0B, #EF4444);
      box-shadow: 0 0 16px rgba(239,68,68,0.8);
    }}
    .duo-grid {{
      position: absolute; left: 52px; right: 52px; bottom: 230px; height: 430px;
      display: grid; grid-template-columns: 1fr 1fr; gap: 22px; z-index: 15;
    }}
    .sub-card {{
      position: relative; border-radius: 22px; overflow: hidden;
      border: 2px solid rgba(255,255,255,0.24);
      background: #0F172A;
      box-shadow: 0 22px 48px rgba(0,0,0,0.72);
    }}
    .sub-card.cyan {{ border-color: rgba(0, 229, 255, 0.62); }}
    .sub-card.gold {{ border-color: rgba(250, 204, 21, 0.65); }}
    .sub-card img {{
      width: 100%; height: 100%; object-fit: cover;
      filter: brightness(1.06) contrast(1.06);
    }}
    .sub-card .grad {{
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(7,9,15,0.14) 0%, rgba(7,9,15,0.34) 44%, rgba(7,9,15,0.96) 100%);
    }}
    .card-pill {{
      position: absolute; top: 18px; left: 18px;
      padding: 8px 16px; border-radius: 9px;
      font-family: 'JetMono', monospace; font-size: 18px; font-weight: 800;
      letter-spacing: 0.05em; color: #060911;
    }}
    .card-pill.c {{ background: #00E5FF; }}
    .card-pill.g {{ background: #FACC15; }}
    .card-bot {{
      position: absolute; left: 20px; right: 20px; bottom: 20px; z-index: 4;
    }}
    .card-head {{
      font-family: 'AntonLocal', sans-serif; font-size: 50px; line-height: 0.98;
      color: #FFFFFF; text-transform: uppercase;
      text-shadow: 0 6px 20px rgba(0,0,0,0.95);
    }}
    .card-head .c {{ color: #00E5FF; }}
    .card-head .g {{ color: #FACC15; }}
    .card-desc {{
      margin-top: 8px; font-family: 'BeVietnam', sans-serif;
      font-size: 21px; font-weight: 700; color: #E2E8F0;
    }}
    .footer-pill {{
      position: absolute; left: 52px; right: 52px; bottom: 138px; height: 58px;
      border-radius: 14px;
      background: rgba(11, 20, 38, 0.90);
      border: 1px solid rgba(0, 229, 255, 0.42);
      display: flex; align-items: center; justify-content: center;
      font-family: 'JetMono', monospace; font-size: 20px; font-weight: 800;
      color: #67E8F9; letter-spacing: 0.05em; z-index: 15;
    }}
    </style></head><body><div class="canvas">
      <img class="hero-photo" src="{img_url('Tin_03_2.jpg')}" alt="">
      <div class="hero-scrim"></div>
      <div class="red-aura"></div>
      <div class="topbar">
        <div class="dd-brand"><img src="{logo_url()}" alt=""><span>ĐIỂM ĐỌC • 04/12</span></div>
        <div class="count-pill">24 TIN NHANH</div>
      </div>
      <div class="mid-headline">
        <div class="opta-kicker">CẢNH BÁO TỪ SIÊU MÁY TÍNH OPTA</div>
        <div class="stat-hero-row">
          <div class="giant-pct">39,4%</div>
          <div class="pct-side">
            <div class="pct-lbl">NGUY CƠ<br>RỚT HẠNG</div>
            <div class="pct-sub">HẠNG 19 NGOẠI HẠNG ANH</div>
          </div>
        </div>
        <div class="mu-big">MU XUỐNG HẠNG?</div>
        <div class="opta-box">
          <div class="opta-meta">
            <span>MÔ PHỎNG OPTA (10.000 LẦN)</span>
            <span>8 ĐIỂM • 39,42%</span>
          </div>
          <div class="opta-track"><div class="opta-fill"></div></div>
        </div>
      </div>
      <div class="duo-grid">
        <div class="sub-card cyan">
          <img src="{img_url('Tin_04_2.jpg')}" style="object-position: center 22%;" alt="">
          <div class="grad"></div>
          <div class="card-pill c">BARCELONA</div>
          <div class="card-bot">
            <div class="card-head">YAMAL <span class="c">NGHỈ HẾT NĂM</span></div>
            <div class="card-desc">Lỡ đại chiến Man City ở Cúp C1</div>
          </div>
        </div>
        <div class="sub-card gold">
          <img src="{img_url('Tin_01_4.jpg')}" style="object-position: 38% 18%;" alt="">
          <div class="grad"></div>
          <div class="card-pill g">CÚP QUỐC GIA ĐỨC</div>
          <div class="card-bot">
            <div class="card-head">FRANKFURT <span class="g">5-2</span></div>
            <div class="card-desc">Vùi dập Dortmund vào tứ kết</div>
          </div>
        </div>
      </div>
      <div class="footer-pill">TOTTENHAM 1-1 • +6 KLTG BƠI LỘI • U17 VIỆT NAM 33,8 KM/H</div>
    </div></body></html>"""


def main() -> None:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    html_path = CACHE_DIR / "short_thumb_04_12.html"
    html_path.write_text(build_html(), encoding="utf-8")

    js_errors = []
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,
            args=["--no-sandbox", "--allow-file-access-from-files", "--disable-dev-shm-usage"],
        )
        ctx = browser.new_context(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
        page = ctx.new_page()
        page.on("pageerror", lambda e: js_errors.append(str(e)))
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
        assert not broken, f"Ảnh lỗi: {broken}"
        page.screenshot(path=str(OUT_PATH), type="jpeg", quality=92)
        browser.close()

    assert not js_errors, f"Lỗi JS: {js_errors}"
    with Image.open(OUT_PATH) as im:
        assert im.size == (1080, 1920), f"Kích thước sai: {im.size}"
    print(f"[ok] Đã xuất Thumbnail 9:16 riêng theo Tiêu đề: {OUT_PATH} ({OUT_PATH.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
