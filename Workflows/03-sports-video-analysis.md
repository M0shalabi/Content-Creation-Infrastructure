# سيناريو 3: تحليل فيديو رياضي بجرافيك

**النتيجة:** فيديو تحليل للعبة أو لحظة مهمة، فيه سلو موشن وزوم ونص على الشاشة وترجمة.
**الوقت:** ساعة تقريباً، على حسب عدد اللقطات.
**محتاج:** ملف الفيديو الأصلي، ffmpeg، وملف الترجمة (اختياري).

> **قبل أي حاجة — الحقوق:** استخدم الملفات اللي عندك حق فيها (تصويرك، أو مادة مسموح بإعادة استخدامها). إعادة نشر مباراة كاملة بحقوق قناة تانية بتعرّضك للحجب أو الشكوى، حتى لو عدّلت عليها.

---

## الخطوة 1 — اختار اللحظة

مش محتاج الماتش كله. اختار **3-5 لحظات** بس، كل واحدة 5-10 ثواني.

اعرف توقيت كل لحظة من مشغل الفيديو (أغلب المشغلات بتوريك الوقت بالميلي ثانية).

---

## الخطوة 2 — اقطع اللحظات بدقة

```bat
ffmpeg -y -ss 00:12:34.500 -i match.mp4 -t 8 -c:v libx264 -crf 20 -preset medium -c:a aac -b:a 128k moment1.mp4
```

- `-ss` = بداية اللحظة، `-t` = المدة بالثواني.
- **استخدم الأمر الدقيق ده** (مش `-c copy`)، عشان تبدأ بالظبط في اللحظة المطلوبة.
- كرر لكل لحظة: `moment1.mp4`, `moment2.mp4`…

---

## الخطوة 3 — سلو موشن للّحظة الحاسمة

```bat
ffmpeg -y -i moment1.mp4 -vf "setpts=2.0*PTS" -af "atempo=0.5" -c:v libx264 -crf 20 -c:a aac moment1_slow.mp4
```

- `2.0` = نص السرعة. للحظة الهدف ممكن `3.0` مع `atempo=0.3333`.
- لو المقطع من غير صوت: شيل `-af "atempo=0.5"` وحط `-an` بدل `-c:a aac`.

---

## الخطوة 4 — زوم على التفصيلة

```bat
ffmpeg -y -i moment1_slow.mp4 -vf "zoompan=z='min(zoom+0.0015,1.5)':d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920:fps=30" -c:v libx264 -crf 23 moment1_zoom.mp4
```

- الزوم البطيء بيوجه عين المشاهد للحتة اللي بتتكلم عنها.
- **متزومش على حاجة مش واضحة** — الزوم بيكشف البكسل.

---

## الخطوة 5 — نص على الشاشة (اسم اللاعب / النتيجة / التعليق)

اعمل نسخة من `Video_Automation/overlay-template.ass` اسمها `label.ass`، وحط النص العربي في آخر سطر `Dialogue` (مثال: `هدف - الدقيقة 34`)، وظبّط `End` على مدة اللقطة. القالب معدّل بحيث النص يطلع فوق (`Alignment=8`, `MarginV=140`).

```bat
ffmpeg -y -i moment1_zoom.mp4 -vf "ass=label.ass" moment1_labeled.mp4
```

- النص فوق عشان مايتغطاش بأزرار التطبيق.
- عايز النص يظهر في وقت معين بس؟ ظبّط `Start` و `End` في سطر `Dialogue`.
- متستخدمش `drawtext` مع العربي — التفاصيل في `Video_Automation/FFMPEG-RECIPES.md` رقم 5.

---

## الخطوة 6 — مقارنة جنب لجنب (اختياري)

```bat
ffmpeg -y -i moment1.mp4 -i moment2.mp4 -filter_complex "[0:v]scale=540:960:force_original_aspect_ratio=decrease,pad=540:960:(ow-iw)/2:(oh-ih)/2:color=black[l];[1:v]scale=540:960:force_original_aspect_ratio=decrease,pad=540:960:(ow-iw)/2:(oh-ih)/2:color=black[r];[l][r]hstack=inputs=2[v]" -map "[v]" -c:v libx264 -crf 23 -an compare.mp4
```

---

## الخطوة 7 — الصق اللقطات ورا بعض

اعمل `list.txt`:

```
file 'moment1_labeled.mp4'
file 'moment2.mp4'
file 'moment3.mp4'
```

```bat
ffmpeg -y -f concat -safe 0 -i list.txt -c copy joined.mp4
```

- كل اللقطات لازم تكون نفس المقاس ونفس الكوديك. لو مختلفة، حوّل كل واحدة الأول:

```bat
ffmpeg -y -i moment2.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:color=black,format=yuv420p" -c:v libx264 -crf 20 -c:a aac moment2_1080.mp4
```

---

## الخطوة 8 — الترجمة (لو فيه تعليق صوتي)

1. اسحب الصوت: `ffmpeg -y -i joined.mp4 -vn -ac 1 -ar 16000 -c:a pcm_s16le audio16k.wav`
2. فرّغ: `whisper audio16k.wav --model small --language Arabic --output_format srt --output_dir .`
3. صحّح الـ SRT بإيدك (أسماء اللاعيبة بتطلع غلط دايماً).
4. احرقها:

```bat
ffmpeg -y -i joined.mp4 -vf "subtitles=audio16k.srt:force_style='FontName=Noto Sans Arabic,FontSize=15,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2,Alignment=2,MarginV=40'" -c:v libx264 -crf 23 -c:a copy subtitled.mp4
```

---

## الخطوة 9 — موسيقى خلفية هادية (اختياري)

```bat
ffmpeg -y -i subtitled.mp4 -i music.mp3 -filter_complex "[1:a]volume=0.10[m];[0:a][m]amix=inputs=2:duration=first:dropout_transition=2[a]" -map 0:v -map "[a]" -c:v libx264 -crf 23 -c:a aac -b:a 128k final_mix.mp4
```

في التحليل، الموسيقى تبقى **10%** بالكتير — الكلام هو المهم.

---

## الخطوة 10 — اضغط وانشر

```bat
ffmpeg -y -i final_mix.mp4 -vf "scale='if(gt(iw,ih),-2,720)':'if(gt(iw,ih),720,-2)',format=yuv420p" -c:v libx264 -crf 27 -preset medium -maxrate 2M -bufsize 4M -c:a aac -b:a 96k -movflags +faststart ready.mp4
```

---

## شيك ليست

- [ ] كل اللقطات نفس المقاس، والانتقالات بينها مش قافزة.
- [ ] السلو موشن مفهوم، مش بطيء زيادة.
- [ ] النص على الشاشة مش مغطي حاجة مهمة.
- [ ] الترجمة متزامنة.
- [ ] الحقوق واضحة — إنت اللي صورت أو مسموح لك.
- [ ] المدة معقولة (30-60 ثانية للتحليل القصير).
