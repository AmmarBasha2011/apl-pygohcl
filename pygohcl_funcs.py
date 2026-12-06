"""مولّد تلقائياً — مكتبة pygohcl لـ APL.

مكتبة pygohcl للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pygohcl، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYGOHCL_FUNCS = {
    "بيجوهكل_HCL_بارس_خطأ": "pygohcl.HCLParseError",
    "بيجوهكل_HCL_ينتيرنال_خطأ": "pygohcl.HCLInternalError",
    "بيجوهكل_اتريبوتيس_حمّل": "pygohcl.attributes_load",
    "بيجوهكل_اتريبوتيس_لودب": "pygohcl.attributes_loadb",
    "بيجوهكل_اتريبوتيس_لودس": "pygohcl.attributes_loads",
    "بيجوهكل_حمّل": "pygohcl.load",
    "بيجوهكل_حمّل_ليب": "pygohcl.load_lib",
    "بيجوهكل_فاليداتيون_خطأ": "pygohcl.ValidationError",
    "بيجوهكل_لودب": "pygohcl.loadb",
    "بيجوهكل_لودس": "pygohcl.loads",
    "بيجوهكل_ونكنون_فونكتيون_خطأ": "pygohcl.UnknownFunctionError",
    "بيجوهكل_يفال_فار_شرط": "pygohcl.eval_var_condition",
}

PYGOHCL_CONSTS = {
}

IMPORT_MODULES = ['pygohcl']
IMPORT_CHECK = r"(?<![\w.])(?:pygohcl)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYGOHCL_HELP = [
    "# pygohcl - مكتبة pygohcl للغة APL",
]

_PYGOHCL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pygohcl_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYGOHCL_CONSTS:
        return PYGOHCL_CONSTS[word]
    if word in PYGOHCL_FUNCS:
        return PYGOHCL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYGOHCL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYGOHCL_TOKEN.sub(_pygohcl_replace, text)
