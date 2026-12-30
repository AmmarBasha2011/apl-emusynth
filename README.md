# مكتبة emusynth للغة APL

مكتبة emusynth للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `emusynth`.

## التثبيت

```
عمار مكتبة تحميل emusynth
```

أو من داخل مشروعك:

```apl
استورد emusynth
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `emusynth`، فلازم تكون متسطبة:

```
pip install emusynth
```

## الكلمات اللي بتضيفها

**10 عنصراً عربياً** (الدوال: 7، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكتبة_تدفق_تسلسل_اوتوديتيكت_بورت` | `emusynth.stream_seq.autodetect_port` | دالة |
| `مكتبة_تدفق_تسلسل_تزامن_اوتوديتيكت_بورت` | `emusynth.stream_seq_sync.autodetect_port` | دالة |
| `مكتبة_تدفق_تسلسل_تزامن_حمّل_تسلسل` | `emusynth.stream_seq_sync.load_sequence` | دالة |
| `مكتبة_تدفق_تسلسل_تزامن_مين` | `emusynth.stream_seq_sync.main` | دالة |
| `مكتبة_تدفق_تسلسل_حمّل_تسلسل` | `emusynth.stream_seq.load_sequence` | دالة |
| `مكتبة_تدفق_تسلسل_ريدلين_ونتيل` | `emusynth.stream_seq.readline_until` | دالة |
| `مكتبة_تدفق_تسلسل_مين` | `emusynth.stream_seq.main` | دالة |
| `مكتبة_تدفق_تسلسل_CHUNK` | `emusynth.stream_seq.CHUNK` | ثابت |
| `مكتبة_تدفق_تسلسل_SEND_هيدروم` | `emusynth.stream_seq.SEND_HEADROOM` | ثابت |
| `مكتبة_تدفق_تسلسل_UNO_QUEUE_SIZE` | `emusynth.stream_seq.UNO_QUEUE_SIZE` | ثابت |
