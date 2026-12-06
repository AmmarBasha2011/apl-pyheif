"""مولّد تلقائياً — مكتبة pyheif لـ APL.

مكتبة pyheif للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyheif، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYHEIF_FUNCS = {
    "بيهيف_ترانسفورماتيونس_ترانسفورماتيونس": "pyheif.transformations.Transformations",
    "بيهيف_ترانسفورماتيونس_ترانسفورماتيونس_ابلي_كروب": "pyheif.transformations.Transformations.apply_crop",
    "بيهيف_ترانسفورماتيونس_ترانسفورماتيونس_ابلي_ورينتاتيون": "pyheif.transformations.Transformations.apply_orientation",
    "بيهيف_خطأ_هيف_خطأ": "pyheif.error.HeifError",
    "بيهيف_خطأ_هيف_نو_يماج_خطأ": "pyheif.error.HeifNoImageError",
    "بيهيف_ريدير_افتح": "pyheif.reader.open",
    "بيهيف_ريدير_افتح_كونتينير": "pyheif.reader.open_container",
    "بيهيف_ريدير_اقرأ": "pyheif.reader.read",
    "بيهيف_ريدير_اقرأ_هيف": "pyheif.reader.read_heif",
    "بيهيف_ريدير_تشيك": "pyheif.reader.check",
    "بيهيف_ريدير_هيف_اوكسيلياري_يماج": "pyheif.reader.HeifAuxiliaryImage",
    "بيهيف_ريدير_هيف_توب_ليفيل_يماج": "pyheif.reader.HeifTopLevelImage",
    "بيهيف_ريدير_هيف_ديبث_يماج": "pyheif.reader.HeifDepthImage",
    "بيهيف_ريدير_هيف_كونتينير": "pyheif.reader.HeifContainer",
    "بيهيف_ريدير_هيف_يماج": "pyheif.reader.HeifImage",
    "بيهيف_ريدير_هيف_يماج_أغلق": "pyheif.reader.HeifImage.close",
    "بيهيف_ريدير_هيف_يماج_حمّل": "pyheif.reader.HeifImage.load",
    "بيهيف_ريدير_ونديكوديد_هيف_يماج": "pyheif.reader.UndecodedHeifImage",
    "بيهيف_ريدير_ونديكوديد_هيف_يماج_أغلق": "pyheif.reader.UndecodedHeifImage.close",
    "بيهيف_ريدير_ونديكوديد_هيف_يماج_حمّل": "pyheif.reader.UndecodedHeifImage.load",
    "بيهيف_كونستانتس_ينكود_فاورك": "pyheif.constants.encode_fourcc",
    "بيهيف_ليبهيف_فيرسيون": "pyheif.libheif_version",
    "بيهيف_وريتير_اكتب": "pyheif.writer.write",
}

PYHEIF_CONSTS = {
    "بيهيف_كونستانتس_ليبهيف_AUX_IMAGE_صفّي_OMIT_ALPHA": "pyheif.constants.LIBHEIF_AUX_IMAGE_FILTER_OMIT_ALPHA",
    "بيهيف_كونستانتس_ليبهيف_AUX_IMAGE_صفّي_OMIT_DEPTH": "pyheif.constants.LIBHEIF_AUX_IMAGE_FILTER_OMIT_DEPTH",
    "بيهيف_ليبهيف_AUX_IMAGE_صفّي_OMIT_ALPHA": "pyheif.LIBHEIF_AUX_IMAGE_FILTER_OMIT_ALPHA",
    "بيهيف_ليبهيف_AUX_IMAGE_صفّي_OMIT_DEPTH": "pyheif.LIBHEIF_AUX_IMAGE_FILTER_OMIT_DEPTH",
}

IMPORT_MODULES = ['pyheif', 'pyheif.constants', 'pyheif.error', 'pyheif.reader', 'pyheif.transformations', 'pyheif.writer']
IMPORT_CHECK = r"(?<![\w.])(?:pyheif)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYHEIF_HELP = [
    "# pyheif - مكتبة pyheif للغة APL",
]

_PYHEIF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyheif_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYHEIF_CONSTS:
        return PYHEIF_CONSTS[word]
    if word in PYHEIF_FUNCS:
        return PYHEIF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYHEIF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYHEIF_TOKEN.sub(_pyheif_replace, text)
