#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
تغيير مقاس صور بالجملة (resize).

الاستخدام:
    python resize.py --input images --out out --width 1080 --height 1080
    python resize.py --input images --out out --width 1080 --height 1350 --mode pad --bg white
    python resize.py --input images --out out --width 1080 --height 1080 --mode crop

  --mode pad   : بيحط الصورة كاملة جوه المقاس ويحط خلفية (آمن، مفيش حاجة بتتقص)
  --mode crop  : بيملا المقاس ويقص الزيادة (أحلى للريل، بس ممكن يقص حتة من المنتج)
"""
import argparse
from pathlib import Path

from PIL import Image, ImageOps

EXTS = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tif", ".tiff"}
COLORS = {"white": (255, 255, 255), "black": (0, 0, 0), "gray": (240, 240, 240)}


def parse_color(value):
    value = value.strip().lower()
    if value in COLORS:
        return COLORS[value]
    if value.startswith("#") and len(value) == 7:
        return tuple(int(value[i:i + 2], 16) for i in (1, 3, 5))
    raise SystemExit(f"لون غير مفهوم: {value} — استخدم white أو black أو gray أو #RRGGBB")


def resize_pad(im, size, bg):
    im = im.copy()
    im.thumbnail(size, Image.LANCZOS)
    canvas = Image.new("RGB", size, bg)
    canvas.paste(im, ((size[0] - im.width) // 2, (size[1] - im.height) // 2),
                 im if im.mode == "RGBA" else None)
    return canvas


def resize_crop(im, size):
    return ImageOps.fit(im.convert("RGB"), size, method=Image.LANCZOS)


def main():
    ap = argparse.ArgumentParser(description="تغيير مقاس صور بالجملة")
    ap.add_argument("--input", required=True, help="فولدر الصور الأصلية")
    ap.add_argument("--out", required=True, help="فولدر الصور الجديدة")
    ap.add_argument("--width", type=int, required=True)
    ap.add_argument("--height", type=int, required=True)
    ap.add_argument("--mode", choices=["pad", "crop"], default="pad")
    ap.add_argument("--bg", default="white", help="لون الخلفية في وضع pad: white / black / gray / #RRGGBB")
    ap.add_argument("--quality", type=int, default=90, help="جودة JPG (1-95)")
    args = ap.parse_args()

    src = Path(args.input)
    dst = Path(args.out)
    dst.mkdir(parents=True, exist_ok=True)
    files = sorted(p for p in src.iterdir() if p.suffix.lower() in EXTS)
    if not files:
        raise SystemExit(f"مفيش صور في {src}")

    bg = parse_color(args.bg)
    size = (args.width, args.height)
    done = 0
    for f in files:
        try:
            with Image.open(f) as im:
                im = ImageOps.exif_transpose(im)
                out = resize_pad(im, size, bg) if args.mode == "pad" else resize_crop(im, size)
                target = dst / (f.stem + ".jpg")
                out.save(target, "JPEG", quality=args.quality, optimize=True)
                print(f"OK  {f.name} -> {target.name}  ({target.stat().st_size // 1024} KB)")
                done += 1
        except Exception as exc:  # noqa: BLE001
            print(f"SKIP {f.name}: {exc}")
    print(f"\nخلص: {done} من {len(files)} صورة -> {dst}")


if __name__ == "__main__":
    main()
