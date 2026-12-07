"""مولّد تلقائياً — مكتبة detoxify لـ APL.

مكتبة detoxify للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية detoxify، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DETOXIFY_FUNCS = {
    "ديتوكسيفي_ديتوكسيفي_توكسيك_البيرت": "detoxify.detoxify.toxic_albert",
    "ديتوكسيفي_ديتوكسيفي_توكسيك_بيرت": "detoxify.detoxify.toxic_bert",
    "ديتوكسيفي_ديتوكسيفي_جلب_موديل_اند_توكينيزير": "detoxify.detoxify.get_model_and_tokenizer",
    "ديتوكسيفي_ديتوكسيفي_حمّل_تشيكبوينت": "detoxify.detoxify.load_checkpoint",
    "ديتوكسيفي_ديتوكسيفي_حمّل_موديل": "detoxify.detoxify.load_model",
    "ديتوكسيفي_ديتوكسيفي_ديتوكسيفي": "detoxify.detoxify.Detoxify",
    "ديتوكسيفي_ديتوكسيفي_ديتوكسيفي_بريديكت": "detoxify.detoxify.Detoxify.predict",
    "ديتوكسيفي_ديتوكسيفي_مولتيلينجوال_توكسيك_كسلم_ر": "detoxify.detoxify.multilingual_toxic_xlm_r",
    "ديتوكسيفي_ديتوكسيفي_ونبياسيد_البيرت": "detoxify.detoxify.unbiased_albert",
    "ديتوكسيفي_ديتوكسيفي_ونبياسيد_توكسيك_روبيرتا": "detoxify.detoxify.unbiased_toxic_roberta",
}

DETOXIFY_CONSTS = {
    "ديتوكسيفي_ديتوكسيفي_دونلود_URL": "detoxify.detoxify.DOWNLOAD_URL",
}

IMPORT_MODULES = ['detoxify', 'detoxify.detoxify']
IMPORT_CHECK = r"(?<![\w.])(?:detoxify)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DETOXIFY_HELP = [
    "# detoxify - مكتبة detoxify للغة APL",
]

_DETOXIFY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _detoxify_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DETOXIFY_CONSTS:
        return DETOXIFY_CONSTS[word]
    if word in DETOXIFY_FUNCS:
        return DETOXIFY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DETOXIFY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DETOXIFY_TOKEN.sub(_detoxify_replace, text)
