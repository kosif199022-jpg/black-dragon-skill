# StarParcel V6 — طبقة التطوير

تطوير مهارة StarParcel V5 Motion بقدرات من مستودعات المالك الأربعة:
الوردة الحمراء، التنين الذهبي، الوردة البيضاء، القلم الحي.
الكود هنا إعادة تنفيذ أصلية (stdlib فقط + ffmpeg/ffprobe للفحص)،
لا نسخ حرفي، لا أسرار، لا نصوص كتب، لا copyleft.

## ما أُضيف

| الوحدة | القدرة | المصدر |
|---|---|---|
| `starparcel_v6/motion_kit.py` | نوابض مخمّدة مغلقة الصيغة قابلة للبحث بأي إطار + مقاييس overshoot/settle، تسلسل نوابض يبلّط الإطارات تمامًا (springseq)، 7 منحنيات Penner، مسارات مفاتيح، squash حافظ للحجم، anticipation، arc، مقياس jerk، IK ثنائي العظم، gait متعاكس الطور، parallax بعمق `1/(1+depth)`، اهتزاز يد حتمي، log-zoom، فحص عدم انطواء cage (Jacobian)، snap على الإيقاع (barcut)، توكنات reduced-motion (motionstack) | القلم الحي MIT + الوردة البيضاء + الوردة الحمراء/التنين |
| `starparcel_v6/qa_gates.py` | بوابة cadence بـPTS عقلاني دقيق (تكشف dup/drop/jitter)، temporal: تجميد/فلاش/قطع مخطط/أسود/مسطح، إثبات stream-copy للصوت حزمة-بحزمة (packet hash) + MD5، framemd5، حاوية: فك كامل + faststart + sha256 | الوردة البيضاء + مهارة الدعاء + الوردة الحمراء |
| `starparcel_v6/mesh_director_edl.py` | فحص mesh قبل الرندر (منحط/UV/مساحة)، إسقاط منظور، ray-triangle، skinning خطي، notan لقيم الإضاءة والتوازن، نقد Director (منطقة أمان/زمن ميت/سرعة/قراءة نص/تباين WCAG/حجم بطل)، EDL JSON بهاش قانوني يبلّط الإطارات، manifest التقاط حتمي (showreel)، موافقة عينة 8–15ث (samplecut)، قيد movelib | الوردة البيضاء + القلم الحي |
| `qa_v6.py` | CLI فحص كامل لأي فيلم | — |
| `tests/test_v6.py` | 17 اختبارًا منها فيلم مولّد 48fps بصوت AAC منسوخ stream-copy | — |

## التشغيل

```sh
python3 -m unittest discover -s tests
python3 qa_v6.py FILM.mp4 --fps 48 --frames 420 --cuts 96,188,316 --audio-source ORIGINAL.mp4
```

## الدمج مع V5

انسخ مجلد `starparcel_v6/` و`qa_v6.py` بجوار `film.py`، ثم:
- قبل الرندر: `mesh_preflight` على شبكة 2.5D و`critique_board` على اللقطات و`edl_validate` على قائمة اللقطات.
- أثناء الحركة: استبدل المنحنيات اليدوية بـ`spring_value`/`sample_track`/`gait_pose`/`two_bone_ik` (حتمية، قابلة لإعادة رندر أي إطار).
- بعد الرندر: `qa_v6.py` بدل/فوق `check.py` و`qa_motion.py`.

## حدود صادقة

- لم يُشغَّل فيلم V5 نفسه في هذه الجولة (انظر تقرير التسليم): الاختبارات على
  فيلم مولّد بنفس المواصفات الحرجة (48fps + AAC stream-copy) وعلى رياضيات
  الحركة مباشرة. أرقام QA المرفقة من المالك (420 إطارًا، قطع 96/188/316)
  مدخلات جاهزة لأمر `qa_v6.py` أعلاه.
- `render.pathtrace` من الوردة البيضاء لم يُدمج: كرات/مستويات فقط بلا mesh
  أو خامات، وبطيء بايثون نقي — لا يفيد راستر C++ الحالي.
- بوابات film.* في القلم/البيضاء أغلبها عقود تحقق فوق لوحة JSON لا
  مولّدات حركة؛ أُخذ منها ما هو تنفيذي فعلًا فقط.
