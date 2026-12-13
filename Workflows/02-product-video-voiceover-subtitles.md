# سيناريو 2: فيديو منتج بتعليق صوتي وترجمة

**النتيجة:** فيديو عمودي فيه صور المنتج + صوتك بيشرح + ترجمة عربية محروقة + موسيقى خفيفة.
**الوقت:** حوالي 45 دقيقة.
**محتاج:** صور المنتج، موبايل للتسجيل، موسيقى، ffmpeg.

---

## الخطوة 1 — اكتب السكريبت

افتح `Scripts/03-script-ar.md`، املأ البيانات، واطلب من المساعد سكريبت. راجعه، وصحّح أي رقم أو معلومة.

**الطول:** 30 ثانية ≈ 75 كلمة. متكتبش أكتر من كده، الناس مش هتسمع.

---

## الخطوة 2 — سجّل الصوت

- مكان هادي، مروحة وتكييف مقفولين.
- الموبايل على بعد شبر من بقك، مش على الصدر.
- سجّل **الجملة الغلط تاني** بدل ما تقطع.
- سجّل 5 ثواني سكوت في الأول — بيساعد في التنضيف.

التفاصيل في `Audio/VOICEOVER-TEMPLATE.md`.

---

## الخطوة 3 — نضّف الصوت ووحّد مستواه

```bat
ffmpeg -y -i voice.m4a -ac 1 -ar 48000 -c:a pcm_s16le voice_raw.wav
```

```bat
ffmpeg -y -i voice_raw.wav -af "highpass=f=80,lowpass=f=12000,afftdn=nf=-25" voice_clean.wav
```

```bat
ffmpeg -y -i voice_clean.wav -af "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.2:stop_periods=-1:stop_threshold=-45dB:stop_silence=0.6" voice_trim.wav
```

```bat
ffmpeg -y -i voice_trim.wav -af "loudnorm=I=-16:TP=-1.5:LRA=11" -ar 48000 voice_final.wav
```

**اسمع `voice_final.wav` كله قبل ما تكمل.** لو فيه نفس أو صوت غريب، عيد التسجيل — التنضيف مش بيعمل معجزات.

---

## الخطوة 4 — فرّغ الصوت للترجمة (اختياري بس مفيد)

```bat
whisper voice_final.wav --model small --language Arabic --output_format srt --output_dir .
```

- هتطلعلك `voice_final.srt`.
- **افتحها وصحّحها بإيدك.** أسماء المنتجات والمقاسات والأسعار غالباً بتطلع غلط.
- كل سطر مش أكتر من 6 كلمات.
- التفاصيل: `Audio/WHISPER-INSTALL.md`.

---

## الخطوة 5 — جهّز الصور واعرف التوقيت

1. نضّف الصور (مقاس موحد) — `Visuals/IMAGE-COMMANDS.md`.
2. اعرف مدة الصوت: `ffprobe -hide_banner voice_final.wav` → شوف `Duration`.
3. اقسم المدة على عدد الصور = مدة كل صورة.

مثال: الصوت 30 ثانية، عندك 6 صور → كل صورة 5 ثواني → `-framerate 1/5`.

---

## الخطوة 6 — جمّع الصور

```bat
ffmpeg -y -framerate 1/5 -i img_%03d.png -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:color=white,format=yuv420p" -r 30 -c:v libx264 -crf 23 -preset medium -movflags +faststart slides.mp4
```

---

## الخطوة 7 — حط الصوت على الفيديو + موسيقى تحتيه

**أول حاجة: اربط الصوت بالصورة**

```bat
ffmpeg -y -i slides.mp4 -i voice_final.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest voice.mp4
```

**بعدين: ضيف الموسيقى تحت التعليق**

```bat
ffmpeg -y -i voice.mp4 -i music.mp3 -filter_complex "[1:a]volume=0.12[m];[0:a][m]amix=inputs=2:duration=first:dropout_transition=2[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 128k mixed.mp4
```

- الموسيقى 0.12 (12%) — كفاية إنها تحسّن، مش تنافس صوتك.
- لو الصوت طويل عن الفيديو، `-shortest` في الأمر الأول بيظبط.

---

## الخطوة 8 — احرق الترجمة

```bat
ffmpeg -y -i mixed.mp4 -vf "subtitles=voice_final.srt:force_style='FontName=Noto Sans Arabic,FontSize=16,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=0,Alignment=2,MarginV=40'" -c:v libx264 -crf 23 -c:a copy subtitled.mp4
```

**شيك مهم:** خد لقطة من الفيديو وشوف العربي طالع صح:

```bat
ffmpeg -y -ss 00:00:03.000 -i subtitled.mp4 -frames:v 1 check.jpg
```

افتح `check.jpg`. لو الحروف مقطعة أو مقلوبة، المشكلة في ترميز ملف الـ SRT — احفظه UTF-8، أو غيّر الخط.

- `MarginV=40` → حوالي 270 بكسل من تحت (الرقم مش بالبكسل، ffmpeg بيحسبه على ارتفاع 288). الواتساب بيحط أزرار تحت، فالـ 270 بكسل دول مهمين.

---

## الخطوة 9 — اضغط وانشر

```bat
ffmpeg -y -i subtitled.mp4 -vf "scale='if(gt(iw,ih),-2,720)':'if(gt(iw,ih),720,-2)',format=yuv420p" -c:v libx264 -crf 27 -preset medium -maxrate 2M -bufsize 4M -c:a aac -b:a 96k -movflags +faststart ready.mp4
```

---

## شيك ليست

- [ ] الصوت نضيف ومفيش ضوضاء خلفية.
- [ ] الترجمة متزامنة مع الكلام (مش سابقة ولا لاحقة).
- [ ] الترجمة مقروءة على الموبايل من غير ما تقرّب.
- [ ] الموسيقى مسموحة ومش عالية.
- [ ] السعر والمقاسات في الفيديو صح.
- [ ] اتفرجت عليه كامل بصوت ومن غير صوت.
