"""مولّد تلقائياً — مكتبة color_operations لـ APL.

مكتبة color_operations للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية color_operations، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COLOR_OPERATIONS_FUNCS = {
    "كولور_وبيراتيونس_كولورسباك_كولور_سباك": "color_operations.colorspace.ColorSpace",
    "كولور_وبيراتيونس_وبيراتيونس_بارس_وبيراتيونس": "color_operations.operations.parse_operations",
    "كولور_وبيراتيونس_وبيراتيونس_جاما": "color_operations.operations.gamma",
    "كولور_وبيراتيونس_وبيراتيونس_ساتوراتيون": "color_operations.operations.saturation",
    "كولور_وبيراتيونس_وبيراتيونس_سيجمويدال": "color_operations.operations.sigmoidal",
    "كولور_وبيراتيونس_وبيراتيونس_سيمبل_اتمو": "color_operations.operations.simple_atmo",
    "كولور_وبيراتيونس_وبيراتيونس_سيمبل_اتمو_وبسترينج": "color_operations.operations.simple_atmo_opstring",
    "كولور_وبيراتيونس_وتيلس_إلى_ماث_نوع": "color_operations.utils.to_math_type",
    "كولور_وبيراتيونس_وتيلس_سكال_دتيب": "color_operations.utils.scale_dtype",
    "كولور_وبيراتيونس_وتيلس_ماجيك_إلى_وبيراتيونس": "color_operations.utils.magick_to_operations",
}

COLOR_OPERATIONS_CONSTS = {
}

IMPORT_MODULES = ['color_operations', 'color_operations.colorspace', 'color_operations.operations', 'color_operations.utils']
IMPORT_CHECK = r"(?<![\w.])(?:color_operations)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COLOR_OPERATIONS_HELP = [
    "# color_operations - مكتبة color_operations للغة APL",
]

_COLOR_OPERATIONS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _color_operations_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COLOR_OPERATIONS_CONSTS:
        return COLOR_OPERATIONS_CONSTS[word]
    if word in COLOR_OPERATIONS_FUNCS:
        return COLOR_OPERATIONS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COLOR_OPERATIONS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COLOR_OPERATIONS_TOKEN.sub(_color_operations_replace, text)
