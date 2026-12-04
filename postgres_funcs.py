"""مولّد تلقائياً — مكتبة postgres لـ APL.

مكتبة postgres للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية postgres، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

POSTGRES_FUNCS = {
    "بوستجريس_الريدي_ريجيستيريد": "postgres.AlreadyRegistered",
    "بوستجريس_بوستجريس": "postgres.Postgres",
    "بوستجريس_بوستجريس_تشيك_ريجيستراتيون": "postgres.Postgres.check_registration",
    "بوستجريس_بوستجريس_جلب_كورسور": "postgres.Postgres.get_cursor",
    "بوستجريس_بوستجريس_جلب_كونيكتيون": "postgres.Postgres.get_connection",
    "بوستجريس_بوستجريس_ريجيستير_موديل": "postgres.Postgres.register_model",
    "بوستجريس_بوستجريس_شغّل": "postgres.Postgres.run",
    "بوستجريس_بوستجريس_كل": "postgres.Postgres.all",
    "بوستجريس_بوستجريس_واحد": "postgres.Postgres.one",
    "بوستجريس_بوستجريس_ونريجيستير_موديل": "postgres.Postgres.unregister_model",
    "بوستجريس_ذاكرة_مؤقتة_ذاكرة_مؤقتة": "postgres.cache.Cache",
    "بوستجريس_ذاكرة_مؤقتة_ذاكرة_مؤقتة_اسحب_ينتري": "postgres.cache.Cache.pop_entry",
    "بوستجريس_ذاكرة_مؤقتة_ذاكرة_مؤقتة_امسح": "postgres.cache.Cache.clear",
    "بوستجريس_ذاكرة_مؤقتة_ذاكرة_مؤقتة_برون": "postgres.cache.Cache.prune",
    "بوستجريس_ذاكرة_مؤقتة_ذاكرة_مؤقتة_جلب_قفل": "postgres.cache.Cache.get_lock",
    "بوستجريس_ذاكرة_مؤقتة_ذاكرة_مؤقتة_لوكوب": "postgres.cache.Cache.lookup",
    "بوستجريس_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ينتري": "postgres.cache.CacheEntry",
    "بوستجريس_كورسورس_اوت_من_باوندس": "postgres.cursors.OutOfBounds",
    "بوستجريس_كورسورس_باد_باك_اس": "postgres.cursors.BadBackAs",
    "بوستجريس_كورسورس_تو_فيو": "postgres.cursors.TooFew",
    "بوستجريس_كورسورس_تو_كثير": "postgres.cursors.TooMany",
    "بوستجريس_كورسورس_رو": "postgres.cursors.Row",
    "بوستجريس_كورسورس_ريتورن_صف_اس_هل": "postgres.cursors.return_tuple_as_is",
    "بوستجريس_كورسورس_سيمبل_رو_كورسور": "postgres.cursors.SimpleRowCursor",
    "بوستجريس_كورسورس_سيمبل_صف_كورسور": "postgres.cursors.SimpleTupleCursor",
    "بوستجريس_كورسورس_سيمبل_قاموس_كورسور": "postgres.cursors.SimpleDictCursor",
    "بوستجريس_كورسورس_سيمبل_كورسور_أساس": "postgres.cursors.SimpleCursorBase",
    "بوستجريس_كورسورس_سيمبل_كورسور_أساس_شغّل": "postgres.cursors.SimpleCursorBase.run",
    "بوستجريس_كورسورس_سيمبل_كورسور_أساس_فيتشال": "postgres.cursors.SimpleCursorBase.fetchall",
    "بوستجريس_كورسورس_سيمبل_كورسور_أساس_فيتشماني": "postgres.cursors.SimpleCursorBase.fetchmany",
    "بوستجريس_كورسورس_سيمبل_كورسور_أساس_فيتشون": "postgres.cursors.SimpleCursorBase.fetchone",
    "بوستجريس_كورسورس_سيمبل_كورسور_أساس_كل": "postgres.cursors.SimpleCursorBase.all",
    "بوستجريس_كورسورس_سيمبل_كورسور_أساس_موجريفي": "postgres.cursors.SimpleCursorBase.mogrify",
    "بوستجريس_كورسورس_سيمبل_كورسور_أساس_واحد": "postgres.cursors.SimpleCursorBase.one",
    "بوستجريس_كورسورس_سيمبل_كورسور_أساس_يكسيكوت": "postgres.cursors.SimpleCursorBase.execute",
    "بوستجريس_كورسورس_سيمبل_ناميد_صف_كورسور": "postgres.cursors.SimpleNamedTupleCursor",
    "بوستجريس_كورسورس_ماك_قاموس": "postgres.cursors.make_dict",
    "بوستجريس_كورسورس_ماك_ناميدتوبل": "postgres.cursors.make_namedtuple",
    "بوستجريس_كورسورس_يسيكسيبتيون": "postgres.cursors.isexception",
    "بوستجريس_كونتيكست_ماناجيرس_كورسور_سوبكونتيكست_ماناجير": "postgres.context_managers.CursorSubcontextManager",
    "بوستجريس_كونتيكست_ماناجيرس_كورسور_كونتيكست_ماناجير": "postgres.context_managers.CursorContextManager",
    "بوستجريس_كونتيكست_ماناجيرس_كونيكتيون_كورسور_كونتيكست_ماناجير": "postgres.context_managers.ConnectionCursorContextManager",
    "بوستجريس_كونتيكست_ماناجيرس_كونيكتيون_كونتيكست_ماناجير": "postgres.context_managers.ConnectionContextManager",
    "بوستجريس_ماك_كونيكتيون": "postgres.make_Connection",
    "بوستجريس_موديل_كاستير": "postgres.ModelCaster",
    "بوستجريس_موديل_كاستير_بارس": "postgres.ModelCaster.parse",
    "بوستجريس_موديل_كاستير_ماك": "postgres.ModelCaster.make",
    "بوستجريس_نو_سوتش_نوع": "postgres.NoSuchType",
    "بوستجريس_نو_نوع_سبيسيفيد": "postgres.NoTypeSpecified",
    "بوستجريس_نوت_A_سيمبل_كورسور": "postgres.NotASimpleCursor",
    "بوستجريس_نوت_A_موديل": "postgres.NotAModel",
    "بوستجريس_نوت_ريجيستيريد": "postgres.NotRegistered",
    "بوستجريس_ورم_اقرأ_فقط_اتريبوت": "postgres.orm.ReadOnlyAttribute",
    "بوستجريس_ورم_موديل": "postgres.orm.Model",
    "بوستجريس_ورم_موديل_ضبط_اتريبوتيس": "postgres.orm.Model.set_attributes",
    "بوستجريس_ورم_ونكنون_اتريبوتيس": "postgres.orm.UnknownAttributes",
}

POSTGRES_CONSTS = {
}

IMPORT_MODULES = ['postgres', 'postgres.cache', 'postgres.context_managers', 'postgres.cursors', 'postgres.orm']
IMPORT_CHECK = r"(?<![\w.])(?:postgres)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

POSTGRES_HELP = [
    "# postgres - مكتبة postgres للغة APL",
]

_POSTGRES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _postgres_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in POSTGRES_CONSTS:
        return POSTGRES_CONSTS[word]
    if word in POSTGRES_FUNCS:
        return POSTGRES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def POSTGRES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _POSTGRES_TOKEN.sub(_postgres_replace, text)
