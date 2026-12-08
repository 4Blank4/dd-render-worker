#!/usr/bin/env python3
"""
Tạo bộ 3 ảnh Thumbnail 16:9 thiết kế HTML/CSS riêng biệt cho Bản tin Ngày 08.12.2026,
bám sát 1-1 theo 3 Option tiêu đề trong outputs/08.12.2026/mota.txt:
  - thumbnail_A.jpg (+ thumbnail.jpg): Lãnh đạo Man City nguy cơ bị cấm, Bezos mua cổ phần Liverpool & U17 World Cup
  - thumbnail_B.jpg: CĐV tới nhà CEO Man Utd, âm mưu bắt cóc Mbappe & Thể Công Viettel hòa kịch tính
  - thumbnail_C.jpg: Sóng gió hai đội thành Manchester, Tây Ban Nha ngược dòng U17 & Đại hội 2026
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

DAY_DIR = ROOT / "outputs/08.12.2026"
IMG_DIR = DAY_DIR / "images"
QA_DIR = DAY_DIR / "qa"
CACHE_DIR = Path(os.path.expanduser("~/Library/Caches/DiemDoc/custom_thumbs_08_12"))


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
  background: rgba(8, 12, 22, 0.92);
  border: 1.5px solid rgba(0, 229, 255, 0.48);
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.5);
}}
.dd-brand img {{ width: 34px; height: 34px; border-radius: 50%; object-fit: cover; }}
.dd-brand span {{
  font-family: 'JetMono', monospace; font-size: 19px; font-weight: 800;
  letter-spacing: 0.08em; color: #F8FAFC;
}}
"""


def html_option_a() -> str:
    """Option A: Lãnh đạo Man City nguy cơ bị cấm, Bezos mua cổ phần Liverpool & U17 World Cup."""
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>{BASE_CSS}
    .hero-bg {{
      position: absolute; left: 0; top: 0; width: 1300px; height: 1080px;
      object-fit: cover; object-position: 50% 18%;
      filter: contrast(1.08) brightness(0.92);
      -webkit-mask-image: linear-gradient(90deg, black 0%, black 56%, rgba(0,0,0,0.45) 78%, transparent 100%);
      mask-image: linear-gradient(90deg, black 0%, black 56%, rgba(0,0,0,0.45) 78%, transparent 100%);
    }}
    .scrim {{
      position: absolute; inset: 0;
      background:
        linear-gradient(180deg, rgba(6,9,17,0.88) 0%, rgba(6,9,17,0.18) 28%, rgba(6,9,17,0.22) 56%, rgba(6,9,17,0.97) 100%),
        linear-gradient(90deg, rgba(6,9,17,0.40) 0%, rgba(6,9,17,0.18) 48%, rgba(6,9,17,0.95) 68%, #060911 100%);
    }}
    .top-bar {{
      position: absolute; top: 42px; left: 56px; right: 56px;
      display: flex; align-items: center; justify-content: space-between; z-index: 14;
    }}
    .top-left {{ display: flex; align-items: center; gap: 16px; }}
    .alert-stamp {{
      padding: 11px 22px; border-radius: 10px;
      background: #DC2626; color: #FFFFFF;
      font-family: 'JetMono', monospace; font-size: 20px; font-weight: 800;
      letter-spacing: 0.08em; box-shadow: 0 10px 28px rgba(220,38,38,0.45);
    }}
    .date-tag {{
      padding: 10px 20px; border-radius: 10px;
      background: rgba(0,229,255,0.14); border: 1.5px solid #00E5FF;
      color: #00E5FF; font-family: 'JetMono', monospace; font-size: 20px; font-weight: 800;
    }}
    .left-headline {{
      position: absolute; left: 56px; bottom: 48px; width: 1060px; z-index: 14;
    }}
    .kicker-row {{
      display: inline-flex; align-items: center; gap: 14px; margin-bottom: 12px;
      padding: 8px 18px; border-radius: 10px;
      background: rgba(15,23,42,0.88); border-left: 6px solid #FACC15;
    }}
    .kicker-row span {{
      font-family: 'BarlowCond', sans-serif; font-size: 32px; font-weight: 800;
      color: #FACC15; letter-spacing: 0.04em; text-transform: uppercase;
    }}
    .big-title {{
      font-family: 'AntonLocal', sans-serif; font-size: 116px; line-height: 0.96;
      color: #FFFFFF; text-transform: uppercase;
      text-shadow: 0 12px 34px rgba(0,0,0,0.95);
    }}
    .big-title .red {{ color: #EF4444; }}
    .big-title .cyan {{ color: #00E5FF; }}
    .sub-caption {{
      margin-top: 14px; font-family: 'BeVietnam', sans-serif; font-size: 27px; font-weight: 700;
      color: #E2E8F0; text-shadow: 0 4px 12px rgba(0,0,0,0.9);
    }}
    .right-col {{
      position: absolute; right: 56px; top: 136px; bottom: 48px; width: 700px;
      display: flex; flex-direction: column; gap: 26px; z-index: 14;
    }}
    .side-card {{
      position: relative; flex: 1; border-radius: 22px; overflow: hidden;
      border: 2.5px solid rgba(255,255,255,0.22);
      background: #0F172A; box-shadow: 0 24px 54px rgba(0,0,0,0.78);
    }}
    .side-card.bezos {{ border-color: rgba(0,229,255,0.85); }}
    .side-card.u17 {{ border-color: rgba(250,204,21,0.85); }}
    .side-card img {{
      width: 100%; height: 100%; object-fit: cover;
      filter: brightness(1.04) contrast(1.06);
    }}
    .side-card .grad {{
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(6,9,17,0.12) 0%, rgba(6,9,17,0.34) 45%, rgba(6,9,17,0.96) 100%);
    }}
    .pill-top {{
      position: absolute; top: 18px; left: 20px; right: 20px;
      display: flex; justify-content: space-between; align-items: center;
    }}
    .pill {{
      padding: 8px 16px; border-radius: 9px;
      font-family: 'JetMono', monospace; font-size: 18px; font-weight: 800; color: #FFFFFF;
    }}
    .pill.cyan {{ background: #0284C7; }}
    .pill.gold {{ background: #D97706; }}
    .kpi-chip {{
      padding: 8px 16px; border-radius: 9px;
      background: rgba(6,9,17,0.90); border: 1.5px solid rgba(255,255,255,0.25);
      font-family: 'JetMono', monospace; font-size: 18px; font-weight: 800; color: #FACC15;
    }}
    .card-bot {{
      position: absolute; left: 24px; right: 24px; bottom: 20px;
    }}
    .card-h {{
      font-family: 'AntonLocal', sans-serif; font-size: 50px; line-height: 1.00;
      color: #FFFFFF; text-transform: uppercase; text-shadow: 0 4px 16px rgba(0,0,0,0.95);
    }}
    .card-h .c {{ color: #38BDF8; }}
    .card-h .y {{ color: #FACC15; }}
    .card-s {{
      margin-top: 6px; font-family: 'BeVietnam', sans-serif; font-size: 21px; font-weight: 700;
      color: #CBD5E1;
    }}
    </style></head><body><div class="canvas">
      <img class="hero-bg" src="{img_url('Tin_01_1.jpg')}" alt="">
      <div class="scrim"></div>
      <div class="top-bar">
        <div class="top-left">
          <div class="dd-brand"><img src="{logo_url()}" alt=""><span>ĐIỂM ĐỌC THỂ THAO</span></div>
          <div class="alert-stamp">IFR ĐIỀU TRA • HỒ SƠ 958 TRANG</div>
        </div>
        <div class="date-tag">TIN THỂ THAO 08/12</div>
      </div>
      <div class="left-headline">
        <div class="kicker-row"><span>CƠ QUAN QUẢN LÝ BÓNG ĐÁ ANH VÀO CUỘC</span></div>
        <div class="big-title">LÃNH ĐẠO <span class="cyan">MAN CITY</span><br><span class="red">NGUY CƠ BỊ CẤM</span></div>
        <div class="sub-caption">Chủ tịch Khaldoon Al Mubarak và CEO Ferran Soriano bị đánh giá tư cách hành nghề</div>
      </div>
      <div class="right-col">
        <div class="side-card bezos">
          <img src="{img_url('Tin_02_1.jpg')}" style="object-position: center 16%;" alt="">
          <div class="grad"></div>
          <div class="pill-top">
            <div class="pill cyan">NGOẠI HẠNG ANH DUYỆT</div>
            <div class="kpi-chip">38% • ~2 TỶ BẢNG</div>
          </div>
          <div class="card-bot">
            <div class="card-h">JEFF BEZOS MUA <span class="c">LIVERPOOL</span></div>
            <div class="card-s">Kèm quyền chọn mua đứt toàn bộ CLB sau 12 tháng</div>
          </div>
        </div>
        <div class="side-card u17">
          <img src="{img_url('Tin_07_1.jpg')}" style="object-position: center 22%;" alt="">
          <div class="grad"></div>
          <div class="pill-top">
            <div class="pill gold">U17 WORLD CUP 2026</div>
            <div class="kpi-chip">ĐỦ 4 ĐỘI BÁN KẾT</div>
          </div>
          <div class="card-bot">
            <div class="card-h">NHẬT BẢN <span class="y">GỤC NGÃ</span> PHÚT 85</div>
            <div class="card-s">Pháp, Ý, Tây Ban Nha, Senegal vào bán kết U17 World Cup</div>
          </div>
        </div>
      </div>
    </div></body></html>"""


def html_option_b() -> str:
    """Option B: CĐV tới nhà CEO Man Utd, âm mưu bắt cóc Mbappe & Thể Công Viettel hòa kịch tính."""
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>{BASE_CSS}
    .left-panel {{
      position: absolute; left: 0; top: 0; width: 1120px; height: 1080px;
      clip-path: polygon(0 0, 100% 0, 84% 100%, 0 100%);
      overflow: hidden; background: #0B0F19;
    }}
    .left-panel img {{
      width: 100%; height: 100%; object-fit: cover; object-position: 45% 24%;
      filter: contrast(1.08) brightness(0.90);
    }}
    .left-panel .scrim {{
      position: absolute; inset: 0;
      background:
        linear-gradient(180deg, rgba(6,9,17,0.84) 0%, rgba(6,9,17,0.22) 32%, rgba(6,9,17,0.45) 60%, rgba(6,9,17,0.97) 100%),
        linear-gradient(90deg, rgba(6,9,17,0.60) 0%, rgba(6,9,17,0.18) 100%);
    }}
    .right-top {{
      position: absolute; right: 0; top: 0; width: 970px; height: 530px;
      clip-path: polygon(16% 0, 100% 0, 100% 100%, 2% 100%);
      overflow: hidden; background: #0B0F19;
    }}
    .right-top img {{
      width: 100%; height: 100%; object-fit: cover; object-position: 62% 18%;
      filter: contrast(1.06) brightness(0.95);
    }}
    .right-top .scrim {{
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(6,9,17,0.38) 0%, rgba(6,9,17,0.16) 44%, rgba(6,9,17,0.96) 100%);
    }}
    .right-bot {{
      position: absolute; right: 0; bottom: 0; width: 1060px; height: 534px;
      clip-path: polygon(16% 0, 100% 0, 100% 100%, 0 100%);
      overflow: hidden; background: #0B0F19;
    }}
    .right-bot img {{
      width: 100%; height: 100%; object-fit: cover; object-position: 55% 22%;
      filter: contrast(1.08) brightness(0.95);
    }}
    .right-bot .scrim {{
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(6,9,17,0.34) 0%, rgba(6,9,17,0.18) 44%, rgba(6,9,17,0.96) 100%);
    }}
    .slash-cyan {{
      position: absolute; left: 938px; top: -40px; width: 10px; height: 1180px;
      background: linear-gradient(180deg, #EF4444, #FACC15, #00E5FF);
      transform: rotate(8.4deg);
      box-shadow: 0 0 28px rgba(0,229,255,0.65); z-index: 20;
    }}
    .h-bar {{
      position: absolute; left: 950px; right: 0; top: 533px; height: 8px;
      background: linear-gradient(90deg, #FACC15, #00E5FF);
      box-shadow: 0 0 22px rgba(250,204,21,0.65); z-index: 20;
    }}
    .top-brand {{
      position: absolute; top: 38px; left: 48px; z-index: 25;
      display: flex; align-items: center; gap: 14px;
    }}
    .pill-hot {{
      padding: 10px 20px; border-radius: 10px;
      background: #DC2626; color: #FFFFFF;
      font-family: 'JetMono', monospace; font-size: 19px; font-weight: 800;
      box-shadow: 0 8px 22px rgba(220,38,38,0.5);
    }}
    .left-copy {{
      position: absolute; left: 48px; bottom: 48px; width: 820px; z-index: 25;
    }}
    .deal-chip {{
      display: inline-block; padding: 8px 16px; border-radius: 8px; margin-bottom: 12px;
      background: rgba(250,204,21,0.16); border: 1.5px solid #FACC15;
      color: #FACC15; font-family: 'JetMono', monospace; font-size: 20px; font-weight: 800;
    }}
    .left-h {{
      font-family: 'AntonLocal', sans-serif; font-size: 102px; line-height: 0.96;
      color: #FFFFFF; text-transform: uppercase; text-shadow: 0 10px 28px rgba(0,0,0,0.95);
    }}
    .left-h .y {{ color: #FACC15; }}
    .left-sub {{
      margin-top: 12px; font-family: 'BeVietnam', sans-serif; font-size: 25px; font-weight: 700;
      color: #E2E8F0;
    }}
    .rt-copy {{
      position: absolute; right: 48px; top: 38px; width: 730px; height: 460px; z-index: 25;
      display: flex; flex-direction: column; justify-content: space-between; align-items: flex-end; text-align: right;
    }}
    .badge-amber {{
      padding: 9px 18px; border-radius: 9px;
      background: #F59E0B; color: #060911;
      font-family: 'JetMono', monospace; font-size: 18px; font-weight: 900;
    }}
    .rt-title {{
      font-family: 'AntonLocal', sans-serif; font-size: 64px; line-height: 0.98;
      color: #FFFFFF; text-transform: uppercase; text-shadow: 0 6px 20px rgba(0,0,0,0.95);
    }}
    .rt-title .r {{ color: #F87171; }}
    .rt-sub {{ font-size: 22px; font-weight: 700; color: #E2E8F0; margin-top: 6px; }}
    .rb-copy {{
      position: absolute; right: 48px; bottom: 42px; width: 770px; height: 455px; z-index: 25;
      display: flex; flex-direction: column; justify-content: space-between; align-items: flex-end; text-align: right;
    }}
    .badge-cyan {{
      padding: 9px 18px; border-radius: 9px;
      background: #0284C7; color: #FFFFFF;
      font-family: 'JetMono', monospace; font-size: 18px; font-weight: 800;
    }}
    .rb-title {{
      font-family: 'AntonLocal', sans-serif; font-size: 64px; line-height: 0.98;
      color: #FFFFFF; text-transform: uppercase; text-shadow: 0 6px 20px rgba(0,0,0,0.95);
    }}
    .rb-title .c {{ color: #00E5FF; }}
    </style></head><body><div class="canvas">
      <div class="left-panel">
        <img src="{img_url('Tin_03_2.jpg')}" alt="">
        <div class="scrim"></div>
      </div>
      <div class="right-top">
        <img src="{img_url('Tin_06_2.jpg')}" alt="">
        <div class="scrim"></div>
      </div>
      <div class="right-bot">
        <img src="{img_url('Tin_16_1.jpg')}" alt="">
        <div class="scrim"></div>
      </div>
      <div class="slash-cyan"></div>
      <div class="h-bar"></div>
      <div class="top-brand">
        <div class="dd-brand"><img src="{logo_url()}" alt=""><span>ĐIỂM ĐỌC • 08/12</span></div>
        <div class="pill-hot">BÃO TỐ OLD TRAFFORD</div>
      </div>
      <div class="left-copy">
        <div class="deal-chip">TIN ĐỒN THÂU TÓM 10 TỶ USD</div>
        <div class="left-h">CĐV TỚI NHÀ<br><span class="y">CEO MAN UTD</span></div>
        <div class="left-sub">An ninh chặn cổng nhà Omar Berrada giữa sức ép Saudi Arabia hỏi mua</div>
      </div>
      <div class="rt-copy">
        <div class="badge-amber">CẢNH SÁT PHÁP PHÁ ÁN</div>
        <div>
          <div class="rt-title">ÂM MƯU BẮT CÓC <span class="r">MBAPPÉ</span></div>
          <div class="rt-sub">6 nghi phạm tuổi teen bị bắt, kẻ cầm đầu chỉ đạo từ nhà tù</div>
        </div>
      </div>
      <div class="rb-copy">
        <div class="badge-cyan">V-LEAGUE • 15 TRẬN KHÔNG THẮNG</div>
        <div>
          <div class="rb-title">THỂ CÔNG VIETTEL <span class="c">HÒA 1-1</span></div>
          <div class="rt-sub">Khuất Văn Khang ghi bàn, Đà Nẵng gỡ hòa gây tranh cãi VAR</div>
        </div>
      </div>
    </div></body></html>"""


def html_option_c() -> str:
    """Option C: Sóng gió hai đội thành Manchester, Tây Ban Nha ngược dòng U17 & Đại hội 2026."""
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>{BASE_CSS}
    .bg-grid {{
      position: absolute; inset: 0;
      background:
        radial-gradient(circle at 18% 20%, rgba(0,229,255,0.18), transparent 45%),
        radial-gradient(circle at 82% 80%, rgba(245,158,11,0.15), transparent 46%),
        linear-gradient(135deg, #050811 0%, #0A1122 100%);
    }}
    .wrap {{
      position: relative; width: 1920px; height: 1080px; padding: 36px 46px;
      display: grid; grid-template-rows: auto minmax(0, 1fr); gap: 22px; z-index: 5;
    }}
    .hdr {{
      display: flex; align-items: center; justify-content: space-between;
    }}
    .hdr-mid {{
      font-family: 'BarlowCond', sans-serif; font-size: 36px; font-weight: 800;
      color: #FACC15; letter-spacing: 0.06em; text-transform: uppercase;
    }}
    .hdr-right {{
      padding: 10px 22px; border-radius: 10px;
      background: rgba(0,229,255,0.14); border: 1.5px solid #00E5FF;
      color: #00E5FF; font-family: 'JetMono', monospace; font-size: 20px; font-weight: 800;
    }}
    .bento {{
      display: grid; grid-template-columns: 1.12fr 0.88fr; gap: 24px; min-height: 0; height: 100%;
    }}
    .man-card {{
      position: relative; border-radius: 24px; overflow: hidden;
      border: 2.5px solid rgba(0,229,255,0.75);
      background: #0F172A; box-shadow: 0 24px 60px rgba(0,0,0,0.8);
      display: grid; grid-template-rows: minmax(0, 1fr) minmax(0, 1fr); min-height: 0; height: 100%;
    }}
    .man-half {{ position: relative; overflow: hidden; min-height: 0; }}
    .man-half img {{
      width: 100%; height: 100%; object-fit: cover;
      filter: contrast(1.06) brightness(0.92);
    }}
    .man-half .g {{
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(6,9,17,0.18) 0%, rgba(6,9,17,0.82) 100%);
    }}
    .man-divider {{
      position: absolute; left: 0; right: 0; top: 50%; height: 4px;
      background: linear-gradient(90deg, #00E5FF, #EF4444);
      z-index: 8; box-shadow: 0 0 18px rgba(0,229,255,0.7);
    }}
    .man-tag {{
      position: absolute; top: 18px; left: 22px; z-index: 10;
      padding: 7px 15px; border-radius: 8px;
      font-family: 'JetMono', monospace; font-size: 17px; font-weight: 800; color: #FFFFFF;
    }}
    .man-tag.city {{ background: #0284C7; }}
    .man-tag.utd {{ background: #DC2626; }}
    .man-overlay {{
      position: absolute; left: 28px; right: 28px; bottom: 26px; z-index: 12;
      padding: 20px 26px; border-radius: 18px;
      background: rgba(6,9,17,0.90); border: 1.5px solid rgba(255,255,255,0.18);
      backdrop-filter: blur(8px);
    }}
    .man-title {{
      font-family: 'AntonLocal', sans-serif; font-size: 74px; line-height: 0.96;
      color: #FFFFFF; text-transform: uppercase;
    }}
    .man-title .c {{ color: #00E5FF; }}
    .man-title .r {{ color: #EF4444; }}
    .man-sub {{
      margin-top: 8px; font-size: 22px; font-weight: 700; color: #CBD5E1;
    }}
    .right-col {{
      display: grid; grid-template-rows: minmax(0, 1fr) minmax(0, 1fr); gap: 24px; min-height: 0; height: 100%;
    }}
    .rcard {{
      position: relative; border-radius: 22px; overflow: hidden; min-height: 0;
      border: 2.5px solid rgba(255,255,255,0.22);
      background: #0F172A; box-shadow: 0 22px 52px rgba(0,0,0,0.75);
    }}
    .rcard.u17 {{ border-color: rgba(250,204,21,0.85); }}
    .rcard.dh {{ border-color: rgba(16,185,129,0.85); }}
    .rcard img {{
      width: 100%; height: 100%; object-fit: cover;
      filter: contrast(1.06) brightness(0.94);
    }}
    .rcard .shade {{
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(6,9,17,0.18) 0%, rgba(6,9,17,0.42) 48%, rgba(6,9,17,0.97) 100%);
    }}
    .rtop {{
      position: absolute; top: 18px; left: 20px; right: 20px;
      display: flex; justify-content: space-between; align-items: center;
    }}
    .rpill {{
      padding: 8px 15px; border-radius: 8px;
      font-family: 'JetMono', monospace; font-size: 17px; font-weight: 800; color: #FFFFFF;
    }}
    .rpill.y {{ background: #D97706; }}
    .rpill.g {{ background: #059669; }}
    .rstat {{
      padding: 8px 15px; border-radius: 8px;
      background: rgba(6,9,17,0.90); border: 1.5px solid rgba(255,255,255,0.24);
      font-family: 'JetMono', monospace; font-size: 17px; font-weight: 800; color: #FACC15;
    }}
    .rbot {{
      position: absolute; left: 22px; right: 22px; bottom: 20px;
    }}
    .rtitle {{
      font-family: 'AntonLocal', sans-serif; font-size: 52px; line-height: 0.98;
      color: #FFFFFF; text-transform: uppercase;
    }}
    .rtitle .y {{ color: #FACC15; }}
    .rtitle .g {{ color: #34D399; }}
    .rsub {{ margin-top: 6px; font-size: 20px; font-weight: 700; color: #E2E8F0; }}
    </style></head><body><div class="canvas">
      <div class="bg-grid"></div>
      <div class="wrap">
        <div class="hdr">
          <div class="dd-brand"><img src="{logo_url()}" alt=""><span>ĐIỂM ĐỌC THỂ THAO</span></div>
          <div class="hdr-mid">TOÀN CẢNH BÓNG ĐÁ THẾ GIỚI &amp; ĐẠI HỘI 2026</div>
          <div class="hdr-right">BẢN TIN 08/12</div>
        </div>
        <div class="bento">
          <div class="man-card">
            <div class="man-half">
              <img src="{img_url('Tin_01_1.jpg')}" style="object-position: center 20%;" alt="">
              <div class="g"></div>
              <div class="man-tag city">MAN CITY • IFR ĐIỀU TRA LÃNH ĐẠO</div>
            </div>
            <div class="man-half">
              <img src="{img_url('Tin_03_3.jpg')}" style="object-position: center 24%;" alt="">
              <div class="g"></div>
              <div class="man-tag utd">MAN UTD • BÃO BIỂU TÌNH &amp; TIN ĐỒN 10 TỶ USD</div>
            </div>
            <div class="man-divider"></div>
            <div class="man-overlay">
              <div class="man-title">SÓNG GIÓ <span class="c">MAN CITY</span><br>&amp; BÃO TỐ <span class="r">MAN UTD</span></div>
              <div class="man-sub">Hai nửa thành Manchester cùng rúng động trước biến cố thượng tầng</div>
            </div>
          </div>
          <div class="right-col">
            <div class="rcard u17">
              <img src="{img_url('Tin_08_3.jpg')}" style="object-position: center 20%;" alt="">
              <div class="shade"></div>
              <div class="rtop">
                <div class="rpill y">U17 WORLD CUP</div>
                <div class="rstat">2-2 • 4-3 PEN</div>
              </div>
              <div class="rbot">
                <div class="rtitle">TÂY BAN NHA <span class="y">NGƯỢC DÒNG</span></div>
                <div class="rsub">Hạ Argentina trên chấm 11m; Ý và Pháp cùng vào bán kết</div>
              </div>
            </div>
            <div class="rcard dh">
              <img src="{img_url('Tin_19_1.jpg')}" style="object-position: center 20%;" alt="">
              <div class="shade"></div>
              <div class="rtop">
                <div class="rpill g">ĐẠI HỘI 2026</div>
                <div class="rstat">TP.HCM 175 HCV • 176 KG</div>
              </div>
              <div class="rbot">
                <div class="rtitle">TRẦN MINH TRÍ <span class="g">PHÁ KỶ LỤC</span></div>
                <div class="rsub">Giành cú đúp HCV cử tạ hạng 71 kg, Thanh Thúy vào bán kết</div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div></body></html>"""


SPECS = [
    ("Option A | Lãnh đạo Man City nguy cơ bị cấm, Bezos mua cổ phần Liverpool & U17 World Cup", "thumbnail_A.jpg", html_option_a),
    ("Option B | CĐV tới nhà CEO Man Utd, âm mưu bắt cóc Mbappe & Thể Công Viettel hòa kịch tính", "thumbnail_B.jpg", html_option_b),
    ("Option C | Sóng gió hai đội thành Manchester, Tây Ban Nha ngược dòng U17 & Đại hội 2026", "thumbnail_C.jpg", html_option_c),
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

    preview_p = QA_DIR / "thumbnails_preview_08_12.jpg"
    sheet.save(preview_p, quality=90)
    print(f"[QA] Đã xuất bảng so sánh 3 ảnh: {preview_p}")


if __name__ == "__main__":
    main()
