# مكتبة langid للغة APL

مكتبة langid للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `langid`.

## التثبيت

```
عمار مكتبة تحميل langid
```

أو من داخل مشروعك:

```apl
استورد langid
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `langid`، فلازم تكون متسطبة:

```
pip install langid
```

## الكلمات اللي بتضيفها

**21 عنصراً عربياً** (الدوال: 18، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لانجيد_لانجيد_ابليكاتيون` | `langid.langid.application` | دالة |
| `لانجيد_لانجيد_حمّل_موديل` | `langid.langid.load_model` | دالة |
| `لانجيد_لانجيد_رانك` | `langid.langid.rank` | دالة |
| `لانجيد_لانجيد_رانك_مسار` | `langid.langid.rank_path` | دالة |
| `لانجيد_لانجيد_ضبط_لانجواجيس` | `langid.langid.set_languages` | دالة |
| `لانجيد_لانجيد_كل_مسار` | `langid.langid.cl_path` | دالة |
| `لانجيد_لانجيد_كلاسيفي` | `langid.langid.classify` | دالة |
| `لانجيد_لانجيد_لانجواج_يدينتيفير` | `langid.langid.LanguageIdentifier` | دالة |
| `لانجيد_لانجيد_لانجواج_يدينتيفير_رانك` | `langid.langid.LanguageIdentifier.rank` | دالة |
| `لانجيد_لانجيد_لانجواج_يدينتيفير_رانك_مسار` | `langid.langid.LanguageIdentifier.rank_path` | دالة |
| `لانجيد_لانجيد_لانجواج_يدينتيفير_ضبط_لانجواجيس` | `langid.langid.LanguageIdentifier.set_languages` | دالة |
| `لانجيد_لانجيد_لانجواج_يدينتيفير_فروم_موديلباث` | `langid.langid.LanguageIdentifier.from_modelpath` | دالة |
| `لانجيد_لانجيد_لانجواج_يدينتيفير_فروم_موديلسترينج` | `langid.langid.LanguageIdentifier.from_modelstring` | دالة |
| `لانجيد_لانجيد_لانجواج_يدينتيفير_كل_مسار` | `langid.langid.LanguageIdentifier.cl_path` | دالة |
| `لانجيد_لانجيد_لانجواج_يدينتيفير_كلاسيفي` | `langid.langid.LanguageIdentifier.classify` | دالة |
| `لانجيد_لانجيد_لانجواج_يدينتيفير_نب_كلاسبروبس` | `langid.langid.LanguageIdentifier.nb_classprobs` | دالة |
| `لانجيد_لانجيد_لانجواج_يدينتيفير_ينستانك_2_ف` | `langid.langid.LanguageIdentifier.instance2fv` | دالة |
| `لانجيد_لانجيد_مين` | `langid.langid.main` | دالة |
| `لانجيد_لانجيد_FORCE_وسجيريف` | `langid.langid.FORCE_WSGIREF` | ثابت |
| `لانجيد_لانجيد_NORM_PROBS` | `langid.langid.NORM_PROBS` | ثابت |
| `لانجيد_لانجيد_PORT` | `langid.langid.PORT` | ثابت |
