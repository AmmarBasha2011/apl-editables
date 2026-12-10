"""مولّد تلقائياً — مكتبة editables لـ APL.

مكتبة editables للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية editables، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EDITABLES_FUNCS = {
    "يديتابليس_ريديريكتور_ريديريكتينج_فيندير": "editables.redirector.RedirectingFinder",
    "يديتابليس_ريديريكتور_ريديريكتينج_فيندير_جد_سبيك": "editables.redirector.RedirectingFinder.find_spec",
    "يديتابليس_ريديريكتور_ريديريكتينج_فيندير_طبّق_مودول": "editables.redirector.RedirectingFinder.map_module",
    "يديتابليس_ريديريكتور_ريديريكتينج_فيندير_ينستال": "editables.redirector.RedirectingFinder.install",
    "يديتابليس_ريديريكتور_ريديريكتينج_فيندير_ينفاليدات_كاتشيس": "editables.redirector.RedirectingFinder.invalidate_caches",
    "يديتابليس_نورماليز": "editables.normalize",
    "يديتابليس_هل_فاليد": "editables.is_valid",
    "يديتابليس_يديتابل_استثناء": "editables.EditableException",
    "يديتابليس_يديتابل_بروجيكت": "editables.EditableProject",
    "يديتابليس_يديتابل_بروجيكت_أضف_إلى_سوباكاج": "editables.EditableProject.add_to_subpackage",
    "يديتابليس_يديتابل_بروجيكت_أضف_إلى_مسار": "editables.EditableProject.add_to_path",
    "يديتابليس_يديتابل_بروجيكت_باكاج_ريديريكتيون": "editables.EditableProject.package_redirection",
    "يديتابليس_يديتابل_بروجيكت_بث_ملف": "editables.EditableProject.pth_file",
    "يديتابليس_يديتابل_بروجيكت_بوتستراب_ملف": "editables.EditableProject.bootstrap_file",
    "يديتابليس_يديتابل_بروجيكت_ديبيندينسيس": "editables.EditableProject.dependencies",
    "يديتابليس_يديتابل_بروجيكت_سيلف_ريبلاسير": "editables.EditableProject.self_replacer",
    "يديتابليس_يديتابل_بروجيكت_طبّق": "editables.EditableProject.map",
    "يديتابليس_يديتابل_بروجيكت_فيليس": "editables.EditableProject.files",
    "يديتابليس_يديتابل_بروجيكت_ماك_ابسولوت": "editables.EditableProject.make_absolute",
    "يديتابليس_يديتابل_بروجيكت_وس_هوك": "editables.EditableProject.use_hook",
}

EDITABLES_CONSTS = {
    "يديتابليس_SELF_ريبلاسير": "editables.SELF_REPLACER",
}

IMPORT_MODULES = ['editables', 'editables.redirector']
IMPORT_CHECK = r"(?<![\w.])(?:editables)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EDITABLES_HELP = [
    "# editables - مكتبة editables للغة APL",
]

_EDITABLES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _editables_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EDITABLES_CONSTS:
        return EDITABLES_CONSTS[word]
    if word in EDITABLES_FUNCS:
        return EDITABLES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EDITABLES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EDITABLES_TOKEN.sub(_editables_replace, text)
