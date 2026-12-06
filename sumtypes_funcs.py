"""مولّد تلقائياً — مكتبة sumtypes لـ APL.

مكتبة sumtypes للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sumtypes، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SUMTYPES_FUNCS = {
    "سومتيبيس_بارتيال_طابق_خطأ": "sumtypes.PartialMatchError",
    "سومتيبيس_سومتيب": "sumtypes.sumtype",
    "سومتيبيس_طابق": "sumtypes.match",
    "سومتيبيس_طابق_بارتيال": "sumtypes.match_partial",
    "سومتيبيس_كونستروكتور": "sumtypes.constructor",
}

SUMTYPES_CONSTS = {
    "سومتيبيس_PY3": "sumtypes.PY3",
}

IMPORT_MODULES = ['sumtypes']
IMPORT_CHECK = r"(?<![\w.])(?:sumtypes)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SUMTYPES_HELP = [
    "# sumtypes - مكتبة sumtypes للغة APL",
]

_SUMTYPES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sumtypes_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SUMTYPES_CONSTS:
        return SUMTYPES_CONSTS[word]
    if word in SUMTYPES_FUNCS:
        return SUMTYPES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SUMTYPES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SUMTYPES_TOKEN.sub(_sumtypes_replace, text)
