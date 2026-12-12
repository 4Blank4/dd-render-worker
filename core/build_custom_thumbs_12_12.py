#!/usr/bin/env python3
"""
Tạo bộ 3 ảnh Thumbnail 16:9 thiết kế HTML/CSS riêng biệt cho Bản tin Ngày 12.12.2026,
bám sát 1-1 theo 3 Option tiêu đề trong outputs/12.12.2026/mota.txt:
  - thumbnail_A.jpg (+ thumbnail.jpg): Bão điều tra Man City, Netflix thâu tóm World Cup & mốc 24 năm của TP.HCM
  - thumbnail_B.jpg: Sốc An Se-young đứt mạch thắng, Man City bị siết hồ sơ & billiards VN vào bán kết
  - thumbnail_C.jpg: VFF gia hạn HLV Kim Sang-sik, derby Thủ đô rực lửa & địa chấn cầu lông thế giới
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

DAY_DIR = ROOT / "outputs/12.12.2026"
IMG_DIR = DAY_DIR / "images"
QA_DIR = DAY_DIR / "qa"
CACHE_DIR = Path(os.path.expanduser("~/Library/Caches/DiemDoc/custom_thumbs_12_12"))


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
    """Option A: Bão điều tra Man City, Netflix thâu tóm World Cup & mốc 24 năm của TP.HCM."""
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>{BASE_CSS}
    .bg-hero {{
      position: absolute; left: 0; top: 0; width: 1220px; height: 1080px;
      object-fit: cover; object-position: 45% 28%;
      filter: contrast(1.1) brightness(0.92);
      -webkit-mask-image: linear-gradient(90deg, black 0%, black 66%, rgba(0,0,0,0.42) 86%, transparent 100%);
      mask-image: linear-gradient(90deg, black 0%, black 66%, rgba(0,0,0,0.42) 86%, transparent 100%);
    }}
    .scrim {{
      position: absolute; inset: 0;
      background:
        linear-gradient(180deg, rgba(6,9,17,0.86) 0%, rgba(6,9,17,0.16) 28%, rgba(6,9,17,0.38) 54%, rgba(6,9,17,0.98) 100%),
        linear-gradient(90deg, rgba(6,9,17,0.32) 0%, rgba(6,9,17,0.14) 48%, rgba(6,9,17,0.96) 63%, #060911 100%);
    }}
    .top-bar {{
      position: absolute; top: 38px; left: 50px; right: 50px;
      display: flex; align-items: center; justify-content: space-between; z-index: 20;
    }}
    .top-left {{ display: flex; align-items: center; gap: 16px; }}
    .alert-tag {{
      padding: 10px 20px; border-radius: 10px;
      background: linear-gradient(90deg, #DC2626, #EF4444); color: #FFFFFF;
      font-family: 'JetMono', monospace; font-size: 19px; font-weight: 900;
      letter-spacing: 0.05em; box-shadow: 0 8px 24px rgba(239,68,68,0.45);
    }}
    .date-tag {{
      padding: 10px 20px; border-radius: 10px;
      background: rgba(6,9,17,0.88); border: 1.5px solid #00E5FF;
      color: #00E5FF; font-family: 'JetMono', monospace; font-size: 20px; font-weight: 800;
    }}
    .kpi-box {{
      position: absolute; left: 50px; top: 136px; z-index: 20;
      display: inline-flex; flex-direction: column; gap: 6px;
      padding: 16px 26px; border-radius: 18px;
      background: rgba(7,11,20,0.92); border: 2px solid rgba(239,68,68,0.82);
      box-shadow: 0 18px 38px rgba(0,0,0,0.75);
    }}
    .kpi-lbl {{
      font-family: 'JetMono', monospace; font-size: 18px; font-weight: 800; color: #FCA5A5;
      letter-spacing: 0.06em;
    }}
    .kpi-val {{
      font-family: 'AntonLocal', sans-serif; font-size: 64px; line-height: 1; color: #FACC15;
    }}
    .sub-pill {{
      position: absolute; left: 50px; top: 274px; z-index: 20;
      padding: 9px 18px; border-radius: 10px;
      background: rgba(6,9,17,0.92); border: 1.5px solid rgba(0,229,255,0.85);
      font-family: 'JetMono', monospace; font-size: 18px; font-weight: 900; color: #00E5FF;
      box-shadow: 0 8px 20px rgba(0,0,0,0.65);
    }}
    .left-copy {{
      position: absolute; left: 50px; bottom: 44px; width: 1060px; z-index: 20;
    }}
    .kicker {{
      display: inline-block; padding: 8px 18px; border-radius: 8px; margin-bottom: 14px;
      background: rgba(239,68,68,0.22); border-left: 6px solid #EF4444;
      font-family: 'BarlowCond', sans-serif; font-size: 31px; font-weight: 800;
      color: #FCA5A5; text-transform: uppercase; letter-spacing: 0.04em;
    }}
    .hero-h {{
      font-family: 'AntonLocal', sans-serif; font-size: 108px; line-height: 0.96;
      color: #FFFFFF; text-transform: uppercase; text-shadow: 0 10px 30px rgba(0,0,0,0.95);
    }}
    .hero-h .r {{ color: #F87171; }}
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
    .rcard.cyan {{ border: 3px solid rgba(0,229,255,0.88); }}
    .rcard.gold {{ border: 3px solid rgba(250,204,21,0.9); }}
    .rcard img {{
      width: 100%; height: 100%; object-fit: cover; filter: contrast(1.06) brightness(0.92);
    }}
    .rcard .grad {{
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(6,9,17,0.18) 0%, rgba(6,9,17,0.44) 48%, rgba(6,9,17,0.97) 100%);
    }}
    .rtop {{
      position: absolute; top: 18px; left: 20px; right: 20px;
      display: flex; justify-content: space-between; align-items: center;
    }}
    .rpill {{
      padding: 8px 16px; border-radius: 9px;
      font-family: 'JetMono', monospace; font-size: 18px; font-weight: 800; color: #050811;
    }}
    .rpill.cyan {{ background: #00E5FF; }}
    .rpill.gold {{ background: #FACC15; }}
    .rkpi {{
      padding: 8px 16px; border-radius: 9px;
      background: rgba(6,9,17,0.92); border: 1.5px solid rgba(255,255,255,0.28);
      font-family: 'JetMono', monospace; font-size: 19px; font-weight: 900; color: #FACC15;
    }}
    .rbot {{ position: absolute; left: 24px; right: 24px; bottom: 20px; }}
    .rh {{
      font-family: 'AntonLocal', sans-serif; font-size: 50px; line-height: 0.98;
      color: #FFFFFF; text-transform: uppercase; text-shadow: 0 4px 16px rgba(0,0,0,0.95);
    }}
    .rh .c {{ color: #00E5FF; }}
    .rh .y {{ color: #FACC15; }}
    .rs {{ margin-top: 6px; font-size: 21px; font-weight: 700; color: #CBD5E1; }}
    </style></head><body><div class="canvas">
      <img class="bg-hero" src="{img_url('Tin_01_2.jpg')}" alt="">
      <div class="scrim"></div>
      <div class="top-bar">
        <div class="top-left">
          <div class="dd-brand"><img src="{logo_url()}" alt=""><span>ĐIỂM ĐỌC THỂ THAO</span></div>
          <div class="alert-tag">NGOẠI HẠNG ANH • CHẤN ĐỘNG TÀI CHÍNH</div>
        </div>
        <div class="date-tag">BẢN TIN 12/12</div>
      </div>
      <div class="kpi-box">
        <div class="kpi-lbl">NGUY CƠ ÁN PHẠT MAN CITY</div>
        <div class="kpi-val">TRỪ 42 – 207 ĐIỂM</div>
      </div>
      <div class="sub-pill">FRC ĐIỀU TRA KIỂM TOÁN BDO • THỦ TƯỚNG ANH CÔNG BỐ 54 SỰ KIỆN</div>
      <div class="left-copy">
        <div class="kicker">BÊ BỐI TÀI CHÍNH LAN SANG CHÍNH TRƯỜNG</div>
        <div class="hero-h">BÃO <span class="r">ĐIỀU TRA</span><br>SIẾT CHẶT <span class="y">MAN CITY</span></div>
        <div class="hero-sub">Hội đồng Báo cáo Tài chính Anh vào cuộc điều tra kiểm toán viên giai đoạn 2010–2018</div>
      </div>
      <div class="right-col">
        <div class="rcard cyan">
          <img src="{img_url('Tin_02_1.jpg')}" style="object-position: center 20%;" alt="">
          <div class="grad"></div>
          <div class="rtop">
            <div class="rpill cyan">WORLD CUP 2030 &amp; 2034</div>
            <div class="rkpi">3,75 – 4 TỶ USD</div>
          </div>
          <div class="rbot">
            <div class="rh">NETFLIX <span class="c">THÂU TÓM</span> WORLD CUP</div>
            <div class="rs">Fox Sports mất bản quyền tại Mỹ sau cuộc đua trả giá kỷ lục</div>
          </div>
        </div>
        <div class="rcard gold">
          <img src="{img_url('Tin_13_2.jpg')}" style="object-position: center 20%;" alt="">
          <div class="grad"></div>
          <div class="rtop">
            <div class="rpill gold">ĐẠI HỘI THỂ THAO 2026</div>
            <div class="rkpi">197 HCV • 554 HUY CHƯƠNG</div>
          </div>
          <div class="rbot">
            <div class="rh">TP.HCM <span class="y">NHẤT TOÀN ĐOÀN</span></div>
            <div class="rs">Chính thức đòi lại ngôi số 1 từ Hà Nội sau 24 năm chờ đợi</div>
          </div>
        </div>
      </div>
    </div></body></html>"""


def html_option_b() -> str:
    """Option B: Sốc An Se-young đứt mạch thắng, Man City bị siết hồ sơ & billiards VN vào bán kết."""
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>{BASE_CSS}
    .canvas {{
      background: radial-gradient(circle at 22% 25%, rgba(239,68,68,0.20), transparent 48%),
                  radial-gradient(circle at 80% 80%, rgba(0,229,255,0.18), transparent 46%), #050811;
    }}
    .top-hdr {{
      position: absolute; top: 34px; left: 46px; right: 46px; z-index: 30;
      display: flex; align-items: center; justify-content: space-between;
    }}
    .hdr-center {{
      padding: 9px 26px; border-radius: 999px;
      background: rgba(10,16,30,0.92); border: 1.5px solid rgba(250,204,21,0.65);
      font-family: 'BarlowCond', sans-serif; font-size: 30px; font-weight: 800;
      letter-spacing: 0.08em; color: #FACC15; text-transform: uppercase;
    }}
    .hdr-date {{
      padding: 10px 22px; border-radius: 10px;
      background: #0284C7; color: #FFFFFF;
      font-family: 'JetMono', monospace; font-size: 20px; font-weight: 800;
    }}
    .grid-b {{
      position: absolute; top: 112px; left: 46px; right: 46px; bottom: 42px;
      display: grid; grid-template-columns: 1.24fr 1fr; grid-template-rows: 1fr 1fr; gap: 22px;
    }}
    .hero-asy {{
      grid-row: 1 / 3; position: relative; border-radius: 24px; overflow: hidden;
      border: 3px solid rgba(239,68,68,0.92); background: #0F172A;
      box-shadow: 0 24px 56px rgba(0,0,0,0.85);
    }}
    .hero-asy img {{
      width: 100%; height: 100%; object-fit: cover; object-position: 42% 18%;
      filter: contrast(1.08) brightness(0.92);
    }}
    .hero-asy .shade {{
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(6,9,17,0.34) 0%, rgba(6,9,17,0.22) 40%, rgba(6,9,17,0.98) 100%);
    }}
    .box {{
      position: relative; border-radius: 24px; overflow: hidden;
      background: #0F172A; box-shadow: 0 24px 52px rgba(0,0,0,0.85);
    }}
    .box.mcity {{ border: 3px solid rgba(250,204,21,0.88); }}
    .box.bil {{ border: 3px solid rgba(0,229,255,0.9); }}
    .box img {{
      width: 100%; height: 100%; object-fit: cover; filter: contrast(1.06) brightness(0.92);
    }}
    .bil-split {{
      position: absolute; inset: 0; display: grid; grid-template-columns: 1fr 1fr;
    }}
    .bil-split img {{ width: 100%; height: 100%; object-fit: cover; object-position: 50% 18%; }}
    .bil-div {{
      position: absolute; top: 0; bottom: 0; left: 50%; width: 4px; transform: translateX(-50%);
      background: linear-gradient(180deg, #00E5FF, #FACC15);
    }}
    .box .shade {{
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(6,9,17,0.20) 0%, rgba(6,9,17,0.44) 48%, rgba(6,9,17,0.98) 100%);
    }}
    .box-top {{
      position: absolute; top: 20px; left: 22px; right: 22px;
      display: flex; justify-content: space-between; align-items: center; z-index: 10;
    }}
    .bpill {{
      padding: 8px 16px; border-radius: 10px;
      font-family: 'JetMono', monospace; font-size: 18px; font-weight: 900; color: #050811;
    }}
    .bpill.y {{ background: #FACC15; }}
    .bpill.r {{ background: #EF4444; color: #FFFFFF; }}
    .bpill.c {{ background: #00E5FF; }}
    .bkpi {{
      padding: 8px 16px; border-radius: 10px;
      background: rgba(6,9,17,0.92); border: 1.5px solid rgba(255,255,255,0.28);
      font-family: 'JetMono', monospace; font-size: 18px; font-weight: 800; color: #FFFFFF;
    }}
    .box-bot {{
      position: absolute; left: 26px; right: 26px; bottom: 24px; z-index: 10;
    }}
    .shock-badge {{
      display: inline-block; padding: 7px 18px; border-radius: 10px; margin-bottom: 12px;
      background: rgba(239,68,68,0.24); border: 2px solid #EF4444;
      font-family: 'BarlowCond', sans-serif; font-size: 32px; font-weight: 800; color: #FCA5A5;
      letter-spacing: 0.04em;
    }}
    .bh {{
      font-family: 'AntonLocal', sans-serif; font-size: 50px; line-height: 0.98;
      color: #FFFFFF; text-transform: uppercase; text-shadow: 0 6px 18px rgba(0,0,0,0.95);
    }}
    .bh.big {{ font-size: 84px; line-height: 0.96; }}
    .bh .c {{ color: #00E5FF; }}
    .bh .r {{ color: #F87171; }}
    .bh .y {{ color: #FACC15; }}
    .bs {{
      margin-top: 8px; font-size: 22px; font-weight: 700; color: #CBD5E1; line-height: 1.32;
    }}
    </style></head><body><div class="canvas">
      <div class="top-hdr">
        <div class="dd-brand"><img src="{logo_url()}" alt=""><span>ĐIỂM ĐỌC THỂ THAO</span></div>
        <div class="hdr-center">ĐỊA CHẤN HÀNG CHÂU • HỒ SƠ MAN CITY • BILLIARDS AI CẬP</div>
        <div class="hdr-date">TIN 12/12</div>
      </div>
      <div class="grid-b">
        <div class="hero-asy">
          <img src="{img_url('Tin_08_1.jpg')}" alt="">
          <div class="shade"></div>
          <div class="box-top">
            <div class="bpill r">BWF WORLD TOUR FINALS</div>
            <div class="bkpi">THUA 0-2 (11-21, 15-21)</div>
          </div>
          <div class="box-bot">
            <div class="shock-badge">BỊ LOẠI NGAY VÒNG BẢNG • WANG ZHIYI TẠO ĐỊA CHẤN</div>
            <div class="bh big">AN SE-YOUNG<br><span class="r">ĐỨT MẠCH</span> <span class="y">57 TRẬN</span></div>
            <div class="bs">Số 1 thế giới lỡ kỷ lục 59 trận thắng của Susi Susanti và chia tay sớm tại Hàng Châu</div>
          </div>
        </div>
        <div class="box mcity">
          <img src="{img_url('Tin_01_2.jpg')}" style="object-position: 50% 35%;" alt="">
          <div class="shade"></div>
          <div class="box-top">
            <div class="bpill y">NGOẠI HẠNG ANH</div>
            <div class="bkpi">54 SỰ KIỆN • 42–207 ĐIỂM</div>
          </div>
          <div class="box-bot">
            <div class="bh">MAN CITY BỊ <span class="y">SIẾT HỒ SƠ</span></div>
            <div class="bs">FRC điều tra đơn vị kiểm toán BDO LLP; Thủ tướng Anh công bố danh sách gặp mặt</div>
          </div>
        </div>
        <div class="box bil">
          <div class="bil-split">
            <img src="{img_url('Tin_18_2.jpg')}" alt="">
            <img src="{img_url('Tin_18_6.jpg')}" alt="">
          </div>
          <div class="bil-div"></div>
          <div class="shade"></div>
          <div class="box-top">
            <div class="bpill c">WORLD CUP HURGHADA</div>
            <div class="bkpi">BÁN KẾT TOÀN VIỆT NAM</div>
          </div>
          <div class="box-bot">
            <div class="bh">THANH LỰC &amp; <span class="c">QUYẾT CHIẾN</span></div>
            <div class="bs">Bị Merckx dẫn 6-26, Thanh Lực thắng ngược 50-41, hẹn Quyết Chiến ở bán kết</div>
          </div>
        </div>
      </div>
    </div></body></html>"""


def html_option_c() -> str:
    """Option C: VFF gia hạn HLV Kim Sang-sik, derby Thủ đô rực lửa & địa chấn cầu lông thế giới."""
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>{BASE_CSS}
    .canvas {{
      background: radial-gradient(circle at 50% 14%, rgba(0,229,255,0.22), transparent 52%), #050811;
    }}
    .banner-top {{
      position: absolute; top: 34px; left: 48px; right: 48px; z-index: 30;
      display: flex; align-items: center; justify-content: space-between;
    }}
    .alert-pill {{
      padding: 10px 26px; border-radius: 12px;
      background: linear-gradient(90deg, #0284C7, #00E5FF);
      font-family: 'BarlowCond', sans-serif; font-size: 32px; font-weight: 800;
      letter-spacing: 0.06em; color: #050811; text-transform: uppercase;
      box-shadow: 0 10px 26px rgba(0,229,255,0.38);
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
    .card.left {{ border: 3px solid rgba(250,204,21,0.9); }}
    .card.center {{ border: 4px solid #00E5FF; box-shadow: 0 0 42px rgba(0,229,255,0.30); }}
    .card.right {{ border: 3px solid rgba(239,68,68,0.9); }}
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
      font-family: 'AntonLocal', sans-serif; font-size: 58px; line-height: 1; color: #050811;
    }}
    .side-score {{
      display: inline-block; padding: 6px 16px; border-radius: 10px; margin-bottom: 10px;
      background: rgba(250,204,21,0.20); border: 1.5px solid #FACC15;
      font-family: 'AntonLocal', sans-serif; font-size: 46px; line-height: 1; color: #FACC15;
    }}
    .side-score.red {{
      background: rgba(239,68,68,0.22); border-color: #EF4444; color: #F87171;
    }}
    .ctitle {{
      font-family: 'AntonLocal', sans-serif; font-size: 52px; line-height: 0.98;
      color: #FFFFFF; text-transform: uppercase; text-shadow: 0 6px 18px rgba(0,0,0,0.95);
    }}
    .ctitle.big {{ font-size: 64px; }}
    .ctitle .c {{ color: #00E5FF; }}
    .ctitle .r {{ color: #F87171; }}
    .ctitle .y {{ color: #FACC15; }}
    .csub {{
      margin-top: 8px; font-size: 20px; font-weight: 700; color: #CBD5E1; line-height: 1.32;
    }}
    </style></head><body><div class="canvas">
      <div class="banner-top">
        <div class="dd-brand"><img src="{logo_url()}" alt=""><span>ĐIỂM ĐỌC THỂ THAO</span></div>
        <div class="alert-pill">CHƯƠNG MỚI KIM SANG-SIK • DERBY THỦ ĐÔ &amp; CẦU LÔNG TG</div>
        <div class="date-pill">BẢN TIN 12/12</div>
      </div>
      <div class="trio-wrap">
        <div class="card left">
          <img src="{img_url('Tin_20_1.jpg')}" style="object-position: 48% 18%;" alt="">
          <div class="shade"></div>
          <div class="card-top">
            <div class="pill y">DERBY THỦ ĐÔ • V11</div>
            <div class="stat">LÊN NHÌ BẢNG (21Đ)</div>
          </div>
          <div class="card-bot">
            <div class="side-score">HNFC 3 - 0 TCVT</div>
            <div class="ctitle">HÀ NỘI FC<br><span class="y">THẮNG ĐẬM</span></div>
            <div class="csub">Sade, Hai Long và Văn Tùng nhấn chìm Thể Công Viettel tại Hàng Đẫy</div>
          </div>
        </div>
        <div class="card center">
          <img src="{img_url('Tin_19_1.jpg')}" style="object-position: 50% 18%;" alt="">
          <div class="shade"></div>
          <div class="card-top">
            <div class="pill c">TIN NÓNG VFF</div>
            <div class="stat">ASIAN CUP • WC 2030</div>
          </div>
          <div class="card-bot">
            <div class="center-score">GIA HẠN 2028</div>
            <div class="ctitle big"><span class="c">KIM SANG-SIK</span><br>GẮN BÓ VIỆT NAM</div>
            <div class="csub">VFF đạt thỏa thuận tái ký hợp đồng tới hết năm 2028 mở ra chương mới</div>
          </div>
        </div>
        <div class="card right">
          <img src="{img_url('Tin_08_1.jpg')}" style="object-position: 44% 18%;" alt="">
          <div class="shade"></div>
          <div class="card-top">
            <div class="pill r">BWF FINALS</div>
            <div class="stat">ĐỨT MẠCH 57 TRẬN</div>
          </div>
          <div class="card-bot">
            <div class="side-score red">THUA 0 - 2</div>
            <div class="ctitle">ĐỊA CHẤN<br><span class="r">CẦU LÔNG TG</span></div>
            <div class="csub">An Se-young và số 1 bóng bàn Wang Manyu cùng gục ngã trong một ngày</div>
          </div>
        </div>
      </div>
    </div></body></html>"""


SPECS = [
    ("Option A | Bão điều tra Man City, Netflix thâu tóm World Cup & mốc 24 năm của TP.HCM", "thumbnail_A.jpg", html_option_a),
    ("Option B | Sốc An Se-young đứt mạch thắng, Man City bị siết hồ sơ & billiards VN vào bán kết", "thumbnail_B.jpg", html_option_b),
    ("Option C | VFF gia hạn HLV Kim Sang-sik, derby Thủ đô rực lửa & địa chấn cầu lông thế giới", "thumbnail_C.jpg", html_option_c),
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

    preview_p = QA_DIR / "thumbnails_preview_12_12.jpg"
    sheet.save(preview_p, quality=90)
    print(f"[QA] Đã xuất bảng so sánh 3 ảnh: {preview_p}")


if __name__ == "__main__":
    main()
