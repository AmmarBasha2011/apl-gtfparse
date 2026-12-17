"""مولّد تلقائياً — مكتبة gtfparse لـ APL.

مكتبة gtfparse للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gtfparse، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GTFPARSE_FUNCS = {
    "جتفبارس_اتريبوت_بارسينج_تكرار_اتريبوت_أزواج": "gtfparse.attribute_parsing.iter_attribute_pairs",
    "جتفبارس_اتريبوت_بارسينج_يكسباند_اتريبوت_سترينجس": "gtfparse.attribute_parsing.expand_attribute_strings",
    "جتفبارس_بارسينج_خطأ_بارسينج_خطأ": "gtfparse.parsing_error.ParsingError",
    "جتفبارس_كومبليتينيس_اتاتش_ترانسكريبت_كومبليتينيس": "gtfparse.completeness.attach_transcript_completeness",
    "جتفبارس_كومبليتينيس_ترانسكريبت_كومبليتينيس": "gtfparse.completeness.transcript_completeness",
}

GTFPARSE_CONSTS = {
    "جتفبارس_اتريبوت_بارسينج_اتريبوت_باتيرن": "gtfparse.attribute_parsing.ATTRIBUTE_PATTERN",
    "جتفبارس_كولومنس_RAW_اتريبوت_كولومن": "gtfparse.columns.RAW_ATTRIBUTE_COLUMN",
    "جتفبارس_كولومنس_ميسينج_VALUE": "gtfparse.columns.MISSING_VALUE",
}

IMPORT_MODULES = ['gtfparse', 'gtfparse.attribute_parsing', 'gtfparse.columns', 'gtfparse.completeness', 'gtfparse.create_missing_features', 'gtfparse.parsing_error', 'gtfparse.read_gtf', 'gtfparse.write_gtf']
IMPORT_CHECK = r"(?<![\w.])(?:gtfparse)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GTFPARSE_HELP = [
    "# gtfparse - مكتبة gtfparse للغة APL",
]

_GTFPARSE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gtfparse_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GTFPARSE_CONSTS:
        return GTFPARSE_CONSTS[word]
    if word in GTFPARSE_FUNCS:
        return GTFPARSE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GTFPARSE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GTFPARSE_TOKEN.sub(_gtfparse_replace, text)
