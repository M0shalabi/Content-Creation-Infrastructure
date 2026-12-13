# Whisper — تفريغ الكلام لمكتوب

**ليه؟** عندك فيديو أو فويس نوت وعايز تعرف بيقول إيه بالظبط، أو عايز ترجمة من غير ما تكتبها بإيدك.

> **حالة الملف:** الخطوات دي مكتوبة من توثيق Whisper الرسمي، **وماتجربتش هنا** لأن تنزيلها تقيل (بيحمّل موديل + مكتبات كبيرة) ومحتاج جهازك. جرّبها ولو حاجة رفضت، ارجع لصفحة الريبو: <https://github.com/openai/whisper>

---

## قبل ما تبدأ — لازم تكون عندك

1. **Python** متسطّب (من `python.org`، ومعلّم على "Add to PATH").
2. **ffmpeg** شغّال في الـ CMD (اكتب `ffmpeg -version`، لازم يطلعلك رقم إصدار).
3. **إنترنت** أول مرة بس (عشان يحمّل الموديل).
4. **مساحة** حوالي 2-3 جيجا لو هتستخدم موديل medium أو أكبر.

---

## الطريقة الأولى: Whisper الرسمي (أسهل)

### التنزيل

```bat
pip install -U openai-whisper
```

### التحويل (الأهم — نضّف الصوت الأول)

Whisper بيشتغل أحسن مع ملف WAV أحادي (mono) بـ 16 كيلوهرتز. الأمر ده من ffmpeg:

```bat
ffmpeg -y -i video.mp4 -vn -ac 1 -ar 16000 -c:a pcm_s16le audio16k.wav
```

### التفريغ

```bat
whisper audio16k.wav --model small --language Arabic --task transcribe --output_format srt --output_dir out
```

- `--model small` → الموديل. شوف جدول الموديلات تحت.
- `--language Arabic` → يخليه يتوقع عربي من الأول (أدق بكتير من إنه يخمّن).
- `--task transcribe` → تفريغ. لو عايز **ترجمة إنجليزي** بدّل لـ `--task translate`.
- `--output_format srt` → يطلعلك ملف ترجمة جاهز للحرق. ممكن `txt` أو `vtt` كمان.
- `--output_dir out` → الفولدر اللي هينزل فيه الملف.

### لو الكلام مصري وعامي والموديل بيلخبط

زوّد `--initial_prompt` بجملة بالمصري عشان ياخد النبرة:

```bat
whisper audio16k.wav --model medium --language Arabic --initial_prompt "الكلام بالمصري العامي عن ملابس اطفال." --output_format srt --output_dir out
```

---

## جدول الموديلات — اختار على حسب جهازك

| الموديل | الحجم التقريبي | السرعة | الدقة في العربي | يشتغل على |
|---|---|---|---|---|
| `tiny` | ~75 ميجا | أسرع حاجة | ضعيفة | أي جهاز |
| `base` | ~140 ميجا | سريع | مقبولة | أي جهاز |
| `small` | ~470 ميجا | متوسط | كويسة | لابتوب عادي |
| `medium` | ~1.5 جيجا | بطيء | أحسن | محتاج رام كويسة |
| `large-v3` | ~3 جيجا | أبطأ | الأفضل | كارت شاشة أو صبر |

**نصيحة:** ابدأ بـ `small`. لو النتيجة مش دقيقة كفاية، انزل لـ `medium`. الفرق بينهم في العربي واضح.

**ملاحظة على السرعة:** من غير كارت شاشة (GPU)، الساعة صوت بتاخد وقت طويل (ممكن 10-20 دقيقة على `medium`). لو ده مش عملي، استخدم **faster-whisper** تحت.

---

## الطريقة التانية: faster-whisper (أسرع بكتير، وأخف)

```bat
pip install faster-whisper
```

```python
from faster_whisper import WhisperModel

model = WhisperModel("small", device="cpu", compute_type="int8")
segments, info = model.transcribe("audio16k.wav", language="ar", vad_filter=True)

with open("out/transcript.srt", "w", encoding="utf-8") as f:
    for i, seg in enumerate(segments, 1):
        start, end = seg.start, seg.end
        fmt = lambda t: f"{int(t//3600):02d}:{int(t%3600//60):02d}:{int(t%60):02d},{int(t%1*1000):03d}"
        f.write(f"{i}\n{fmt(start)} --> {fmt(end)}\n{seg.text.strip()}\n\n")
```

- `compute_type="int8"` → أسرع وأخف على المعالج، وجودة كويسة.
- `vad_filter=True` → يتخطى السكات، أسرع وأدق.
- الريبو: <https://github.com/SYSTRAN/faster-whisper>

---

## الطريقة التالتة: whisper.cpp (لو الجهاز ضعيف أو عايز حاجة خفيفة)

بيشتغل من غير Python خالص، وبيقدر يشتغل على أي حاجة. الخطوات على الريبو: <https://github.com/ggml-org/whisper.cpp>

---

## مشاكل شائعة وحلولها

| المشكلة | السبب | الحل |
|---|---|---|
| `ffmpeg not found` | ffmpeg مش في الـ PATH | أضف فولدر `bin` بتاع ffmpeg للـ PATH، وأعد فتح الـ CMD |
| النتيجة فاضية | الصوت واطي أو فيه موسيقى عالية | نضّف الصوت الأول بـ `Audio/AUDIO-CLEANUP.md` |
| العربي مكسّر | الموديل صغير | انزل لـ `medium` أو `large-v3` |
| بياخد ساعات | مفيش GPU | استخدم `faster-whisper` بـ `int8` |
| بيقطع الكلام | السكات بيتفسّر كآخر الكلام | استخدم `--vad_filter` (في faster-whisper) |
| غلط في أسماء المنتجات | مش كلمة شائعة | صحّحها بإيدك في ملف SRT بعد التفريغ |

## بعد التفريغ — إيه الخطوة الجاية؟

1. افتح ملف الـ SRT وصحّح الكلمات الغلط (خصوصاً أسماء المنتجات والمقاسات والأسعار).
2. تأكد إن كل سطر مش أطول من 6 كلمات — عشان يبان على الموبايل.
3. اتبع `Video_Automation/FFMPEG-RECIPES.md` عشان تحرقه على الفيديو.
