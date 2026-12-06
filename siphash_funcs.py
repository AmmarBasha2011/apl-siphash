"""مولّد تلقائياً — مكتبة siphash لـ APL.

مكتبة siphash للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية siphash، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SIPHASH_FUNCS = {
    "سيفاش_سيب_هاش_2_4": "siphash.SipHash_2_4",
    "سيفاش_سيب_هاش_2_4_انسخ": "siphash.SipHash_2_4.copy",
    "سيفاش_سيب_هاش_2_4_حدّث": "siphash.SipHash_2_4.update",
    "سيفاش_سيب_هاش_2_4_ديجيست": "siphash.SipHash_2_4.digest",
    "سيفاش_سيب_هاش_2_4_هاش": "siphash.SipHash_2_4.hash",
    "سيفاش_سيب_هاش_2_4_هيكسديجيست": "siphash.SipHash_2_4.hexdigest",
}

SIPHASH_CONSTS = {
}

IMPORT_MODULES = ['siphash']
IMPORT_CHECK = r"(?<![\w.])(?:siphash)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SIPHASH_HELP = [
    "# siphash - مكتبة siphash للغة APL",
]

_SIPHASH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _siphash_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SIPHASH_CONSTS:
        return SIPHASH_CONSTS[word]
    if word in SIPHASH_FUNCS:
        return SIPHASH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SIPHASH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SIPHASH_TOKEN.sub(_siphash_replace, text)
