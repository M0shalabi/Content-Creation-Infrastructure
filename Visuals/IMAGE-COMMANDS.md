# الصور — مقاسات وضغط وإزالة خلفية

**حالة الملف:** أوامر ffmpeg وسكريبتات بايثون هنا **اتجربت فعلاً** على صور اختبار بتاريخ 13 ديسمبر 2026. أمر `rembg` مكتوب من توثيقه و**محتاج تأكيد بعد التنزيل**.

**المقاسات اللي بتستخدمها فعلاً:**

| المقاس | فين |
|---|---|
| 1080×1920 | ريل / ستوري (عمودي) |
| 1080×1350 | بوست انستجرام (4:5) |
| 1080×1080 | مربع (بوست / كتالوج) |
| 1280×720 | غلاف فيديو / يوتيوب (أفقي) |

---

## 1. صورة مربعة بخلفية بيضا (للكتالوج)

```bat
ffmpeg -y -i product.png -vf "scale=1080:1080:force_original_aspect_ratio=decrease,pad=1080:1080:(ow-iw)/2:(oh-ih)/2:color=white" -q:v 2 out_square.jpg
```

- `decrease` → الصورة تدخل جوه المربع من غير ما تتقص.
- `pad` → يملأ الفراغ بلون. غيّر `white` لـ `black` أو `0xEFEFEF` (رمادي فاتح).

## 2. بوست عمودي 1080×1350

```bat
ffmpeg -y -i product.png -vf "scale=1080:1350:force_original_aspect_ratio=decrease,pad=1080:1350:(ow-iw)/2:(oh-ih)/2:color=white" -q:v 2 out_4x5.jpg
```

## 3. مقاس موحد بالقص (بيملا الكادر)

```bat
ffmpeg -y -i product.png -vf "scale=1080:1080:force_original_aspect_ratio=increase,crop=1080:1080" -q:v 2 out_crop.jpg
```

> بيقص من الجناب. استخدمه بس لما المنتج في النص ومساحة الأمان كفاية.

## 4. ضغط صورة (تقليل الجودة)

```bat
ffmpeg -y -i big.jpg -q:v 5 out_small.jpg
```

`-q:v` من 2 (أعلى جودة) لـ 31 (أقل). 4-6 مناسب للسوشيال.

## 5. تحويل لـ WebP (أخف بكتير، والواتساب والمواقع بتقبله)

```bat
ffmpeg -y -i product.png -quality 80 out.webp
```

## 6. صورة غلاف من فيديو

```bat
ffmpeg -y -ss 00:00:01.500 -i video.mp4 -frames:v 1 -q:v 2 cover.jpg
```

- `-ss` → الثانية اللي عايز تاخد منها الغلاف. جرّب كذا ثانية واختار أحسن واحدة.

## 7. فحص صورة

```bat
ffprobe -hide_banner out_square.jpg
```

---

## سكريبتات بايثون (أسرع للكميات)

كلها محتاجة `pip install Pillow` مرة واحدة. شغّلها من فولدر `Visuals/`:

### `resize.py` — مقاس موحد لكل صور فولدر

```bat
python resize.py --input images --out out --width 1080 --height 1080
python resize.py --input images --out out --width 1080 --height 1350 --mode pad --bg "#F5F5F5"
python resize.py --input images --out out --width 1080 --height 1080 --mode crop
```

### `compress.py` — ضغط لحد حجم معين

```bat
python compress.py --input images --out out --max-side 1080 --quality 82
python compress.py --input images --out out --max-side 1600 --max-kb 300
```

- `--max-kb 300` → بيقلل الجودة لوحده لحد ما الصورة تبقى أقل من 300 كيلو.

### `remove_white_bg.py` — إزالة خلفية بيضا

```bat
python remove_white_bg.py --input product.jpg --out product.png --tolerance 20 --trim
python remove_white_bg.py --input images --out out --tolerance 25
```

- بيشتغل لما الخلفية فاتحة وسادة. `--tolerance` أعلى = بيشيل أكتر (بس ممكن ياكل أجزاء فاتحة من المنتج).
- المخرج PNG (لأنه بيدعم الشفافية).

---

## إزالة خلفية بأداة متخصصة: rembg

**حالة:** مكتوب من توثيق الريبو، **ماتجربش هنا** (بينزّل موديل، ومحتاج تنزيل).

```bat
pip install "rembg[cli]"
rembg i product.jpg product_nobg.png
rembg p images out
```

- الريبو: <https://github.com/danielgatis/rembg> — ترخيص MIT.
- أول مرة بيحمّل موديل (بيحتاج إنترنت)، بعد كده بيشتغل أوفلاين.
- أحسن بكتير من `remove_white_bg.py` لو الخلفية معقدة (شارع، حيطة، ناس).
- `rembg p` بيعمل الفولدر كله مرة واحدة.

---

## خط سير مقترح لصور المنتجات

1. صوّر بخلفية سادة (أبيض أو حيطة فاتحة) وإضاءة نهار.
2. `remove_white_bg.py` أو `rembg` لو محتاج خلفية شفافة.
3. `resize.py` لمقاس موحد.
4. `compress.py` لحد ما الحجم يبقى معقول (تحت 300 كيلو للبوست).
5. سجّل أسماء الملفات بأسماء المنتجات (مش `IMG_4432.jpg`).
