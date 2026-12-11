# -*- coding: utf-8 -*-
"""
ai_router.py — Điểm vào gốc cho hệ thống xoay vòng API Key đa nền tảng (Điểm Đọc).
Cho phép `import ai_router` từ thư mục gốc hoặc chạy `python3 -B ai_router.py --test`.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

_ROOT = Path(__file__).resolve().parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from core.diemdoc.ai_router import (  # noqa: E402, F401
    DEFAULT_MODELS,
    DEFAULT_TEXT_PROVIDERS,
    DEFAULT_VISION_PROVIDERS,
    KeyPool,
    analyze_vision,
    analyze_vision_with_meta,
    build_contact_sheet,
    check_all_providers,
    extract_json_block,
    fetch_openrouter_free_models,
    generate_text,
    generate_text_with_meta,
    get_pools,
    mask_secret,
)


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description="Kiểm tra kết nối & xoay vòng API Key đa nền tảng")
    parser.add_argument("--test", action="store_true", help="Chạy test kết nối 5 nền tảng + Vision")
    parser.add_argument(
        "--vision-image",
        default=str(_ROOT / "outputs/11.12.2026/qa/thumbnails_preview_11_12.jpg"),
        help="Đường dẫn ảnh QA để test Vision",
    )
    args = parser.parse_args()

    if not args.test:
        pools = get_pools()
        for name, pool in pools.items():
            print(f"- {name}: {len(pool)} key(s)")
        return

    print("=== KIỂM TRA KẾT NỐI ĐA NỀN TẢNG (AI_ROUTER) ===")
    rows = check_all_providers(test_image=args.vision_image)
    for r in rows:
        if r["status"] == "PASS":
            print(
                f"[PASS] {r['provider']:16s} | keys={r['keys']} | {r['key_used']} "
                f"| model={r['model']} | {r['latency_sec']}s | reply={r['reply']!r}"
            )
        else:
            print(f"[FAIL] {r['provider']:16s} | keys={r['keys']} | {r.get('error')}")


if __name__ == "__main__":
    main()
