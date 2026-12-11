"""مولّد تلقائياً — مكتبة assemblyline_core لـ APL.

مكتبة assemblyline_core للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية assemblyline_core، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASSEMBLYLINE_CORE_FUNCS = {
    "اسيمبليلين_كور_سكالير_كوليكتيون_رو": "assemblyline_core.scaler.collection.Row",
    "اسيمبليلين_كور_سكالير_كوليكتيون_كوليكتيون": "assemblyline_core.scaler.collection.Collection",
    "اسيمبليلين_كور_سكالير_كوليكتيون_كوليكتيون_اقرأ": "assemblyline_core.scaler.collection.Collection.read",
    "اسيمبليلين_كور_سكالير_كوليكتيون_كوليكتيون_حدّث": "assemblyline_core.scaler.collection.Collection.update",
    "اسيمبليلين_كور_فاكوم_تدفق_طبّق_تدفق": "assemblyline_core.vacuum.stream_map.Stream",
    "اسيمبليلين_كور_فاكوم_تدفق_طبّق_تدفق_طبّق": "assemblyline_core.vacuum.stream_map.StreamMap",
    "اسيمبليلين_كور_فاكوم_تدفق_طبّق_تدفق_طبّق_حمّل": "assemblyline_core.vacuum.stream_map.StreamMap.load",
    "اسيمبليلين_كور_فاكوم_ديبارتمينت_طبّق_ديبارتمينت_طبّق": "assemblyline_core.vacuum.department_map.DepartmentMap",
    "اسيمبليلين_كور_فاكوم_ديبارتمينت_طبّق_ديبارتمينت_طبّق_حمّل": "assemblyline_core.vacuum.department_map.DepartmentMap.load",
    "اسيمبليلين_كور_ميتريكس_هيلبير_إنشاء_يلم_بوليسي": "assemblyline_core.metrics.helper.create_ilm_policy",
    "اسيمبليلين_كور_ميتريكس_هيلبير_ويث_ريتريس": "assemblyline_core.metrics.helper.with_retries",
    "اسيمبليلين_كور_ميتريكس_هيلبير_يلم_بوليسي_يكسيستس": "assemblyline_core.metrics.helper.ilm_policy_exists",
    "اسيمبليلين_كور_ميتريكس_هيلبير_ينسور_ينديكسيس": "assemblyline_core.metrics.helper.ensure_indexes",
    "اسيمبليلين_كور_نورماليز_هاشليست_عنصر": "assemblyline_core.normalize_hashlist_item",
    "اسيمبليلين_كور_ينجيستير_كونستانتس_أسقط_تشانك": "assemblyline_core.ingester.constants.drop_chance",
}

ASSEMBLYLINE_CORE_CONSTS = {
    "اسيمبليلين_كور_فاكوم_تدفق_طبّق_تدفق_طبّق_حدّث_ينتيرفال": "assemblyline_core.vacuum.stream_map.StreamMap.UPDATE_INTERVAL",
    "اسيمبليلين_كور_فاكوم_ديبارتمينت_طبّق_ديبارتمينت_طبّق_حدّث_ينتيرفال": "assemblyline_core.vacuum.department_map.DepartmentMap.UPDATE_INTERVAL",
    "اسيمبليلين_كور_ميتريكس_هيلبير_MAX_RETRY_باكوف": "assemblyline_core.metrics.helper.MAX_RETRY_BACKOFF",
    "اسيمبليلين_كور_ينجيستير_كونستانتس_كومبليت_QUEUE_NAME": "assemblyline_core.ingester.constants.COMPLETE_QUEUE_NAME",
    "اسيمبليلين_كور_ينجيستير_كونستانتس_ينجيست_QUEUE_NAME": "assemblyline_core.ingester.constants.INGEST_QUEUE_NAME",
    "اسيمبليلين_كور_ينجيستير_ينجيست_QUEUE_NAME": "assemblyline_core.ingester.INGEST_QUEUE_NAME",
}

IMPORT_MODULES = ['assemblyline_core', 'assemblyline_core.ingester', 'assemblyline_core.ingester.constants', 'assemblyline_core.metrics.helper', 'assemblyline_core.scaler.collection', 'assemblyline_core.vacuum.department_map', 'assemblyline_core.vacuum.stream_map']
IMPORT_CHECK = r"(?<![\w.])(?:assemblyline_core)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASSEMBLYLINE_CORE_HELP = [
    "# assemblyline_core - مكتبة assemblyline_core للغة APL",
]

_ASSEMBLYLINE_CORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _assemblyline_core_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASSEMBLYLINE_CORE_CONSTS:
        return ASSEMBLYLINE_CORE_CONSTS[word]
    if word in ASSEMBLYLINE_CORE_FUNCS:
        return ASSEMBLYLINE_CORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASSEMBLYLINE_CORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASSEMBLYLINE_CORE_TOKEN.sub(_assemblyline_core_replace, text)
