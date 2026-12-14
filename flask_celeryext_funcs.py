"""مولّد تلقائياً — مكتبة flask_celeryext لـ APL.

مكتبة flask_celeryext للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flask_celeryext، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLASK_CELERYEXT_FUNCS = {
    "فلاسك_سيليريكست_اب_إنشاء_سيليري_اب": "flask_celeryext.app.create_celery_app",
    "فلاسك_سيليريكست_اب_اب_كونتيكست_تاسك": "flask_celeryext.app.AppContextTask",
    "فلاسك_سيليريكست_اب_ريكويست_كونتيكست_تاسك": "flask_celeryext.app.RequestContextTask",
    "فلاسك_سيليريكست_اب_سيتوب_تاسك_لوجير": "flask_celeryext.app.setup_task_logger",
    "فلاسك_سيليريكست_اب_طبّق_ينفينيو_إلى_سيليري": "flask_celeryext.app.map_invenio_to_celery",
    "فلاسك_سيليريكست_يكست_فلاسك_سيليري_يكست": "flask_celeryext.ext.FlaskCeleryExt",
    "فلاسك_سيليريكست_يكست_فلاسك_سيليري_يكست_ينيت_اب": "flask_celeryext.ext.FlaskCeleryExt.init_app",
}

FLASK_CELERYEXT_CONSTS = {
}

IMPORT_MODULES = ['flask_celeryext', 'flask_celeryext.app', 'flask_celeryext.ext']
IMPORT_CHECK = r"(?<![\w.])(?:flask_celeryext)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLASK_CELERYEXT_HELP = [
    "# flask_celeryext - مكتبة flask_celeryext للغة APL",
]

_FLASK_CELERYEXT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flask_celeryext_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLASK_CELERYEXT_CONSTS:
        return FLASK_CELERYEXT_CONSTS[word]
    if word in FLASK_CELERYEXT_FUNCS:
        return FLASK_CELERYEXT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLASK_CELERYEXT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLASK_CELERYEXT_TOKEN.sub(_flask_celeryext_replace, text)
