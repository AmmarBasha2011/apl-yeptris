Last updated: 2026-12-07

# مكتبة yeptris للغة APL

مكتبة yeptris للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `yeptris`.

## التثبيت

```
عمار مكتبة تحميل yeptris
```

أو من داخل مشروعك:

```apl
استورد yeptris
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `yeptris`، فلازم تكون متسطبة:

```
pip install yeptris
```

## الكلمات اللي بتضيفها

**76 عنصراً عربياً** (الدوال: 48، الثوابت: 28).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يبتريس_بلان_افيلابل` | `yeptris.plan.available` | دالة |
| `يبتريس_بلان_بلان` | `yeptris.plan.Plan` | دالة |
| `يبتريس_بلان_بلان_أغلق` | `yeptris.plan.Plan.close` | دالة |
| `يبتريس_بلان_بلان_نتيجة` | `yeptris.plan.PlanResult` | دالة |
| `يبتريس_بلان_بلان_نتيجة_أغلق` | `yeptris.plan.PlanResult.close` | دالة |
| `يبتريس_بلان_بلان_نتيجة_إلى_روس` | `yeptris.plan.PlanResult.to_rows` | دالة |
| `يبتريس_بلان_بلان_نتيجة_كولومن` | `yeptris.plan.PlanResult.column` | دالة |
| `يبتريس_بلان_بلان_نتيجة_كولومنس` | `yeptris.plan.PlanResult.columns` | دالة |
| `يبتريس_بلان_بلان_نتيجة_نولس` | `yeptris.plan.PlanResult.nulls` | دالة |
| `يبتريس_بلان_بلان_والك` | `yeptris.plan.Plan.walk` | دالة |
| `يبتريس_بلان_بلان_والك_تاب` | `yeptris.plan.Plan.walk_tape` | دالة |
| `يبتريس_بلان_كومبيل_بلان` | `yeptris.plan.compile_plan` | دالة |
| `يبتريس_تاب_افيلابل` | `yeptris.tape.available` | دالة |
| `يبتريس_تاب_بارس_تاب` | `yeptris.tape.parse_tape` | دالة |
| `يبتريس_تاب_تاب` | `yeptris.tape.Tape` | دالة |
| `يبتريس_تاب_تاب_أغلق` | `yeptris.tape.Tape.close` | دالة |
| `يبتريس_تاب_تاب_بايتات` | `yeptris.tape.Tape.bytes` | دالة |
| `يبتريس_تاب_تاب_سبان` | `yeptris.tape.Tape.span` | دالة |
| `يبتريس_تاب_تاب_كولومنس` | `yeptris.tape.Tape.columns` | دالة |
| `يبتريس_تاب_تاب_كونفيرت` | `yeptris.tape.Tape.convert` | دالة |
| `يبتريس_تاب_تاب_كيند` | `yeptris.tape.Tape.kind` | دالة |
| `يبتريس_تاب_تاب_لينك` | `yeptris.tape.Tape.link` | دالة |
| `يبتريس_جسون_دومبس` | `yeptris.json.dumps` | دالة |
| `يبتريس_جسون_فرّغ` | `yeptris.json.dump` | دالة |
| `يبتريس_جسون_لودس` | `yeptris.json.loads` | دالة |
| `يبتريس_جسون_ينجين` | `yeptris.json.engine` | دالة |
| `يبتريس_كبور_افيلابل` | `yeptris.cbor.available` | دالة |
| `يبتريس_كبور_حمّل` | `yeptris.cbor.load` | دالة |
| `يبتريس_كبور_حمّل_كل` | `yeptris.cbor.load_all` | دالة |
| `يبتريس_كبور_فرّغ` | `yeptris.cbor.dump` | دالة |
| `يبتريس_كبور_فرّغ_كل` | `yeptris.cbor.dump_all` | دالة |
| `يبتريس_يامل_ساف_حمّل` | `yeptris.yaml.safe_load` | دالة |
| `يبتريس_يامل_ساف_حمّل_كل` | `yeptris.yaml.safe_load_all` | دالة |
| `يبتريس_يامل_ساف_فرّغ` | `yeptris.yaml.safe_dump` | دالة |
| `يبتريس_يامل_ساف_فرّغ_كل` | `yeptris.yaml.safe_dump_all` | دالة |
| `يبتريس_يامل_يتش_دوكومينت` | `yeptris.yaml.each_document` | دالة |
| `يبتريس_يفينتس_افيلابل` | `yeptris.events.available` | دالة |
| `يبتريس_يفينتس_بول` | `yeptris.events.pull` | دالة |
| `يبتريس_يفينتس_بولير` | `yeptris.events.Puller` | دالة |
| `يبتريس_يفينتس_بولير_أغلق` | `yeptris.events.Puller.close` | دالة |
| `يبتريس_يفينتس_بولير_التالي` | `yeptris.events.Puller.next` | دالة |
| `يبتريس_يفينتس_بولير_التالي_باتش` | `yeptris.events.Puller.next_batch` | دالة |
| `يبتريس_يفينتس_بولير_ستاتوس` | `yeptris.events.Puller.status` | دالة |
| `يبتريس_يفينتس_يتيربارس` | `yeptris.events.Iterparse` | دالة |
| `يبتريس_يفينتس_يتيربارس_2` | `yeptris.events.iterparse` | دالة |
| `يبتريس_يفينتس_يتيربارس_أغلق` | `yeptris.events.Iterparse.close` | دالة |
| `يبتريس_يفينتس_يتيربارس_ستاتوس` | `yeptris.events.Iterparse.status` | دالة |
| `يبتريس_يفينتس_يفينت` | `yeptris.events.Event` | دالة |
| `يبتريس_بلان_PLAN_BOOL` | `yeptris.plan.PLAN_BOOL` | ثابت |
| `يبتريس_بلان_PLAN_FLOAT` | `yeptris.plan.PLAN_FLOAT` | ثابت |
| `يبتريس_بلان_PLAN_INT` | `yeptris.plan.PLAN_INT` | ثابت |
| `يبتريس_بلان_PLAN_STR` | `yeptris.plan.PLAN_STR` | ثابت |
| `يبتريس_تاب_KIND_CLOSE` | `yeptris.tape.KIND_CLOSE` | ثابت |
| `يبتريس_تاب_KIND_DOC` | `yeptris.tape.KIND_DOC` | ثابت |
| `يبتريس_تاب_KIND_FALSE` | `yeptris.tape.KIND_FALSE` | ثابت |
| `يبتريس_تاب_KIND_FLOAT` | `yeptris.tape.KIND_FLOAT` | ثابت |
| `يبتريس_تاب_KIND_INT` | `yeptris.tape.KIND_INT` | ثابت |
| `يبتريس_تاب_KIND_MAP_OPEN` | `yeptris.tape.KIND_MAP_OPEN` | ثابت |
| `يبتريس_تاب_KIND_NULL` | `yeptris.tape.KIND_NULL` | ثابت |
| `يبتريس_تاب_KIND_NUM` | `yeptris.tape.KIND_NUM` | ثابت |
| `يبتريس_تاب_KIND_SEQ_OPEN` | `yeptris.tape.KIND_SEQ_OPEN` | ثابت |
| `يبتريس_تاب_KIND_STR` | `yeptris.tape.KIND_STR` | ثابت |
| `يبتريس_تاب_KIND_TRUE` | `yeptris.tape.KIND_TRUE` | ثابت |
| `يبتريس_كبور_صارم` | `yeptris.cbor.STRICT` | ثابت |
| `يبتريس_كبور_كانونيكال` | `yeptris.cbor.CANONICAL` | ثابت |
| `يبتريس_يفينتس_ALIAS` | `yeptris.events.ALIAS` | ثابت |
| `يبتريس_يفينتس_OK` | `yeptris.events.OK` | ثابت |
| `يبتريس_يفينتس_تدفق_END` | `yeptris.events.STREAM_END` | ثابت |
| `يبتريس_يفينتس_تدفق_START` | `yeptris.events.STREAM_START` | ثابت |
| `يبتريس_يفينتس_تسلسل_END` | `yeptris.events.SEQUENCE_END` | ثابت |
| `يبتريس_يفينتس_تسلسل_START` | `yeptris.events.SEQUENCE_START` | ثابت |
| `يبتريس_يفينتس_دوكومينت_END` | `yeptris.events.DOCUMENT_END` | ثابت |
| `يبتريس_يفينتس_دوكومينت_START` | `yeptris.events.DOCUMENT_START` | ثابت |
| `يبتريس_يفينتس_سكالار` | `yeptris.events.SCALAR` | ثابت |
| `يبتريس_يفينتس_مابينج_END` | `yeptris.events.MAPPING_END` | ثابت |
| `يبتريس_يفينتس_مابينج_START` | `yeptris.events.MAPPING_START` | ثابت |
