#!/usr/bin/env python3
"""
Tạo bộ 3 ảnh Thumbnail 16:9 thiết kế HTML/CSS riêng biệt cho Bản tin Ngày 10.12.2026,
bám sát 1-1 theo 3 Option tiêu đề trong outputs/10.12.2026/mota.txt:
  - thumbnail_A.jpg (+ thumbnail.jpg): Mbappé phá kỷ lục Messi hạ Arsenal, Liverpool thua sốc & Man Utd đổi chủ?
  - thumbnail_B.jpg: Real Madrid vùi dập Arsenal, Eriksen giải nghệ & TP.HCM vượt 500 huy chương
  - thumbnail_C.jpg: Cú sốc Champions League: Real hạ Arsenal, Liverpool gục ngã & Saudi hỏi mua M.U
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

DAY_DIR = ROOT / "outputs/10.12.2026"
IMG_DIR = DAY_DIR / "images"
QA_DIR = DAY_DIR / "qa"
CACHE_DIR = Path(os.path.expanduser("~/Library/Caches/DiemDoc/custom_thumbs_10_12"))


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
  border: 1.5px solid rgba(0, 229, 255, 0.52);
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.55);
}}
.dd-brand img {{ width: 34px; height: 34px; border-radius: 50%; object-fit: cover; }}
.dd-brand span {{
  font-family: 'JetMono', monospace; font-size: 19px; font-weight: 800;
  letter-spacing: 0.08em; color: #F8FAFC;
}}
"""


def html_option_a() -> str:
    """Option A: Mbappé phá kỷ lục Messi hạ Arsenal, Liverpool thua sốc & Man Utd đổi chủ?"""
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>{BASE_CSS}
    .bg-hero {{
      position: absolute; left: 0; top: 0; width: 1230px; height: 1080px;
      object-fit: cover; object-position: 50% 15%;
      filter: contrast(1.08) brightness(0.95);
      -webkit-mask-image: linear-gradient(90deg, black 0%, black 66%, rgba(0,0,0,0.42) 86%, transparent 100%);
      mask-image: linear-gradient(90deg, black 0%, black 66%, rgba(0,0,0,0.42) 86%, transparent 100%);
    }}
    .scrim {{
      position: absolute; inset: 0;
      background:
        linear-gradient(180deg, rgba(6,9,17,0.84) 0%, rgba(6,9,17,0.12) 28%, rgba(6,9,17,0.32) 56%, rgba(6,9,17,0.97) 100%),
        linear-gradient(90deg, rgba(6,9,17,0.30) 0%, rgba(6,9,17,0.14) 48%, rgba(6,9,17,0.96) 64%, #060911 100%);
    }}
    .top-bar {{
      position: absolute; top: 38px; left: 50px; right: 50px;
      display: flex; align-items: center; justify-content: space-between; z-index: 20;
    }}
    .top-left {{ display: flex; align-items: center; gap: 16px; }}
    .ucl-pill {{
      padding: 10px 20px; border-radius: 10px;
      background: linear-gradient(90deg, #0284C7, #00E5FF); color: #050811;
      font-family: 'JetMono', monospace; font-size: 19px; font-weight: 900;
      letter-spacing: 0.05em; box-shadow: 0 8px 24px rgba(0,229,255,0.4);
    }}
    .date-tag {{
      padding: 10px 20px; border-radius: 10px;
      background: rgba(6,9,17,0.88); border: 1.5px solid #00E5FF;
      color: #00E5FF; font-family: 'JetMono', monospace; font-size: 20px; font-weight: 800;
    }}
    .score-hud {{
      position: absolute; left: 50px; top: 138px; z-index: 20;
      display: inline-flex; align-items: center; gap: 20px;
      padding: 14px 26px; border-radius: 16px;
      background: rgba(7,11,20,0.92); border: 2px solid rgba(0,229,255,0.68);
      box-shadow: 0 16px 36px rgba(0,0,0,0.72);
    }}
    .team-lbl {{
      font-family: 'BarlowCond', sans-serif; font-size: 38px; font-weight: 800;
      letter-spacing: 0.04em; color: #FFFFFF;
    }}
    .team-lbl.ars {{ color: #FCA5A5; }}
    .score-num {{
      padding: 4px 20px; border-radius: 10px;
      background: linear-gradient(135deg, #00E5FF, #0284C7);
      font-family: 'AntonLocal', sans-serif; font-size: 50px; line-height: 1; color: #050811;
    }}
    .record-badge {{
      position: absolute; left: 50px; top: 236px; z-index: 20;
      padding: 8px 18px; border-radius: 10px;
      background: rgba(250,204,21,0.16); border: 1.5px solid rgba(250,204,21,0.75);
      font-family: 'JetMono', monospace; font-size: 18px; font-weight: 900; color: #FACC15;
    }}
    .left-copy {{
      position: absolute; left: 50px; bottom: 44px; width: 1060px; z-index: 20;
    }}
    .kicker {{
      display: inline-block; padding: 8px 18px; border-radius: 8px; margin-bottom: 14px;
      background: rgba(0,229,255,0.16); border-left: 6px solid #00E5FF;
      font-family: 'BarlowCond', sans-serif; font-size: 31px; font-weight: 800;
      color: #38BDF8; text-transform: uppercase; letter-spacing: 0.04em;
    }}
    .hero-h {{
      font-family: 'AntonLocal', sans-serif; font-size: 112px; line-height: 0.95;
      color: #FFFFFF; text-transform: uppercase; text-shadow: 0 10px 30px rgba(0,0,0,0.95);
    }}
    .hero-h .c {{ color: #00E5FF; }}
    .hero-h .y {{ color: #FACC15; }}
    .hero-sub {{
      margin-top: 14px; font-size: 25px; font-weight: 700; color: #E2E8F0;
      text-shadow: 0 4px 12px rgba(0,0,0,0.9);
    }}
    .right-col {{
      position: absolute; right: 50px; top: 132px; bottom: 44px; width: 710px;
      display: flex; flex-direction: column; gap: 22px; z-index: 20;
    }}
    .rcard {{
      position: relative; flex: 1; border-radius: 22px; overflow: hidden;
      background: #0F172A; box-shadow: 0 24px 54px rgba(0,0,0,0.82);
    }}
    .rcard.red {{ border: 3px solid rgba(239,68,68,0.9); }}
    .rcard.gold {{ border: 3px solid rgba(250,204,21,0.9); }}
    .rcard img {{
      width: 100%; height: 100%; object-fit: cover; filter: contrast(1.06) brightness(0.92);
    }}
    .rcard .grad {{
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(6,9,17,0.16) 0%, rgba(6,9,17,0.44) 48%, rgba(6,9,17,0.97) 100%);
    }}
    .rtop {{
      position: absolute; top: 18px; left: 20px; right: 20px;
      display: flex; justify-content: space-between; align-items: center;
    }}
    .rpill {{
      padding: 8px 16px; border-radius: 9px;
      font-family: 'JetMono', monospace; font-size: 18px; font-weight: 800; color: #FFFFFF;
    }}
    .rpill.red {{ background: #DC2626; }}
    .rpill.gold {{ background: #D97706; }}
    .rkpi {{
      padding: 8px 16px; border-radius: 9px;
      background: rgba(6,9,17,0.92); border: 1.5px solid rgba(255,255,255,0.28);
      font-family: 'JetMono', monospace; font-size: 19px; font-weight: 900; color: #FACC15;
    }}
    .rbot {{ position: absolute; left: 24px; right: 24px; bottom: 20px; }}
    .rh {{
      font-family: 'AntonLocal', sans-serif; font-size: 54px; line-height: 0.98;
      color: #FFFFFF; text-transform: uppercase; text-shadow: 0 4px 16px rgba(0,0,0,0.95);
    }}
    .rh .r {{ color: #F87171; }}
    .rh .y {{ color: #FACC15; }}
    .rs {{ margin-top: 6px; font-size: 21px; font-weight: 700; color: #CBD5E1; }}
    </style></head><body><div class="canvas">
      <img class="bg-hero" src="{img_url('Tin_01_1.jpg')}" alt="">
      <div class="scrim"></div>
      <div class="top-bar">
        <div class="top-left">
          <div class="dd-brand"><img src="{logo_url()}" alt=""><span>ĐIỂM ĐỌC THỂ THAO</span></div>
          <div class="ucl-pill">CHAMPIONS LEAGUE • VÉ SỚM 1/8</div>
        </div>
        <div class="date-tag">BẢN TIN 10/12</div>
      </div>
      <div class="score-hud">
        <div class="team-lbl ars">ARSENAL</div>
        <div class="score-num">2 - 4</div>
        <div class="team-lbl">REAL MADRID</div>
      </div>
      <div class="record-badge">★ 78 BÀN C1 TRƯỚC TUỔI 28 — VƯỢT KỶ LỤC MESSI</div>
      <div class="left-copy">
        <div class="kicker">MBAPPÉ CÚ ĐÚP • REAL TOÀN THẮNG 6 TRẬN</div>
        <div class="hero-h">MBAPPÉ <span class="y">PHÁ KỶ LỤC</span><br><span class="c">NHẤN CHÌM</span> ARSENAL</div>
        <div class="hero-sub">Hiệp một bùng nổ sáu bàn đưa Real Madrid thành đội đầu tiên vào thẳng vòng 1/8</div>
      </div>
      <div class="right-col">
        <div class="rcard red">
          <img src="{img_url('Tin_03_1.jpg')}" style="object-position: center 20%;" alt="">
          <div class="grad"></div>
          <div class="rtop">
            <div class="rpill red">ANFIELD THẤT THỦ</div>
            <div class="rkpi">PHÚT 80 &amp; 89</div>
          </div>
          <div class="rbot">
            <div class="rh">LIVERPOOL THUA SỐC <span class="r">1 - 2</span></div>
            <div class="rs">Porto thắng ngược lịch sử ngay trong đêm tri ân cố tiền đạo Diogo Jota</div>
          </div>
        </div>
        <div class="rcard gold">
          <img src="{img_url('Tin_05_1.jpg')}" style="object-position: center 22%;" alt="">
          <div class="grad"></div>
          <div class="rtop">
            <div class="rpill gold">OLD TRAFFORD RÚNG ĐỘNG</div>
            <div class="rkpi">ĐỊNH GIÁ 10 TỶ USD</div>
          </div>
          <div class="rbot">
            <div class="rh">MAN UTD <span class="y">ĐỔI CHỦ?</span></div>
            <div class="rs">Nhà đầu tư Arab Saudi thăm dò mua lại Quỷ đỏ giá 6,16–7,7 tỷ bảng</div>
          </div>
        </div>
      </div>
    </div></body></html>"""


def html_option_b() -> str:
    """Option B: Real Madrid vùi dập Arsenal, Eriksen giải nghệ & TP.HCM vượt 500 huy chương."""
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>{BASE_CSS}
    .canvas {{
      background: radial-gradient(circle at 18% 12%, rgba(0,229,255,0.15), transparent 46%),
                  radial-gradient(circle at 86% 88%, rgba(250,204,21,0.14), transparent 45%), #050811;
    }}
    .top-hdr {{
      position: absolute; top: 34px; left: 46px; right: 46px; z-index: 30;
      display: flex; align-items: center; justify-content: space-between;
    }}
    .hdr-center {{
      padding: 9px 26px; border-radius: 999px;
      background: rgba(10,16,30,0.92); border: 1.5px solid rgba(0,229,255,0.55);
      font-family: 'BarlowCond', sans-serif; font-size: 30px; font-weight: 800;
      letter-spacing: 0.08em; color: #38BDF8; text-transform: uppercase;
    }}
    .hdr-date {{
      padding: 10px 22px; border-radius: 10px;
      background: #0284C7; color: #FFFFFF;
      font-family: 'JetMono', monospace; font-size: 20px; font-weight: 800;
    }}
    .bento {{
      position: absolute; top: 112px; left: 46px; right: 46px; bottom: 42px;
      display: grid; grid-template-columns: 1.25fr 1fr; grid-template-rows: 1fr 1fr; gap: 22px;
    }}
    .box {{
      position: relative; border-radius: 24px; overflow: hidden;
      background: #0F172A; box-shadow: 0 24px 52px rgba(0,0,0,0.85);
    }}
    .box.main {{ grid-row: 1 / 3; border: 3px solid rgba(0,229,255,0.88); }}
    .box.eriksen {{ border: 3px solid rgba(244,63,94,0.85); }}
    .box.dh {{ border: 3px solid rgba(250,204,21,0.88); }}
    .box img {{
      width: 100%; height: 100%; object-fit: cover; filter: contrast(1.06) brightness(0.92);
    }}
    .box .shade {{
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(6,9,17,0.18) 0%, rgba(6,9,17,0.38) 46%, rgba(6,9,17,0.98) 100%);
    }}
    .box-top {{
      position: absolute; top: 22px; left: 24px; right: 24px;
      display: flex; justify-content: space-between; align-items: center;
    }}
    .bpill {{
      padding: 9px 18px; border-radius: 10px;
      font-family: 'JetMono', monospace; font-size: 18px; font-weight: 900; color: #050811;
    }}
    .bpill.c {{ background: #00E5FF; }}
    .bpill.r {{ background: #FB7185; }}
    .bpill.y {{ background: #FACC15; }}
    .bkpi {{
      padding: 8px 16px; border-radius: 10px;
      background: rgba(6,9,17,0.92); border: 1.5px solid rgba(255,255,255,0.28);
      font-family: 'JetMono', monospace; font-size: 18px; font-weight: 800; color: #FFFFFF;
    }}
    .box-bot {{
      position: absolute; left: 28px; right: 28px; bottom: 26px;
    }}
    .bscore {{
      display: inline-block; padding: 6px 20px; border-radius: 10px; margin-bottom: 12px;
      background: rgba(0,229,255,0.16); border: 2px solid #00E5FF;
      font-family: 'AntonLocal', sans-serif; font-size: 56px; line-height: 1; color: #00E5FF;
    }}
    .bh {{
      font-family: 'AntonLocal', sans-serif; font-size: 56px; line-height: 0.98;
      color: #FFFFFF; text-transform: uppercase; text-shadow: 0 6px 18px rgba(0,0,0,0.95);
    }}
    .bh.big {{ font-size: 86px; line-height: 0.96; }}
    .bh .c {{ color: #00E5FF; }}
    .bh .r {{ color: #FB7185; }}
    .bh .y {{ color: #FACC15; }}
    .bs {{
      margin-top: 8px; font-size: 22px; font-weight: 700; color: #CBD5E1; line-height: 1.32;
    }}
    </style></head><body><div class="canvas">
      <div class="top-hdr">
        <div class="dd-brand"><img src="{logo_url()}" alt=""><span>ĐIỂM ĐỌC THỂ THAO</span></div>
        <div class="hdr-center">CHAMPIONS LEAGUE • TƯỞNG NIỆM • ĐẠI HỘI 2026</div>
        <div class="hdr-date">TIN 10/12</div>
      </div>
      <div class="bento">
        <div class="box main">
          <img src="{img_url('Tin_01_2.jpg')}" style="object-position: 50% 18%;" alt="">
          <div class="shade"></div>
          <div class="box-top">
            <div class="bpill c">EMIRATES • LƯỢT 6 C1</div>
            <div class="bkpi">18 ĐIỂM TUYỆT ĐỐI</div>
          </div>
          <div class="box-bot">
            <div class="bscore">REAL MADRID 4 - 2 ARSENAL</div>
            <div class="bh big">REAL <span class="c">VÙI DẬP</span><br>ARSENAL TẠI LONDON</div>
            <div class="bs">HLV José Mourinho cùng cú đúp của Mbappé đẩy Pháo thủ chạm kỷ lục buồn 63 năm</div>
          </div>
        </div>
        <div class="box eriksen">
          <img src="{img_url('Tin_07_1.jpg')}" style="object-position: 50% 16%;" alt="">
          <div class="shade"></div>
          <div class="box-top">
            <div class="bpill r">KHÉP LẠI 16 NĂM</div>
            <div class="bkpi">151 TRẬN ĐAN MẠCH</div>
          </div>
          <div class="box-bot">
            <div class="bh">ERIKSEN <span class="r">GIẢI NGHỆ</span> TUỔI 34</div>
            <div class="bs">Cựu sao Man Utd treo giày sau hai lần gặp biến cố ngừng tim trên sân</div>
          </div>
        </div>
        <div class="box dh">
          <img src="{img_url('Tin_17_1.jpg')}" style="object-position: 50% 25%;" alt="">
          <div class="shade"></div>
          <div class="box-top">
            <div class="bpill y">ĐẠI HỘI TOÀN QUỐC</div>
            <div class="bkpi">190 HCV • 532 HC</div>
          </div>
          <div class="box-bot">
            <div class="bh">TP.HCM <span class="y">VƯỢT 500</span> HUY CHƯƠNG</div>
            <div class="bs">Hà Nội đạt 159 HCV; lực sĩ Trần Đình Thắng phá kỷ lục quốc gia 206 kg</div>
          </div>
        </div>
      </div>
    </div></body></html>"""


def html_option_c() -> str:
    """Option C: Cú sốc Champions League: Real hạ Arsenal, Liverpool gục ngã & Saudi hỏi mua M.U."""
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>{BASE_CSS}
    .canvas {{
      background: radial-gradient(circle at 50% 14%, rgba(0,229,255,0.20), transparent 52%), #050811;
    }}
    .banner-top {{
      position: absolute; top: 34px; left: 48px; right: 48px; z-index: 30;
      display: flex; align-items: center; justify-content: space-between;
    }}
    .alert-pill {{
      padding: 10px 26px; border-radius: 12px;
      background: linear-gradient(90deg, #DC2626, #F97316);
      font-family: 'BarlowCond', sans-serif; font-size: 32px; font-weight: 800;
      letter-spacing: 0.06em; color: #FFFFFF; text-transform: uppercase;
      box-shadow: 0 10px 26px rgba(220,38,38,0.45);
    }}
    .date-pill {{
      padding: 10px 22px; border-radius: 10px;
      background: rgba(8,12,22,0.92); border: 1.5px solid #00E5FF;
      font-family: 'JetMono', monospace; font-size: 20px; font-weight: 800; color: #00E5FF;
    }}
    .trio-wrap {{
      position: absolute; top: 112px; left: 48px; right: 48px; bottom: 42px;
      display: grid; grid-template-columns: 1fr 1.24fr 1fr; gap: 22px;
    }}
    .card {{
      position: relative; border-radius: 24px; overflow: hidden;
      background: #0F172A; box-shadow: 0 26px 56px rgba(0,0,0,0.85);
    }}
    .card.left {{ border: 3px solid rgba(239,68,68,0.88); }}
    .card.center {{ border: 4px solid #00E5FF; box-shadow: 0 0 42px rgba(0,229,255,0.28); }}
    .card.right {{ border: 3px solid rgba(250,204,21,0.88); }}
    .card img {{
      width: 100%; height: 100%; object-fit: cover; filter: contrast(1.08) brightness(0.92);
    }}
    .card .shade {{
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(5,8,17,0.22) 0%, rgba(5,8,17,0.40) 48%, rgba(5,8,17,0.98) 100%);
    }}
    .card-top {{
      position: absolute; top: 20px; left: 20px; right: 20px;
      display: flex; justify-content: space-between; align-items: center;
    }}
    .pill {{
      padding: 8px 14px; border-radius: 9px;
      font-family: 'JetMono', monospace; font-size: 16px; font-weight: 900; color: #050811;
    }}
    .pill.c {{ background: #00E5FF; }}
    .pill.r {{ background: #EF4444; color: #FFFFFF; }}
    .pill.y {{ background: #FACC15; }}
    .stat {{
      padding: 8px 14px; border-radius: 9px;
      background: rgba(5,8,17,0.92); border: 1.5px solid rgba(255,255,255,0.26);
      font-family: 'JetMono', monospace; font-size: 16px; font-weight: 800; color: #FFFFFF;
    }}
    .card-bot {{
      position: absolute; left: 24px; right: 24px; bottom: 26px;
    }}
    .center-score {{
      display: inline-block; padding: 8px 20px; border-radius: 12px; margin-bottom: 12px;
      background: linear-gradient(135deg, #00E5FF, #0284C7);
      font-family: 'AntonLocal', sans-serif; font-size: 62px; line-height: 1; color: #050811;
    }}
    .side-score {{
      display: inline-block; padding: 6px 16px; border-radius: 10px; margin-bottom: 10px;
      background: rgba(239,68,68,0.2); border: 1.5px solid #EF4444;
      font-family: 'AntonLocal', sans-serif; font-size: 48px; line-height: 1; color: #F87171;
    }}
    .side-score.gold {{
      background: rgba(250,204,21,0.18); border-color: #FACC15; color: #FACC15;
    }}
    .ctitle {{
      font-family: 'AntonLocal', sans-serif; font-size: 56px; line-height: 0.98;
      color: #FFFFFF; text-transform: uppercase; text-shadow: 0 6px 18px rgba(0,0,0,0.95);
    }}
    .ctitle.big {{ font-size: 68px; }}
    .ctitle .c {{ color: #00E5FF; }}
    .ctitle .r {{ color: #F87171; }}
    .ctitle .y {{ color: #FACC15; }}
    .csub {{
      margin-top: 8px; font-size: 20px; font-weight: 700; color: #CBD5E1; line-height: 1.32;
    }}
    </style></head><body><div class="canvas">
      <div class="banner-top">
        <div class="dd-brand"><img src="{logo_url()}" alt=""><span>ĐIỂM ĐỌC THỂ THAO</span></div>
        <div class="alert-pill">CÚ SỐC CHAMPIONS LEAGUE &amp; NGOẠI HẠNG ANH</div>
        <div class="date-pill">BẢN TIN 10/12</div>
      </div>
      <div class="trio-wrap">
        <div class="card left">
          <img src="{img_url('Tin_03_1.jpg')}" style="object-position: center 20%;" alt="">
          <div class="shade"></div>
          <div class="card-top">
            <div class="pill r">ANFIELD</div>
            <div class="stat">THUA NGƯỢC PHÚT 89</div>
          </div>
          <div class="card-bot">
            <div class="side-score">LIV 1 - 2 POR</div>
            <div class="ctitle">LIVERPOOL<br><span class="r">GỤC NGÃ</span></div>
            <div class="csub">Porto thắng lịch sử tại Anh trong đêm tri ân Diogo Jota</div>
          </div>
        </div>
        <div class="card center">
          <img src="{img_url('Tin_01_1.jpg')}" style="object-position: 50% 18%;" alt="">
          <div class="shade"></div>
          <div class="card-top">
            <div class="pill c">EMIRATES</div>
            <div class="stat">18 ĐIỂM • VÒNG 1/8</div>
          </div>
          <div class="card-bot">
            <div class="center-score">REAL 4 - 2 ARS</div>
            <div class="ctitle big">REAL <span class="c">HẠ GỤC</span><br>ARSENAL</div>
            <div class="csub">Mbappé lập cú đúp vượt kỷ lục Messi, Real toàn thắng 6 trận</div>
          </div>
        </div>
        <div class="card right">
          <img src="{img_url('Tin_05_1.jpg')}" style="object-position: center 22%;" alt="">
          <div class="shade"></div>
          <div class="card-top">
            <div class="pill y">OLD TRAFFORD</div>
            <div class="stat">8–10 TỶ USD</div>
          </div>
          <div class="card-bot">
            <div class="side-score gold">ARAB SAUDI</div>
            <div class="ctitle">HỎI MUA<br><span class="y">MAN UTD</span></div>
            <div class="csub">Định giá tới 7,7 tỷ bảng; tương lai Glazer và Ratcliffe lung lay</div>
          </div>
        </div>
      </div>
    </div></body></html>"""


SPECS = [
    ("Option A | Mbappé phá kỷ lục Messi hạ Arsenal, Liverpool thua sốc & Man Utd đổi chủ?", "thumbnail_A.jpg", html_option_a),
    ("Option B | Real Madrid vùi dập Arsenal, Eriksen giải nghệ & TP.HCM vượt 500 huy chương", "thumbnail_B.jpg", html_option_b),
    ("Option C | Cú sốc Champions League: Real hạ Arsenal, Liverpool gục ngã & Saudi hỏi mua M.U", "thumbnail_C.jpg", html_option_c),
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

    preview_p = QA_DIR / "thumbnails_preview_10_12.jpg"
    sheet.save(preview_p, quality=90)
    print(f"[QA] Đã xuất bảng so sánh 3 ảnh: {preview_p}")


if __name__ == "__main__":
    main()
