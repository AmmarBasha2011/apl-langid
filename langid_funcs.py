"""مولّد تلقائياً — مكتبة langid لـ APL.

مكتبة langid للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية langid، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANGID_FUNCS = {
    "لانجيد_لانجيد_ابليكاتيون": "langid.langid.application",
    "لانجيد_لانجيد_حمّل_موديل": "langid.langid.load_model",
    "لانجيد_لانجيد_رانك": "langid.langid.rank",
    "لانجيد_لانجيد_رانك_مسار": "langid.langid.rank_path",
    "لانجيد_لانجيد_ضبط_لانجواجيس": "langid.langid.set_languages",
    "لانجيد_لانجيد_كل_مسار": "langid.langid.cl_path",
    "لانجيد_لانجيد_كلاسيفي": "langid.langid.classify",
    "لانجيد_لانجيد_لانجواج_يدينتيفير": "langid.langid.LanguageIdentifier",
    "لانجيد_لانجيد_لانجواج_يدينتيفير_رانك": "langid.langid.LanguageIdentifier.rank",
    "لانجيد_لانجيد_لانجواج_يدينتيفير_رانك_مسار": "langid.langid.LanguageIdentifier.rank_path",
    "لانجيد_لانجيد_لانجواج_يدينتيفير_ضبط_لانجواجيس": "langid.langid.LanguageIdentifier.set_languages",
    "لانجيد_لانجيد_لانجواج_يدينتيفير_فروم_موديلباث": "langid.langid.LanguageIdentifier.from_modelpath",
    "لانجيد_لانجيد_لانجواج_يدينتيفير_فروم_موديلسترينج": "langid.langid.LanguageIdentifier.from_modelstring",
    "لانجيد_لانجيد_لانجواج_يدينتيفير_كل_مسار": "langid.langid.LanguageIdentifier.cl_path",
    "لانجيد_لانجيد_لانجواج_يدينتيفير_كلاسيفي": "langid.langid.LanguageIdentifier.classify",
    "لانجيد_لانجيد_لانجواج_يدينتيفير_نب_كلاسبروبس": "langid.langid.LanguageIdentifier.nb_classprobs",
    "لانجيد_لانجيد_لانجواج_يدينتيفير_ينستانك_2_ف": "langid.langid.LanguageIdentifier.instance2fv",
    "لانجيد_لانجيد_مين": "langid.langid.main",
}

LANGID_CONSTS = {
    "لانجيد_لانجيد_FORCE_وسجيريف": "langid.langid.FORCE_WSGIREF",
    "لانجيد_لانجيد_NORM_PROBS": "langid.langid.NORM_PROBS",
    "لانجيد_لانجيد_PORT": "langid.langid.PORT",
}

IMPORT_MODULES = ['langid', 'langid.langid']
IMPORT_CHECK = r"(?<![\w.])(?:langid)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANGID_HELP = [
    "# langid - مكتبة langid للغة APL",
]

_LANGID_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _langid_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANGID_CONSTS:
        return LANGID_CONSTS[word]
    if word in LANGID_FUNCS:
        return LANGID_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANGID_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANGID_TOKEN.sub(_langid_replace, text)
