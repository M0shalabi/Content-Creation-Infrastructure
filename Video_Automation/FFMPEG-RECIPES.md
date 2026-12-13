# الفيديو — أوامر ffmpeg جاهزة

**حالة الملف:** كل أمر هنا **اتجرب فعلاً** على ملفات اختبار صغيرة بتاريخ 13 ديسمبر 2026 (ffmpeg 8.1.3) وطلع ملف سليم. الأوامر مكتوبة لويندوز CMD.

**قبل ما تبدأ:**
- حط كل الملفات في فولدر واحد، وافتح CMD فيه.
- الأسماء اللي بين علامتين `<>` أو اللي زي `in.mp4` دي الأماكن اللي تغيّرها.
- `-y` معناها "امسح الملف القديم من غير سؤال" — يعني متشغّلش أمر مرتين على نفس اسم الملف وإنت مش قاصد.
- لو الأمر طويل، اكتبه في سطر واحد. علامات التنصيص `"` لازم تفضل زي ما هي.

---

## 1. صور → فيديو (أساس كل ريل)

الصور لازم تكون بأسماء متسلسلة: `img_001.png`, `img_002.png`, `img_003.png`…

```bat
ffmpeg -y -framerate 1/3 -i img_%03d.png -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:color=white,format=yuv420p" -r 30 -c:v libx264 -crf 23 -preset medium -movflags +faststart slides.mp4
```

- `-framerate 1/3` → كل صورة تفضل 3 ثواني. غيّرها لـ `1/2` (ثانيتين) أو `1/4` (4 ثواني).
- `-r 30` → الفيديو النهائي 30 صورة في الثانية (سلس على السوشيال).
- `force_original_aspect_ratio=decrease` + `pad` → الصورة تدخل كاملة والخلفية تكمّل.
- `+faststart` → الفيديو يبدأ يشتغل قبل ما يتحمّل كله (مهم للواتساب والموقع).

## 2. إضافة موسيقى لفيديو من غير صوت

```bat
ffmpeg -y -i slides.mp4 -i music.mp3 -shortest -c:v copy -af "volume=0.25" -c:a aac -b:a 128k slides_music.mp4
```

- `-shortest` → يخلص مع أقصر ملف (عشان الموسيقى ماتكملش لوحدها).
- `volume=0.25` → الموسيقى بربع صوتها. عشان تسمع الكلام لو فيه.
- `-c:v copy` → الصورة ماتتعادش ضغطها (أسرع ومفيش فقدان جودة).

## 3. دمج تعليق صوتي + موسيقى على فيديو

```bat
ffmpeg -y -i voice.mp4 -i music.mp3 -filter_complex "[1:a]volume=0.15[m];[0:a][m]amix=inputs=2:duration=first:dropout_transition=2[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 128k mixed.mp4
```

- بياخد الصوت من الفيديو (`voice.mp4`) ويحط الموسيقى تحته بـ 15%.
- `duration=first` → يخلص مع التعليق الصوتي.
- لو الموسيقى عالية، غيّر `0.15` لـ `0.10`.

## 4. حرق الترجمة العربية على الفيديو

محتاج ملف `subs.srt` جنب الفيديو. **مهم:** الملف لازم يكون محفوظ بترميز UTF-8، وإلا العربي هيطلع رموز.

```bat
ffmpeg -y -i mixed.mp4 -vf "subtitles=subs.srt:force_style='FontName=Noto Sans Arabic,FontSize=16,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=0,Alignment=2,MarginV=40'" -c:v libx264 -crf 23 -c:a copy subtitled.mp4
```

- `FontName=Noto Sans Arabic` → خط عربي. لو الخط مش موجود على جهازك، نزّل Noto Sans Arabic مجاناً من Google Fonts وسطّبه. أي خط عربي متسطّب هيعمل، بس بدّل الاسم هنا.
- `FontSize=16` → بيطلع ارتفاع الحرف حوالي 56 بكسل على فيديو 1080×1920. مناسب للموبايل. جرّب من 14 لـ 20.
- `Outline=2` → حد أسود حوالين الحرف، عشان يبان على أي خلفية.
- `Alignment=2` → في النص تحت. `MarginV=40` → بعّد النص عن آخر الشاشة حوالي 270 بكسل.
- **خد بالك:** رقم `MarginV` **مش بالبكسل**. ffmpeg بيحسبه على ارتفاع 288 وبيقسّمه على الفيديو، فـ `40` ≈ 270 بكسل من تحت في فيديو 1920. عايز النص أعلى؟ زوّد الرقم (60 ≈ 400 بكسل من تحت).
- **بديل لو ffmpeg رفض كلمة subtitles:** غالباً نسختك مش مبنية بـ libass. نزّل build كامل من gyan.dev.

## 5. نص عربي ثابت على الشاشة (عنوان أو شريط سفلي)

**مهم:** للنص العربي استخدم ملف `overlay.ass` مع فلتر `ass`. ده أضمن حاجة — الحروف بتطلع متصلة وبترتيب صح، وتقدر تتحكم في المكان والحجم والوقت.

القالب جاهز في نفس المجلد: `overlay-template.ass`. اعمل نسخة اسمها `overlay.ass` وعدّل فيه 3 حاجات بس:

1. `Fontsize` → حجم الخط.
2. `MarginV` في سطر `Style: Title` → البعد من فوق.
3. سطر `Dialogue` في الآخر → `Start` و `End` (وقت الظهور والاختفاء) والنص العربي نفسه في آخر السطر.

```bat
ffmpeg -y -i slides.mp4 -vf "ass=overlay.ass" titled.mp4
```

- `Alignment=8` في القالب = النص فوق. `5` = في النص. `2` = تحت.
- النص العربي في سطر `Dialogue` بيتكتب **بترتيبه الطبيعي** (زي ما بتكتبه في الواتساب) — البرنامج هو اللي بيظبط اتجاهه.
- لو عايز النص يظهر جزء من الفيديو بس، ظبّط `End` في سطر Dialogue.

**ليه مش `drawtext`؟** جربنا الاتنين. `drawtext` بيشتغل مع الإنجليزي والأرقام، لكن مع العربي:
- لو النص فيه علامة `%` بيرفض يرسم ويطلع رسالة `Stray % near ...` — الحل `expansion=none`.
- أي حرف مش موجود في الخط بيطلع مربع فاضي (□).

لو محتاج `drawtext` لإنجليزي أو أرقام:

```bat
ffmpeg -y -i slides.mp4 -vf "drawtext=fontfile=/Windows/Fonts/arial.ttf:textfile=caption.txt:expansion=none:fontcolor=white:fontsize=48:box=1:boxcolor=black@0.55:boxborderw=18:x=(w-text_w)/2:y=h-260" titled.mp4
```

- `expansion=none` → بيمنع ffmpeg من تفسير علامات زي `%`.
- `y=h-260` → ارتفاع النص من تحت. كبّر الرقم يطلع فوق.
- `fontfile` → مسار الخط. على ويندوز: `C\:/Windows/Fonts/arial.ttf` (باك سلاش معكوس محتاج escape). لو الأمر رفض، جرّب `font='Arial'` بدل `fontfile`.

## 6. تقطيع سريع (بدون إعادة ضغط — ثواني)

```bat
ffmpeg -y -ss 00:00:02.000 -i clip.mp4 -t 3 -c copy trimmed_fast.mp4
```

- `-ss` قبل `-i` → سريع جداً (بيقفز للّحظة).
- `-t 3` → مدة المقطع 3 ثواني من نقطة البداية.
- مفيش فقدان جودة خالص، بس القطع بيبقى على أقرب "إطار مفتاح" — يعني ممكن يبدأ قبل أو بعد بجزء من ثانية.

## 7. تقطيع دقيق (لما تحتاج اللحظة بالظبط)

```bat
ffmpeg -y -ss 00:00:02.000 -i clip.mp4 -t 3 -c:v libx264 -crf 20 -preset medium -c:a aac -b:a 128k trimmed_exact.mp4
```

أبطأ من اللي فوق، بس بيبدأ في اللحظة المضبوطة. استخدمه في تحليل المباريات.

## 8. ضغط لفيديو واتساب / تيليجرام

```bat
ffmpeg -y -i input.mp4 -vf "scale='if(gt(iw,ih),-2,720)':'if(gt(iw,ih),720,-2)',format=yuv420p" -c:v libx264 -crf 28 -preset medium -maxrate 2M -bufsize 4M -c:a aac -b:a 96k -movflags +faststart compressed.mp4
```

- المقاس بيبقى 720 على الضلع الأقصر (720×1280 للعمودي، 1280×720 للأفقي).
- `-crf 28` → جودة أقل وحجم أصغر. لو الحجم لسه كبير، جرّب 30.
- `-maxrate 2M` → سقف معدل البيانات، بيمنع الملف إنه يتضخم.
- **الهدف:** تحت 15 ميجا لو هتبعته على واتساب، وتحت 50 ميجا لتيليجرام.

## 9. تحويل لأي فيديو لمقاس 1080 عمودي

```bat
ffmpeg -y -i input.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:color=black,format=yuv420p" -c:v libx264 -crf 20 -preset medium -c:a copy out_1080.mp4
```

- بيدخل الفيديو كامل جوه كادر 1080×1920 ويحط أسود في الفراغ.
- لو الفيديو أفقي، هيطلع صغير في النص — في الحالة دي استخدم `-vf "scale=1080:-2"` بدل ده (هيطلع أفقي بعرض 1080).

## 10. لصق مقطعين ورا بعض

```bat
echo file 'part1.mp4'> list.txt
echo file 'part2.mp4'>> list.txt
ffmpeg -y -f concat -safe 0 -i list.txt -c copy joined.mp4
```

- المقطعين لازم يكونوا **نفس المقاس ونفس الكوديك**، وإلا هتطلع مشكلة. لو مختلفين، حوّل كل واحد الأول بالأمر رقم 9.
- `-c copy` → لصق بدون إعادة ضغط (سريع جداً).

## 11. سلو موشن (نص السرعة)

```bat
ffmpeg -y -i clip.mp4 -vf "setpts=2.0*PTS" -af "atempo=0.5" -c:v libx264 -crf 20 -c:a aac slowmo.mp4
```

- `2.0` → نص السرعة (المقطع يبقى مرتين أطول).
- `atempo=0.5` → الصوت يبطأ معاه من غير ما يبقى صوته غريب. لو الفيديو من غير صوت، شيل `-af "atempo=0.5"` و `-c:a aac`.

## 12. زوم بطيء على لحظة (مفيد في التحليل)

```bat
ffmpeg -y -i clip.mp4 -vf "zoompan=z='min(zoom+0.0015,1.5)':d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920:fps=30" -c:v libx264 -crf 23 zoom.mp4
```

- `z='min(zoom+0.0015,1.5)'` → زوم تدريجي لحد 1.5 مرة.
- `s=1080x1920` → مقاس المخرج.

## 13. مقطعين جنب بعض (مقارنة)

```bat
ffmpeg -y -i left.mp4 -i right.mp4 -filter_complex "[0:v]scale=540:960:force_original_aspect_ratio=decrease,pad=540:960:(ow-iw)/2:(oh-ih)/2:color=black[l];[1:v]scale=540:960:force_original_aspect_ratio=decrease,pad=540:960:(ow-iw)/2:(oh-ih)/2:color=black[r];[l][r]hstack=inputs=2[v]" -map "[v]" -c:v libx264 -crf 23 -an side_by_side.mp4
```

- بيطلع فيديو 1080×960، كل مقطع في نصه. `-an` → بدون صوت (أضيف الصوت بعدين بالأمر 3).

## 14. صورة غلاف من الفيديو

```bat
ffmpeg -y -ss 00:00:01.500 -i video.mp4 -frames:v 1 -q:v 2 cover.jpg
```

## 15. فحص فيديو قبل ما تبعته

```bat
ffprobe -hide_banner -show_entries format=duration,size,bit_rate -of default=noprint_wrappers=1 video.mp4
```

بيقولك المدة والحجم ومعدل البيانات. لو الحجم كبير والمدة قصيرة، يبقى محتاج ضغط (الأمر 8).

---

## خد بالك من دول

- **ترتيب الفلاتر مهم.** غلطة شائعة: تحرق الترجمة قبل الضغط، فتضغط مرتين. الترتيب الصح: جمّع → احرق الترجمة → اضغط مرة واحدة.
- **متعملش إعادة ضغط مرتين أو تلاتة** على نفس الملف. كل مرة الجودة بتنزل. خلّي إعادة الضغط في الآخر خالص.
- **متحطش مسافات في أسماء الملفات** — استخدم `_` بدلها. بيوفر عليك مشاكل كتير.
- **الملفات الكبيرة:** لو الأمر واقف، ده طبيعي. الضغط بياخد وقت. سيبه يخلص.
