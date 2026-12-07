"""مولّد تلقائياً — مكتبة yeptris لـ APL.

مكتبة yeptris للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية yeptris، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

YEPTRIS_FUNCS = {
    "يبتريس_بلان_افيلابل": "yeptris.plan.available",
    "يبتريس_بلان_بلان": "yeptris.plan.Plan",
    "يبتريس_بلان_بلان_أغلق": "yeptris.plan.Plan.close",
    "يبتريس_بلان_بلان_نتيجة": "yeptris.plan.PlanResult",
    "يبتريس_بلان_بلان_نتيجة_أغلق": "yeptris.plan.PlanResult.close",
    "يبتريس_بلان_بلان_نتيجة_إلى_روس": "yeptris.plan.PlanResult.to_rows",
    "يبتريس_بلان_بلان_نتيجة_كولومن": "yeptris.plan.PlanResult.column",
    "يبتريس_بلان_بلان_نتيجة_كولومنس": "yeptris.plan.PlanResult.columns",
    "يبتريس_بلان_بلان_نتيجة_نولس": "yeptris.plan.PlanResult.nulls",
    "يبتريس_بلان_بلان_والك": "yeptris.plan.Plan.walk",
    "يبتريس_بلان_بلان_والك_تاب": "yeptris.plan.Plan.walk_tape",
    "يبتريس_بلان_كومبيل_بلان": "yeptris.plan.compile_plan",
    "يبتريس_تاب_افيلابل": "yeptris.tape.available",
    "يبتريس_تاب_بارس_تاب": "yeptris.tape.parse_tape",
    "يبتريس_تاب_تاب": "yeptris.tape.Tape",
    "يبتريس_تاب_تاب_أغلق": "yeptris.tape.Tape.close",
    "يبتريس_تاب_تاب_بايتات": "yeptris.tape.Tape.bytes",
    "يبتريس_تاب_تاب_سبان": "yeptris.tape.Tape.span",
    "يبتريس_تاب_تاب_كولومنس": "yeptris.tape.Tape.columns",
    "يبتريس_تاب_تاب_كونفيرت": "yeptris.tape.Tape.convert",
    "يبتريس_تاب_تاب_كيند": "yeptris.tape.Tape.kind",
    "يبتريس_تاب_تاب_لينك": "yeptris.tape.Tape.link",
    "يبتريس_جسون_دومبس": "yeptris.json.dumps",
    "يبتريس_جسون_فرّغ": "yeptris.json.dump",
    "يبتريس_جسون_لودس": "yeptris.json.loads",
    "يبتريس_جسون_ينجين": "yeptris.json.engine",
    "يبتريس_كبور_افيلابل": "yeptris.cbor.available",
    "يبتريس_كبور_حمّل": "yeptris.cbor.load",
    "يبتريس_كبور_حمّل_كل": "yeptris.cbor.load_all",
    "يبتريس_كبور_فرّغ": "yeptris.cbor.dump",
    "يبتريس_كبور_فرّغ_كل": "yeptris.cbor.dump_all",
    "يبتريس_يامل_ساف_حمّل": "yeptris.yaml.safe_load",
    "يبتريس_يامل_ساف_حمّل_كل": "yeptris.yaml.safe_load_all",
    "يبتريس_يامل_ساف_فرّغ": "yeptris.yaml.safe_dump",
    "يبتريس_يامل_ساف_فرّغ_كل": "yeptris.yaml.safe_dump_all",
    "يبتريس_يامل_يتش_دوكومينت": "yeptris.yaml.each_document",
    "يبتريس_يفينتس_افيلابل": "yeptris.events.available",
    "يبتريس_يفينتس_بول": "yeptris.events.pull",
    "يبتريس_يفينتس_بولير": "yeptris.events.Puller",
    "يبتريس_يفينتس_بولير_أغلق": "yeptris.events.Puller.close",
    "يبتريس_يفينتس_بولير_التالي": "yeptris.events.Puller.next",
    "يبتريس_يفينتس_بولير_التالي_باتش": "yeptris.events.Puller.next_batch",
    "يبتريس_يفينتس_بولير_ستاتوس": "yeptris.events.Puller.status",
    "يبتريس_يفينتس_يتيربارس": "yeptris.events.Iterparse",
    "يبتريس_يفينتس_يتيربارس_2": "yeptris.events.iterparse",
    "يبتريس_يفينتس_يتيربارس_أغلق": "yeptris.events.Iterparse.close",
    "يبتريس_يفينتس_يتيربارس_ستاتوس": "yeptris.events.Iterparse.status",
    "يبتريس_يفينتس_يفينت": "yeptris.events.Event",
}

YEPTRIS_CONSTS = {
    "يبتريس_بلان_PLAN_BOOL": "yeptris.plan.PLAN_BOOL",
    "يبتريس_بلان_PLAN_FLOAT": "yeptris.plan.PLAN_FLOAT",
    "يبتريس_بلان_PLAN_INT": "yeptris.plan.PLAN_INT",
    "يبتريس_بلان_PLAN_STR": "yeptris.plan.PLAN_STR",
    "يبتريس_تاب_KIND_CLOSE": "yeptris.tape.KIND_CLOSE",
    "يبتريس_تاب_KIND_DOC": "yeptris.tape.KIND_DOC",
    "يبتريس_تاب_KIND_FALSE": "yeptris.tape.KIND_FALSE",
    "يبتريس_تاب_KIND_FLOAT": "yeptris.tape.KIND_FLOAT",
    "يبتريس_تاب_KIND_INT": "yeptris.tape.KIND_INT",
    "يبتريس_تاب_KIND_MAP_OPEN": "yeptris.tape.KIND_MAP_OPEN",
    "يبتريس_تاب_KIND_NULL": "yeptris.tape.KIND_NULL",
    "يبتريس_تاب_KIND_NUM": "yeptris.tape.KIND_NUM",
    "يبتريس_تاب_KIND_SEQ_OPEN": "yeptris.tape.KIND_SEQ_OPEN",
    "يبتريس_تاب_KIND_STR": "yeptris.tape.KIND_STR",
    "يبتريس_تاب_KIND_TRUE": "yeptris.tape.KIND_TRUE",
    "يبتريس_كبور_صارم": "yeptris.cbor.STRICT",
    "يبتريس_كبور_كانونيكال": "yeptris.cbor.CANONICAL",
    "يبتريس_يفينتس_ALIAS": "yeptris.events.ALIAS",
    "يبتريس_يفينتس_OK": "yeptris.events.OK",
    "يبتريس_يفينتس_تدفق_END": "yeptris.events.STREAM_END",
    "يبتريس_يفينتس_تدفق_START": "yeptris.events.STREAM_START",
    "يبتريس_يفينتس_تسلسل_END": "yeptris.events.SEQUENCE_END",
    "يبتريس_يفينتس_تسلسل_START": "yeptris.events.SEQUENCE_START",
    "يبتريس_يفينتس_دوكومينت_END": "yeptris.events.DOCUMENT_END",
    "يبتريس_يفينتس_دوكومينت_START": "yeptris.events.DOCUMENT_START",
    "يبتريس_يفينتس_سكالار": "yeptris.events.SCALAR",
    "يبتريس_يفينتس_مابينج_END": "yeptris.events.MAPPING_END",
    "يبتريس_يفينتس_مابينج_START": "yeptris.events.MAPPING_START",
}

IMPORT_MODULES = ['yeptris', 'yeptris.cbor', 'yeptris.events', 'yeptris.json', 'yeptris.plan', 'yeptris.tape', 'yeptris.yaml']
IMPORT_CHECK = r"(?<![\w.])(?:yeptris)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

YEPTRIS_HELP = [
    "# yeptris - مكتبة yeptris للغة APL",
]

_YEPTRIS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _yeptris_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in YEPTRIS_CONSTS:
        return YEPTRIS_CONSTS[word]
    if word in YEPTRIS_FUNCS:
        return YEPTRIS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def YEPTRIS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _YEPTRIS_TOKEN.sub(_yeptris_replace, text)
