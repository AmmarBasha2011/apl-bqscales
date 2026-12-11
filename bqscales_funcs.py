"""مولّد تلقائياً — مكتبة bqscales لـ APL.

مكتبة bqscales للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bqscales، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BQSCALES_FUNCS = {
    "بقسكاليس_تريتس_تاريخ": "bqscales.traits.Date",
    "بقسكاليس_تريتس_تاريخ_إلى_جسون": "bqscales.traits.date_to_json",
    "بقسكاليس_تريتس_تاريخ_فاليدات": "bqscales.traits.Date.validate",
    "بقسكاليس_تريتس_تاريخ_فروم_جسون": "bqscales.traits.date_from_json",
    "بقسكاليس_سكاليس_البيرس": "bqscales.scales.Albers",
    "بقسكاليس_سكاليس_البيرس_USA": "bqscales.scales.AlbersUSA",
    "بقسكاليس_سكاليس_تاريخ_سكال": "bqscales.scales.DateScale",
    "بقسكاليس_سكاليس_تاريخ_كولور_سكال": "bqscales.scales.DateColorScale",
    "بقسكاليس_سكاليس_ترتيبي_سكال": "bqscales.scales.OrdinalScale",
    "بقسكاليس_سكاليس_ترتيبي_كولور_سكال": "bqscales.scales.OrdinalColorScale",
    "بقسكاليس_سكاليس_جنومونيك": "bqscales.scales.Gnomonic",
    "بقسكاليس_سكاليس_جيو_سكال": "bqscales.scales.GeoScale",
    "بقسكاليس_سكاليس_ريجيستير_سكال": "bqscales.scales.register_scale",
    "بقسكاليس_سكاليس_ستيريوجرافيك": "bqscales.scales.Stereographic",
    "بقسكاليس_سكاليس_سجل_سكال": "bqscales.scales.LogScale",
    "بقسكاليس_سكاليس_سكال": "bqscales.scales.Scale",
    "بقسكاليس_سكاليس_كولور_سكال": "bqscales.scales.ColorScale",
    "بقسكاليس_سكاليس_لينير_سكال": "bqscales.scales.LinearScale",
    "بقسكاليس_سكاليس_ميركاتور": "bqscales.scales.Mercator",
    "بقسكاليس_سكاليس_ورثوجرافيك": "bqscales.scales.Orthographic",
    "بقسكاليس_سكاليس_يكوي_ريكتانجولار": "bqscales.scales.EquiRectangular",
}

BQSCALES_CONSTS = {
}

IMPORT_MODULES = ['bqscales', 'bqscales.scales', 'bqscales.traits']
IMPORT_CHECK = r"(?<![\w.])(?:bqscales)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BQSCALES_HELP = [
    "# bqscales - مكتبة bqscales للغة APL",
]

_BQSCALES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bqscales_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BQSCALES_CONSTS:
        return BQSCALES_CONSTS[word]
    if word in BQSCALES_FUNCS:
        return BQSCALES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BQSCALES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BQSCALES_TOKEN.sub(_bqscales_replace, text)
