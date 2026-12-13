#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ضغط صور بالجملة — بيصغّر المقاس ويقلل الجودة لحد ما الحجم يبقى مناسب.

الاستخدام:
    python compress.py --input images --out out --max-side 1080 --quality 82
    python compress.py --input images --out out --max-side 1600 --max-kb 300

  --max-side : أطول ضلع في الصورة بعد التصغير (1080 مناسب للسوشيال)
  --max-kb   : لو الملف لسه أكبر من كده، السكريبت بينزل الجودة لوحده لحد ما يوصل
"""
import argparse
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageOps

EXTS = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tif", ".tiff"}


def encode(im, quality):
    buf = BytesIO()
    im.save(buf, "JPEG", quality=quality, optimize=True, progressive=True)
    return buf.getvalue()


def main():
    ap = argparse.ArgumentParser(description="ضغط صور بالجملة")
    ap.add_argument("--input", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--max-side", type=int, default=1080)
    ap.add_argument("--quality", type=int, default=82)
    ap.add_argument("--max-kb", type=int, default=0, help="0 = مفيش حد أقصى")
    args = ap.parse_args()

    src, dst = Path(args.input), Path(args.out)
    dst.mkdir(parents=True, exist_ok=True)
    files = sorted(p for p in src.iterdir() if p.suffix.lower() in EXTS)
    if not files:
        raise SystemExit(f"مفيش صور في {src}")

    for f in files:
        try:
            with Image.open(f) as im:
                im = ImageOps.exif_transpose(im).convert("RGB")
                before = f.stat().st_size
                im.thumbnail((args.max_side, args.max_side), Image.LANCZOS)
                quality = args.quality
                data = encode(im, quality)
                if args.max_kb:
                    limit = args.max_kb * 1024
                    while len(data) > limit and quality > 30:
                        quality -= 5
                        data = encode(im, quality)
                    if len(data) > limit:
                        scale = (limit / len(data)) ** 0.5
                        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.LANCZOS)
                        data = encode(im, quality)
                target = dst / (f.stem + ".jpg")
                target.write_bytes(data)
                print(f"OK  {f.name}: {before // 1024} KB -> {len(data) // 1024} KB "
                      f"({im.width}x{im.height}, q{quality})")
        except Exception as exc:  # noqa: BLE001
            print(f"SKIP {f.name}: {exc}")
    print(f"\nخلص -> {dst}")


if __name__ == "__main__":
    main()
