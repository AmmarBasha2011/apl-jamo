"""مولّد تلقائياً — مكتبة jamo لـ APL.

مكتبة jamo للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jamo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JAMO_FUNCS = {
    "جامو_جامو_ج_2_ه": "jamo.jamo.j2h",
    "جامو_جامو_ج_2_هكج": "jamo.jamo.j2hcj",
    "جامو_جامو_جامو_إلى_هانجول": "jamo.jamo.jamo_to_hangul",
    "جامو_جامو_جامو_إلى_هكج": "jamo.jamo.jamo_to_hcj",
    "جامو_جامو_جلب_جامو_كلاس": "jamo.jamo.get_jamo_class",
    "جامو_جامو_سينث_هانجول": "jamo.jamo.synth_hangul",
    "جامو_جامو_ه_2_ج": "jamo.jamo.h2j",
    "جامو_جامو_هانجول_إلى_جامو": "jamo.jamo.hangul_to_jamo",
    "جامو_جامو_هكج_2_ج": "jamo.jamo.hcj2j",
    "جامو_جامو_هكج_إلى_جامو": "jamo.jamo.hcj_to_jamo",
    "جامو_جامو_هل_جامو": "jamo.jamo.is_jamo",
    "جامو_جامو_هل_جامو_موديرن": "jamo.jamo.is_jamo_modern",
    "جامو_جامو_هل_هانجول_حرف": "jamo.jamo.is_hangul_char",
    "جامو_جامو_هل_هكج": "jamo.jamo.is_hcj",
    "جامو_جامو_هل_هكج_موديرن": "jamo.jamo.is_hcj_modern",
    "جامو_جامو_ينفاليد_جامو_خطأ": "jamo.jamo.InvalidJamoError",
}

JAMO_CONSTS = {
}

IMPORT_MODULES = ['jamo', 'jamo.jamo']
IMPORT_CHECK = r"(?<![\w.])(?:jamo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JAMO_HELP = [
    "# jamo - مكتبة jamo للغة APL",
]

_JAMO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jamo_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JAMO_CONSTS:
        return JAMO_CONSTS[word]
    if word in JAMO_FUNCS:
        return JAMO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JAMO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JAMO_TOKEN.sub(_jamo_replace, text)
