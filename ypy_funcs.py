"""مولّد تلقائياً — مكتبة ypy لـ APL.

مكتبة ypy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ypy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

YPY_FUNCS = {
    "يبي_بريتي_برينت_ناميسباك": "ypy.pretty.print_namespace",
    "يبي_تكرار_جراوبير": "ypy.iter.grouper",
    "يبي_تكرار_شو_بروجريس": "ypy.iter.show_progress",
    "يبي_فس_أضف_بريفيكس": "ypy.fs.add_prefix",
    "يبي_فس_ريبلاك_يكست": "ypy.fs.replace_ext",
    "يبي_فس_ماك_هيدين": "ypy.fs.make_hidden",
    "يبي_فس_ماكيدير": "ypy.fs.makedir",
    "يبي_فس_ماكيدير_فور_ملف": "ypy.fs.makedir_for_file",
    "يبي_فس_ميم": "ypy.fs.mem",
    "يبي_ميمو_ريسيت": "ypy.memo.reset",
    "يبي_ميمو_ميمويزيد": "ypy.memo.memoized",
    "يبي_ميمو_ميمويزيد_ريسيت": "ypy.memo.memoized.reset",
}

YPY_CONSTS = {
}

IMPORT_MODULES = ['ypy', 'ypy.fs', 'ypy.iter', 'ypy.memo', 'ypy.pretty']
IMPORT_CHECK = r"(?<![\w.])(?:ypy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

YPY_HELP = [
    "# ypy - مكتبة ypy للغة APL",
]

_YPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ypy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in YPY_CONSTS:
        return YPY_CONSTS[word]
    if word in YPY_FUNCS:
        return YPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def YPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _YPY_TOKEN.sub(_ypy_replace, text)
