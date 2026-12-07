"""مولّد تلقائياً — مكتبة multiapp_packager لـ APL.

مكتبة multiapp_packager للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية multiapp_packager، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MULTIAPP_PACKAGER_FUNCS = {
    "مولتياب_باكاجير_إعداد_بارسير_إعداد_بارسير": "multiapp_packager.config_parser.ConfigParser",
    "مولتياب_باكاجير_إعداد_بارسير_إعداد_بارسير_بارس": "multiapp_packager.config_parser.ConfigParser.parse",
    "مولتياب_باكاجير_إعداد_بارسير_إعداد_بارسير_جلب_فيرسيون": "multiapp_packager.config_parser.ConfigParser.get_version",
    "مولتياب_باكاجير_إعداد_بارسير_إعداد_بارسير_حمّل": "multiapp_packager.config_parser.ConfigParser.load",
    "مولتياب_باكاجير_إعداد_بارسير_إعداد_بارسير_حمّل_اند_بارس": "multiapp_packager.config_parser.ConfigParser.load_and_parse",
    "مولتياب_باكاجير_اب_معلومات_اب_معلومات": "multiapp_packager.app_info.AppInfo",
    "مولتياب_باكاجير_اب_معلومات_اب_معلومات_جلب_يكون_فيلينام": "multiapp_packager.app_info.AppInfo.get_icon_filename",
    "مولتياب_باكاجير_اب_معلومات_اب_معلومات_فاليدات_باثس": "multiapp_packager.app_info.AppInfo.validate_paths",
    "مولتياب_باكاجير_اب_معلومات_يماج_معلومات": "multiapp_packager.app_info.ImageInfo",
    "مولتياب_باكاجير_اب_معلومات_يماج_معلومات_جلب_حجم": "multiapp_packager.app_info.ImageInfo.get_size",
    "مولتياب_باكاجير_اب_معلومات_يماج_معلومات_جلب_فيلينام": "multiapp_packager.app_info.ImageInfo.get_filename",
    "مولتياب_باكاجير_اب_معلومات_يماج_معلومات_فاليدات_مسار": "multiapp_packager.app_info.ImageInfo.validate_path",
    "مولتياب_باكاجير_باكاجير_باكاجير": "multiapp_packager.packager.Packager",
    "مولتياب_باكاجير_باكاجير_باكاجير_باكاج": "multiapp_packager.packager.Packager.package",
    "مولتياب_باكاجير_باكاجير_باكاجير_باكاج_كل": "multiapp_packager.packager.Packager.package_all",
    "مولتياب_باكاجير_كلي_مين": "multiapp_packager.cli.main",
}

MULTIAPP_PACKAGER_CONSTS = {
}

IMPORT_MODULES = ['multiapp_packager', 'multiapp_packager.app_info', 'multiapp_packager.cli', 'multiapp_packager.config_parser', 'multiapp_packager.packager']
IMPORT_CHECK = r"(?<![\w.])(?:multiapp_packager)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MULTIAPP_PACKAGER_HELP = [
    "# multiapp_packager - مكتبة multiapp_packager للغة APL",
]

_MULTIAPP_PACKAGER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _multiapp_packager_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MULTIAPP_PACKAGER_CONSTS:
        return MULTIAPP_PACKAGER_CONSTS[word]
    if word in MULTIAPP_PACKAGER_FUNCS:
        return MULTIAPP_PACKAGER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MULTIAPP_PACKAGER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MULTIAPP_PACKAGER_TOKEN.sub(_multiapp_packager_replace, text)
