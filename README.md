Last updated: 2026-12-06

# مكتبة pyheif للغة APL

مكتبة pyheif للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyheif`.

## التثبيت

```
عمار مكتبة تحميل pyheif
```

أو من داخل مشروعك:

```apl
استورد pyheif
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyheif`، فلازم تكون متسطبة:

```
pip install pyheif
```

## الكلمات اللي بتضيفها

**27 عنصراً عربياً** (الدوال: 23، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيهيف_ترانسفورماتيونس_ترانسفورماتيونس` | `pyheif.transformations.Transformations` | دالة |
| `بيهيف_ترانسفورماتيونس_ترانسفورماتيونس_ابلي_كروب` | `pyheif.transformations.Transformations.apply_crop` | دالة |
| `بيهيف_ترانسفورماتيونس_ترانسفورماتيونس_ابلي_ورينتاتيون` | `pyheif.transformations.Transformations.apply_orientation` | دالة |
| `بيهيف_خطأ_هيف_خطأ` | `pyheif.error.HeifError` | دالة |
| `بيهيف_خطأ_هيف_نو_يماج_خطأ` | `pyheif.error.HeifNoImageError` | دالة |
| `بيهيف_ريدير_افتح` | `pyheif.reader.open` | دالة |
| `بيهيف_ريدير_افتح_كونتينير` | `pyheif.reader.open_container` | دالة |
| `بيهيف_ريدير_اقرأ` | `pyheif.reader.read` | دالة |
| `بيهيف_ريدير_اقرأ_هيف` | `pyheif.reader.read_heif` | دالة |
| `بيهيف_ريدير_تشيك` | `pyheif.reader.check` | دالة |
| `بيهيف_ريدير_هيف_اوكسيلياري_يماج` | `pyheif.reader.HeifAuxiliaryImage` | دالة |
| `بيهيف_ريدير_هيف_توب_ليفيل_يماج` | `pyheif.reader.HeifTopLevelImage` | دالة |
| `بيهيف_ريدير_هيف_ديبث_يماج` | `pyheif.reader.HeifDepthImage` | دالة |
| `بيهيف_ريدير_هيف_كونتينير` | `pyheif.reader.HeifContainer` | دالة |
| `بيهيف_ريدير_هيف_يماج` | `pyheif.reader.HeifImage` | دالة |
| `بيهيف_ريدير_هيف_يماج_أغلق` | `pyheif.reader.HeifImage.close` | دالة |
| `بيهيف_ريدير_هيف_يماج_حمّل` | `pyheif.reader.HeifImage.load` | دالة |
| `بيهيف_ريدير_ونديكوديد_هيف_يماج` | `pyheif.reader.UndecodedHeifImage` | دالة |
| `بيهيف_ريدير_ونديكوديد_هيف_يماج_أغلق` | `pyheif.reader.UndecodedHeifImage.close` | دالة |
| `بيهيف_ريدير_ونديكوديد_هيف_يماج_حمّل` | `pyheif.reader.UndecodedHeifImage.load` | دالة |
| `بيهيف_كونستانتس_ينكود_فاورك` | `pyheif.constants.encode_fourcc` | دالة |
| `بيهيف_ليبهيف_فيرسيون` | `pyheif.libheif_version` | دالة |
| `بيهيف_وريتير_اكتب` | `pyheif.writer.write` | دالة |
| `بيهيف_كونستانتس_ليبهيف_AUX_IMAGE_صفّي_OMIT_ALPHA` | `pyheif.constants.LIBHEIF_AUX_IMAGE_FILTER_OMIT_ALPHA` | ثابت |
| `بيهيف_كونستانتس_ليبهيف_AUX_IMAGE_صفّي_OMIT_DEPTH` | `pyheif.constants.LIBHEIF_AUX_IMAGE_FILTER_OMIT_DEPTH` | ثابت |
| `بيهيف_ليبهيف_AUX_IMAGE_صفّي_OMIT_ALPHA` | `pyheif.LIBHEIF_AUX_IMAGE_FILTER_OMIT_ALPHA` | ثابت |
| `بيهيف_ليبهيف_AUX_IMAGE_صفّي_OMIT_DEPTH` | `pyheif.LIBHEIF_AUX_IMAGE_FILTER_OMIT_DEPTH` | ثابت |
