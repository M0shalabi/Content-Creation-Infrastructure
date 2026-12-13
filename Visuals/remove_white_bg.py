#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
إزالة الخلفية البيضا (أو الفاتحة) من صورة منتج — من غير أي مكتبة خارجية غير Pillow.

الاستخدام:
    python remove_white_bg.py --input in.jpg --out out.png --tolerance 22
    python remove_white_bg.py --input images --out out --tolerance 22 --trim

  --tolerance : 0-100. كل ما زاد، بيشيل درجات أفتح من الأبيض (ظل خفيف، خلفية مش بيضا 100%)
  --trim      : يقص الفراغ حوالي المنتج بعد الإزالة

ليه ده مش زي rembg؟ ده بيعتمد على إن الخلفية فاتحة ومختلفة عن المنتج.
لو الخلفية معقدة (شارع، حيطة فيها نقوش) استخدم rembg — شوف IMAGE-COMMANDS.md.
"""
import argparse
from pathlib import Path

from PIL import Image

EXTS = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}


def remove_bg(im, tolerance):
    im = im.convert("RGBA")
    px = im.load()
    w, h = im.size
    cut = int(255 * (100 - tolerance) / 100)
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if r >= cut and g >= cut and b >= cut:
                px[x, y] = (r, g, b, 0)
    return im


def main():
    ap = argparse.ArgumentParser(description="إزالة الخلفية البيضا من صور المنتجات")
    ap.add_argument("--input", required=True, help="ملف صورة أو فولدر")
    ap.add_argument("--out", required=True, help="ملف PNG أو فولدر")
    ap.add_argument("--tolerance", type=int, default=20)
    ap.add_argument("--trim", action="store_true")
    args = ap.parse_args()

    src = Path(args.input)
    dst = Path(args.out)
    files = [src] if src.is_file() else sorted(p for p in src.iterdir() if p.suffix.lower() in EXTS)
    if not files:
        raise SystemExit(f"مفيش صور في {src}")
    if not src.is_file():
        dst.mkdir(parents=True, exist_ok=True)

    for f in files:
        try:
            with Image.open(f) as im:
                out = remove_bg(im, args.tolerance)
                if args.trim:
                    box = out.getbbox()
                    if box:
                        out = out.crop(box)
                target = dst if src.is_file() else dst / (f.stem + ".png")
                if target.suffix.lower() != ".png":
                    target = target.with_suffix(".png")
                out.save(target, "PNG", optimize=True)
                print(f"OK  {f.name} -> {target.name} ({out.width}x{out.height})")
        except Exception as exc:  # noqa: BLE001
            print(f"SKIP {f.name}: {exc}")


if __name__ == "__main__":
    main()
