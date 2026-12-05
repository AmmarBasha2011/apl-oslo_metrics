"""مولّد تلقائياً — مكتبة oslo_metrics لـ APL.

مكتبة oslo_metrics للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية oslo_metrics، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OSLO_METRICS_FUNCS = {
    "وسلو_ميتريكس_ميساج_راوتير_ميساج_راوتير": "oslo_metrics.message_router.MessageRouter",
    "وسلو_ميتريكس_ميساج_راوتير_ميساج_راوتير_بروسيس": "oslo_metrics.message_router.MessageRouter.process",
    "وسلو_ميتريكس_ميساج_راوتير_ميساج_راوتير_ديسباتش": "oslo_metrics.message_router.MessageRouter.dispatch",
    "وسلو_ميتريكس_ميساج_نوع_متري": "oslo_metrics.message_type.Metric",
    "وسلو_ميتريكس_ميساج_نوع_متري_إلى_جسون": "oslo_metrics.message_type.Metric.to_json",
    "وسلو_ميتريكس_ميساج_نوع_متري_اكتيون": "oslo_metrics.message_type.MetricAction",
    "وسلو_ميتريكس_ميساج_نوع_متري_اكتيون_فاليدات": "oslo_metrics.message_type.MetricAction.validate",
    "وسلو_ميتريكس_ميساج_نوع_متري_اكتيون_فروم_قاموس": "oslo_metrics.message_type.MetricAction.from_dict",
    "وسلو_ميتريكس_ميساج_نوع_متري_فاليداتيون_خطأ": "oslo_metrics.message_type.MetricValidationError",
    "وسلو_ميتريكس_ميساج_نوع_متري_فروم_جسون": "oslo_metrics.message_type.Metric.from_json",
    "وسلو_ميتريكس_ميساج_نوع_ون_سوبورتيد_متري_اكتيون_خطأ": "oslo_metrics.message_type.UnSupportedMetricActionError",
}

OSLO_METRICS_CONSTS = {
}

IMPORT_MODULES = ['oslo_metrics', 'oslo_metrics.message_router', 'oslo_metrics.message_type']
IMPORT_CHECK = r"(?<![\w.])(?:oslo_metrics)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OSLO_METRICS_HELP = [
    "# oslo_metrics - مكتبة oslo_metrics للغة APL",
]

_OSLO_METRICS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _oslo_metrics_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OSLO_METRICS_CONSTS:
        return OSLO_METRICS_CONSTS[word]
    if word in OSLO_METRICS_FUNCS:
        return OSLO_METRICS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OSLO_METRICS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OSLO_METRICS_TOKEN.sub(_oslo_metrics_replace, text)
