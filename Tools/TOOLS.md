# الأدوات — كلها مفتوحة المصدر ومجانية

اتأكدت من كل لينك تحت إنه شغال ومن إن الريبو موجود، بتاريخ **13 ديسمبر 2026**.
الترخيص مكتوب من صفحة الريبو نفسها في نفس اليوم — **بس لازم تتأكد منه بنفسك من صفحة الريبو قبل أي استخدام تجاري**، لأن التراخيص بتتغيّر.

مفتاح الحالة: **شغّال** = الريبو موجود وبيتحدث · **مؤرشف** = الريبو موجود بس صاحبه وقفه (بيشتغل، بس مش هيتصلح)

---

## 1. توليد الأفكار وكتابة السكريبت

| الأداة | بتعمل إيه | الريبو | الترخيص | الحالة |
|---|---|---|---|---|
| Ollama | بتشغّل موديلات ذكاء اصطناعي على جهازك بدون إنترنت وبدون فلوس | https://github.com/ollama/ollama | MIT | شغّال |
| llama.cpp | نفس الفكرة بشكل أخف، بيشتغل على أجهزة ضعيفة | https://github.com/ggml-org/llama.cpp | MIT | شغّال |
| Open WebUI | واجهة سهلة (زي شات) للموديلات اللي على جهازك | https://github.com/open-webui/open-webui | ترخيص خاص بالريبو (اتأكد من الصفحة) | شغّال |
| text-generation-webui (بقى اسمه textgen) | واجهة ويب لتشغيل موديلات نصية، فيها إعدادات كتير | https://github.com/oobabooga/textgen | AGPL-3.0 | شغّال |

> ملاحظة: أي مساعد ذكاء اصطناعي مجاني (زي النسخة المجانية من Gemini أو ChatGPT) يكفي لمرحلة الأفكار. أدوات فوق دي بتفيدك لو عايز حاجة على جهازك بدون حساب ولا إنترنت.

## 2. الصوت — TTS وتفريغ وتحسين

| الأداة | بتعمل إيه | الريبو | الترخيص | الحالة |
|---|---|---|---|---|
| Whisper | تفريغ الكلام لمكتوب، دقيق جداً في العربي | https://github.com/openai/whisper | MIT | شغّال |
| faster-whisper | نفس Whisper بس أسرع 4 مرات تقريباً وبذاكرة أقل | https://github.com/SYSTRAN/faster-whisper | MIT | شغّال |
| whisper.cpp | Whisper بلغة C++، بيشتغل على أي جهاز بدون كارت شاشة | https://github.com/ggml-org/whisper.cpp | MIT | شغّال |
| WhisperX | تفريغ بتوقيت دقيق لكل كلمة (مفيد للترجمة) | https://github.com/m-bain/whisperX | BSD-2-Clause | شغّال |
| Coqui TTS | تحويل النص لصوت بكذا لغة ونبرة | https://github.com/coqui-ai/TTS | MPL-2.0 | شغّال (الشركة قفلت، الريبو مش بيتحدث كتير) |
| Kokoro | موديل صوت حديث، حجم صغير وجودة عالية | https://github.com/hexgrad/kokoro | Apache-2.0 | شغّال |
| edge-tts | تحويل نص لصوت بأصوات مايكروسوفت المجانية، من غير مفتاح API | https://github.com/rany2/edge-tts | ترخيص خاص بالريبو (اتأكد من الصفحة) | شغّال |
| eSpeak NG | صوت روبوتي بسيط جداً، خفيف، بيشتغل في أي مكان | https://github.com/espeak-ng/espeak-ng | GPL | شغّال |
| Piper (النسخة القديمة) | صوت محلي سريع جداً على الراسبيري باي | https://github.com/rhasspy/piper | MIT | **مؤرشف** — النسخة الجديدة تحت |
| Piper 1 (النسخة الجديدة) | نفس الفكرة، بيتبني على الصوت القديم ومتحدّث | https://github.com/OHF-Voice/piper1-gpl | GPL | شغّال |
| Audacity | تحرير صوت باليد (قص، تنضيف، مونتاج) | https://github.com/audacity/audacity | GPL (اتأكد من الصفحة) | شغّال |
| Demucs | يفصل الغنا عن الموسيقى، أو الكلام عن الضوضاء | https://github.com/adefossez/demucs | MIT | شغّال |
| FFmpeg | تنضيف الصوت وتوحيد المستوى وتغيير الصيغة بالأوامر | https://github.com/FFmpeg/FFmpeg | LGPL/GPL حسب البناء (اتأكد من الصفحة) | شغّال |

> **مهم:** Demucs القديم على `facebookresearch/demucs` بقى **مؤرشف**. استخدم `adefossez/demucs` (اللينك اللي فوق).

## 3. الصور — توليد وإزالة خلفية ومعالجة

| الأداة | بتعمل إيه | الريبو | الترخيص | الحالة |
|---|---|---|---|---|
| ComfyUI | توليد صور بالذكاء الاصطناعي بسير عمل مرن (الأقوى حالياً) | https://github.com/Comfy-Org/ComfyUI | GPL | شغّال |
| Stable Diffusion WebUI | واجهة سهلة لتوليد صور، أشهر من ComfyUI وأبسط | https://github.com/AUTOMATIC1111/stable-diffusion-webui | AGPL-3.0 | شغّال |
| rembg | إزالة خلفية الصور أوتوماتيك (أحسن أداة مجانية للحكاية دي) | https://github.com/danielgatis/rembg | MIT | شغّال |
| IOPaint | مسح حاجة من الصورة وتكمّل مكانها | https://github.com/Sanster/IOPaint | Apache-2.0 | **مؤرشف** — بيشتغل، بس مش بيتحدث |
| ImageMagick | معالجة صور بالأوامر: مقاسات، قص، تحويل، ضغط | https://github.com/ImageMagick/ImageMagick | ImageMagick License (اتأكد من الصفحة) | شغّال |
| Upscayl | تكبير الصور الضعيفة من غير ما تبوظ (برنامج بواجهة) | https://github.com/upscayl/upscayl | AGPL-3.0 | شغّال |
| Pillow | مكتبة بايثون للصور — هي اللي مستخدمة في سكريبتات المستودع | https://github.com/python-pillow/Pillow | MIT-CMU (اتأكد من الصفحة) | شغّال |

> **ملاحظة على التوليد:** موديلات الصور (Stable Diffusion وغيرها) ليها تراخيص لوحدها غير ترخيص البرنامج. لو هتستخدم الصور في إعلان مدفوع، راجع ترخيص الموديل نفسه.

## 4. الفيديو — مونتاج وترجمة وإنتاج

| الأداة | بتعمل إيه | الريبو | الترخيص | الحالة |
|---|---|---|---|---|
| FFmpeg | التجميع والتقطيع والضغط والترجمة المحروقة — أساس المستودع | https://github.com/FFmpeg/FFmpeg | LGPL/GPL حسب البناء (اتأكد من الصفحة) | شغّال |
| LosslessCut | تقطيع فيديو بدون إعادة ضغط (سريع جداً، بدون فقدان جودة) | https://github.com/mifi/lossless-cut | GPL | شغّال |
| Kdenlive | مونتاج كامل بواجهة، مفتوح المصدر | https://github.com/KDE/kdenlive | GPL | شغّال |
| Shotcut | مونتاج بواجهة، أبسط من Kdenlive | https://github.com/mltframework/shotcut | GPL | شغّال |
| auto-editor | بيقص السكات والوقفات من الفيديو أوتوماتيك | https://github.com/WyattBlue/auto-editor | Unlicense (يعني حر تماماً) | شغّال |
| Subtitle Edit | كتابة وتعديل الترجمة ومزامنتها، فيه دعم عربي كويس | https://github.com/SubtitleEdit/subtitleedit | MIT | شغّال |
| yt-dlp | تنزيل فيديوهات (بس من حسابك أو بحقوق تستخدمها) | https://github.com/yt-dlp/yt-dlp | Unlicense | شغّال |
| pydub | مكتبة بايثون لتعديل الصوت بسهولة | https://github.com/jiaaro/pydub | MIT | شغّال |

---

## حاجات مستبعدة عن قصد

- **أي أداة مدفوعة أو باشتراك**: Adobe Premiere, CapCut Pro, ElevenLabs, Descript, Canva Pro… مش هنا ولو ذكرناها فده للمقارنة بس.
- **أي أداة محتاجة مفتاح API مدفوع** (زي موديلات الصوت اللي بتتحاسب بالساعة).
- **أي ريبو مش متأكد منه** — لو لقيت أداة في دماغك ومش موجودة هنا، يبقى مااتأكدتش منها. سيبها بره لحد ما تتأكد من صفحتها.

## إزاي تضيف أداة جديدة للجدول؟

1. افتح صفحة الريبو على GitHub وشوف: موجود؟ آخر تحديث إمتى؟ الترخيص إيه؟
2. ضيف سطر في الجدول بالشكل اللي فوق.
3. لو الترخيص مش واضح، اكتب "اتأكد من الصفحة" — متخمّنش.
