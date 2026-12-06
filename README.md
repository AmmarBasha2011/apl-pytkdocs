# مكتبة pytkdocs للغة APL

مكتبة pytkdocs للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pytkdocs`.

## التثبيت

```
عمار مكتبة تحميل pytkdocs
```

أو من داخل مشروعك:

```apl
استورد pytkdocs
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pytkdocs`، فلازم تكون متسطبة:

```
pip install pytkdocs
```

## الكلمات اللي بتضيفها

**112 عنصراً عربياً** (الدوال: 111، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيتكدوكس_بارسيرس_اتريبوتيس_بيك_تارجيت` | `pytkdocs.parsers.attributes.pick_target` | دالة |
| `بيتكدوكس_بارسيرس_اتريبوتيس_جلب_أزواج` | `pytkdocs.parsers.attributes.get_pairs` | دالة |
| `بيتكدوكس_بارسيرس_اتريبوتيس_جلب_مودول_ور_كلاس_اتريبوتيس` | `pytkdocs.parsers.attributes.get_module_or_class_attributes` | دالة |
| `بيتكدوكس_بارسيرس_اتريبوتيس_جلب_نوديس` | `pytkdocs.parsers.attributes.get_nodes` | دالة |
| `بيتكدوكس_بارسيرس_اتريبوتيس_ريكورس_عند_نود` | `pytkdocs.parsers.attributes.recurse_on_node` | دالة |
| `بيتكدوكس_بارسيرس_اتريبوتيس_كومبين` | `pytkdocs.parsers.attributes.combine` | دالة |
| `بيتكدوكس_بارسيرس_اتريبوتيس_ميرج` | `pytkdocs.parsers.attributes.merge` | دالة |
| `بيتكدوكس_بارسيرس_اتريبوتيس_ونبارس_انوتاتيون` | `pytkdocs.parsers.attributes.unparse_annotation` | دالة |
| `بيتكدوكس_بارسيرس_دوكسترينجس_أساس_اتريبوت` | `pytkdocs.parsers.docstrings.base.Attribute` | دالة |
| `بيتكدوكس_بارسيرس_دوكسترينجس_أساس_انوتاتيد_وبجيكت` | `pytkdocs.parsers.docstrings.base.AnnotatedObject` | دالة |
| `بيتكدوكس_بارسيرس_دوكسترينجس_أساس_باراميتير` | `pytkdocs.parsers.docstrings.base.Parameter` | دالة |
| `بيتكدوكس_بارسيرس_دوكسترينجس_أساس_بارسير` | `pytkdocs.parsers.docstrings.base.Parser` | دالة |
| `بيتكدوكس_بارسيرس_دوكسترينجس_أساس_بارسير_بارس` | `pytkdocs.parsers.docstrings.base.Parser.parse` | دالة |
| `بيتكدوكس_بارسيرس_دوكسترينجس_أساس_بارسير_بارس_سيكتيونس` | `pytkdocs.parsers.docstrings.base.Parser.parse_sections` | دالة |
| `بيتكدوكس_بارسيرس_دوكسترينجس_أساس_بارسير_خطأ` | `pytkdocs.parsers.docstrings.base.Parser.error` | دالة |
| `بيتكدوكس_بارسيرس_دوكسترينجس_أساس_سيكتيون` | `pytkdocs.parsers.docstrings.base.Section` | دالة |
| `بيتكدوكس_بارسيرس_دوكسترينجس_أساس_ونافيلابل_بارسير` | `pytkdocs.parsers.docstrings.base.UnavailableParser` | دالة |
| `بيتكدوكس_بارسيرس_دوكسترينجس_أساس_ونافيلابل_بارسير_بارس` | `pytkdocs.parsers.docstrings.base.UnavailableParser.parse` | دالة |
| `بيتكدوكس_بارسيرس_دوكسترينجس_جوجل_جوجل` | `pytkdocs.parsers.docstrings.google.Google` | دالة |
| `بيتكدوكس_بارسيرس_دوكسترينجس_جوجل_جوجل_اقرأ_اتريبوتيس_سيكتيون` | `pytkdocs.parsers.docstrings.google.Google.read_attributes_section` | دالة |
| `بيتكدوكس_بارسيرس_دوكسترينجس_جوجل_جوجل_اقرأ_باراميتيرس_سيكتيون` | `pytkdocs.parsers.docstrings.google.Google.read_parameters_section` | دالة |
| `بيتكدوكس_بارسيرس_دوكسترينجس_جوجل_جوجل_اقرأ_بلوك` | `pytkdocs.parsers.docstrings.google.Google.read_block` | دالة |
| `بيتكدوكس_بارسيرس_دوكسترينجس_جوجل_جوجل_اقرأ_بلوك_عناصر` | `pytkdocs.parsers.docstrings.google.Google.read_block_items` | دالة |
| `بيتكدوكس_بارسيرس_دوكسترينجس_جوجل_جوجل_اقرأ_ريتورن_سيكتيون` | `pytkdocs.parsers.docstrings.google.Google.read_return_section` | دالة |
| `بيتكدوكس_بارسيرس_دوكسترينجس_جوجل_جوجل_اقرأ_كيورد_ارجومينتس_سيكتيون` | `pytkdocs.parsers.docstrings.google.Google.read_keyword_arguments_section` | دالة |
| `بيتكدوكس_بارسيرس_دوكسترينجس_جوجل_جوجل_اقرأ_يكسامبليس_سيكتيون` | `pytkdocs.parsers.docstrings.google.Google.read_examples_section` | دالة |
| `بيتكدوكس_بارسيرس_دوكسترينجس_جوجل_جوجل_اقرأ_يكسيبتيونس_سيكتيون` | `pytkdocs.parsers.docstrings.google.Google.read_exceptions_section` | دالة |
| `بيتكدوكس_بارسيرس_دوكسترينجس_جوجل_جوجل_اقرأ_يلد_سيكتيون` | `pytkdocs.parsers.docstrings.google.Google.read_yield_section` | دالة |
| `بيتكدوكس_بارسيرس_دوكسترينجس_جوجل_جوجل_بارس_سيكتيونس` | `pytkdocs.parsers.docstrings.google.Google.parse_sections` | دالة |
| `بيتكدوكس_بارسيرس_دوكسترينجس_جوجل_هل_يمبتي_سطر` | `pytkdocs.parsers.docstrings.google.is_empty_line` | دالة |
| `بيتكدوكس_بارسيرس_دوكسترينجس_ريستروكتوريد_نص_اتريبوتيس_قاموس` | `pytkdocs.parsers.docstrings.restructured_text.AttributesDict` | دالة |
| `بيتكدوكس_بارسيرس_دوكسترينجس_ريستروكتوريد_نص_بارس_كونتيكست` | `pytkdocs.parsers.docstrings.restructured_text.ParseContext` | دالة |
| `بيتكدوكس_بارسيرس_دوكسترينجس_ريستروكتوريد_نص_بارسيد_ديريكتيف` | `pytkdocs.parsers.docstrings.restructured_text.ParsedDirective` | دالة |
| `بيتكدوكس_بارسيرس_دوكسترينجس_ريستروكتوريد_نص_بارسيد_قيم` | `pytkdocs.parsers.docstrings.restructured_text.ParsedValues` | دالة |
| `بيتكدوكس_بارسيرس_دوكسترينجس_ريستروكتوريد_نص_ريستروكتوريد_نص` | `pytkdocs.parsers.docstrings.restructured_text.RestructuredText` | دالة |
| `بيتكدوكس_بارسيرس_دوكسترينجس_ريستروكتوريد_نص_ريستروكتوريد_نص_بارس_سيكتيونس` | `pytkdocs.parsers.docstrings.restructured_text.RestructuredText.parse_sections` | دالة |
| `بيتكدوكس_بارسيرس_دوكسترينجس_ريستروكتوريد_نص_فيلد_نوع` | `pytkdocs.parsers.docstrings.restructured_text.FieldType` | دالة |
| `بيتكدوكس_بارسيرس_دوكسترينجس_ريستروكتوريد_نص_فيلد_نوع_مطابقات` | `pytkdocs.parsers.docstrings.restructured_text.FieldType.matches` | دالة |
| `بيتكدوكس_بارسيرس_دوكسترينجس_ماركدون_ماركدون` | `pytkdocs.parsers.docstrings.markdown.Markdown` | دالة |
| `بيتكدوكس_بارسيرس_دوكسترينجس_ماركدون_ماركدون_بارس_سيكتيونس` | `pytkdocs.parsers.docstrings.markdown.Markdown.parse_sections` | دالة |
| `بيتكدوكس_ديبوج_باكاج` | `pytkdocs.debug.Package` | دالة |
| `بيتكدوكس_ديبوج_برينت_ديبوج_معلومات` | `pytkdocs.debug.print_debug_info` | دالة |
| `بيتكدوكس_ديبوج_جلب_ديبوج_معلومات` | `pytkdocs.debug.get_debug_info` | دالة |
| `بيتكدوكس_ديبوج_جلب_فيرسيون` | `pytkdocs.debug.get_version` | دالة |
| `بيتكدوكس_ديبوج_فاريابل` | `pytkdocs.debug.Variable` | دالة |
| `بيتكدوكس_ديبوج_ينفيرونمينت` | `pytkdocs.debug.Environment` | دالة |
| `بيتكدوكس_سيرياليزير_انوتاتيون_إلى_نص` | `pytkdocs.serializer.annotation_to_string` | دالة |
| `بيتكدوكس_سيرياليزير_جينيريك_ميتا` | `pytkdocs.serializer.GenericMeta` | دالة |
| `بيتكدوكس_سيرياليزير_ريبويلد_وبتيونال` | `pytkdocs.serializer.rebuild_optional` | دالة |
| `بيتكدوكس_سيرياليزير_سيرياليز_اتريبوت` | `pytkdocs.serializer.serialize_attribute` | دالة |
| `بيتكدوكس_سيرياليزير_سيرياليز_انوتاتيد_وبجيكت` | `pytkdocs.serializer.serialize_annotated_object` | دالة |
| `بيتكدوكس_سيرياليزير_سيرياليز_باراميتير` | `pytkdocs.serializer.serialize_parameter` | دالة |
| `بيتكدوكس_سيرياليزير_سيرياليز_دوكسترينج_سيكتيون` | `pytkdocs.serializer.serialize_docstring_section` | دالة |
| `بيتكدوكس_سيرياليزير_سيرياليز_ساورك` | `pytkdocs.serializer.serialize_source` | دالة |
| `بيتكدوكس_سيرياليزير_سيرياليز_سيجناتور` | `pytkdocs.serializer.serialize_signature` | دالة |
| `بيتكدوكس_سيرياليزير_سيرياليز_سيجناتور_باراميتير` | `pytkdocs.serializer.serialize_signature_parameter` | دالة |
| `بيتكدوكس_سيرياليزير_سيرياليز_وبجيكت` | `pytkdocs.serializer.serialize_object` | دالة |
| `بيتكدوكس_كلي_بروسيس_إعداد` | `pytkdocs.cli.process_config` | دالة |
| `بيتكدوكس_كلي_بروسيس_جسون` | `pytkdocs.cli.process_json` | دالة |
| `بيتكدوكس_كلي_جلب_بارسير` | `pytkdocs.cli.get_parser` | دالة |
| `بيتكدوكس_كلي_ديسكارديد_ستداوت` | `pytkdocs.cli.discarded_stdout` | دالة |
| `بيتكدوكس_كلي_مين` | `pytkdocs.cli.main` | دالة |
| `بيتكدوكس_كلي_يكستراكت_دوكسترينج_بارسينج_يرورس` | `pytkdocs.cli.extract_docstring_parsing_errors` | دالة |
| `بيتكدوكس_كلي_يكستراكت_يرورس` | `pytkdocs.cli.extract_errors` | دالة |
| `بيتكدوكس_لودير_جلب_فيلدس` | `pytkdocs.loader.get_fields` | دالة |
| `بيتكدوكس_لودير_جلب_وبجيكت_تري` | `pytkdocs.loader.get_object_tree` | دالة |
| `بيتكدوكس_لودير_فيلد_هل_ينهيريتيد` | `pytkdocs.loader.field_is_inherited` | دالة |
| `بيتكدوكس_لودير_قسّم_اتر_اسم` | `pytkdocs.loader.split_attr_name` | دالة |
| `بيتكدوكس_لودير_لودير` | `pytkdocs.loader.Loader` | دالة |
| `بيتكدوكس_لودير_لودير_أضف_فيلدس` | `pytkdocs.loader.Loader.add_fields` | دالة |
| `بيتكدوكس_لودير_لودير_جلب_اتريبوت_دوكومينتاتيون` | `pytkdocs.loader.Loader.get_attribute_documentation` | دالة |
| `بيتكدوكس_لودير_لودير_جلب_انوتاتيد_داتاكلاس_فيلد` | `pytkdocs.loader.Loader.get_annotated_dataclass_field` | دالة |
| `بيتكدوكس_لودير_لودير_جلب_بروبيرتي_دوكومينتاتيون` | `pytkdocs.loader.Loader.get_property_documentation` | دالة |
| `بيتكدوكس_لودير_لودير_جلب_بيدانتيك_فيلد_دوكومينتاتيون` | `pytkdocs.loader.Loader.get_pydantic_field_documentation` | دالة |
| `بيتكدوكس_لودير_لودير_جلب_دجانجو_فيلد_دوكومينتاتيون` | `pytkdocs.loader.Loader.get_django_field_documentation` | دالة |
| `بيتكدوكس_لودير_لودير_جلب_ريجولار_ميثود_دوكومينتاتيون` | `pytkdocs.loader.Loader.get_regular_method_documentation` | دالة |
| `بيتكدوكس_لودير_لودير_جلب_ستاتيكميثود_دوكومينتاتيون` | `pytkdocs.loader.Loader.get_staticmethod_documentation` | دالة |
| `بيتكدوكس_لودير_لودير_جلب_فونكتيون_دوكومينتاتيون` | `pytkdocs.loader.Loader.get_function_documentation` | دالة |
| `بيتكدوكس_لودير_لودير_جلب_كلاس_دوكومينتاتيون` | `pytkdocs.loader.Loader.get_class_documentation` | دالة |
| `بيتكدوكس_لودير_لودير_جلب_كلاسميثود_دوكومينتاتيون` | `pytkdocs.loader.Loader.get_classmethod_documentation` | دالة |
| `بيتكدوكس_لودير_لودير_جلب_مارشمالو_فيلد_دوكومينتاتيون` | `pytkdocs.loader.Loader.get_marshmallow_field_documentation` | دالة |
| `بيتكدوكس_لودير_لودير_جلب_مودول_دوكومينتاتيون` | `pytkdocs.loader.Loader.get_module_documentation` | دالة |
| `بيتكدوكس_لودير_لودير_جلب_ميثود_دوكومينتاتيون` | `pytkdocs.loader.Loader.get_method_documentation` | دالة |
| `بيتكدوكس_لودير_لودير_جلب_وبجيكت_دوكومينتاتيون` | `pytkdocs.loader.Loader.get_object_documentation` | دالة |
| `بيتكدوكس_لودير_لودير_ديتيكت_فيلد_موديل` | `pytkdocs.loader.Loader.detect_field_model` | دالة |
| `بيتكدوكس_لودير_لودير_سيليكت` | `pytkdocs.loader.Loader.select` | دالة |
| `بيتكدوكس_لودير_لودير_صفّي_اسم_اوت` | `pytkdocs.loader.Loader.filter_name_out` | دالة |
| `بيتكدوكس_لودير_وبجيكت_نود` | `pytkdocs.loader.ObjectNode` | دالة |
| `بيتكدوكس_لودير_وبجيكت_نود_بارينت_هل_كلاس` | `pytkdocs.loader.ObjectNode.parent_is_class` | دالة |
| `بيتكدوكس_لودير_وبجيكت_نود_هل_بروبيرتي` | `pytkdocs.loader.ObjectNode.is_property` | دالة |
| `بيتكدوكس_لودير_وبجيكت_نود_هل_ستاتيكميثود` | `pytkdocs.loader.ObjectNode.is_staticmethod` | دالة |
| `بيتكدوكس_لودير_وبجيكت_نود_هل_فونكتيون` | `pytkdocs.loader.ObjectNode.is_function` | دالة |
| `بيتكدوكس_لودير_وبجيكت_نود_هل_كلاس` | `pytkdocs.loader.ObjectNode.is_class` | دالة |
| `بيتكدوكس_لودير_وبجيكت_نود_هل_كلاسميثود` | `pytkdocs.loader.ObjectNode.is_classmethod` | دالة |
| `بيتكدوكس_لودير_وبجيكت_نود_هل_كوراوتين_فونكتيون` | `pytkdocs.loader.ObjectNode.is_coroutine_function` | دالة |
| `بيتكدوكس_لودير_وبجيكت_نود_هل_مخزّن_بروبيرتي` | `pytkdocs.loader.ObjectNode.is_cached_property` | دالة |
| `بيتكدوكس_لودير_وبجيكت_نود_هل_مودول` | `pytkdocs.loader.ObjectNode.is_module` | دالة |
| `بيتكدوكس_لودير_وبجيكت_نود_هل_ميثود` | `pytkdocs.loader.ObjectNode.is_method` | دالة |
| `بيتكدوكس_لودير_وبجيكت_نود_هل_ميثود_ديسكريبتور` | `pytkdocs.loader.ObjectNode.is_method_descriptor` | دالة |
| `بيتكدوكس_وبجيكتس_اتريبوت` | `pytkdocs.objects.Attribute` | دالة |
| `بيتكدوكس_وبجيكتس_ساورك` | `pytkdocs.objects.Source` | دالة |
| `بيتكدوكس_وبجيكتس_فونكتيون` | `pytkdocs.objects.Function` | دالة |
| `بيتكدوكس_وبجيكتس_كلاس` | `pytkdocs.objects.Class` | دالة |
| `بيتكدوكس_وبجيكتس_مودول` | `pytkdocs.objects.Module` | دالة |
| `بيتكدوكس_وبجيكتس_ميثود` | `pytkdocs.objects.Method` | دالة |
| `بيتكدوكس_وبجيكتس_وبجيكت` | `pytkdocs.objects.Object` | دالة |
| `بيتكدوكس_وبجيكتس_وبجيكت_أضف_تشيلد` | `pytkdocs.objects.Object.add_child` | دالة |
| `بيتكدوكس_وبجيكتس_وبجيكت_أضف_تشيلدرين` | `pytkdocs.objects.Object.add_children` | دالة |
| `بيتكدوكس_وبجيكتس_وبجيكت_بارس_دوكسترينج` | `pytkdocs.objects.Object.parse_docstring` | دالة |
| `بيتكدوكس_وبجيكتس_وبجيكت_بارس_كل_دوكسترينجس` | `pytkdocs.objects.Object.parse_all_docstrings` | دالة |
| `بيتكدوكس_وبجيكتس_وبجيكت_يملك_كونتينتس` | `pytkdocs.objects.Object.has_contents` | دالة |
| `بيتكدوكس_كلي_TYPE_تشيكينج` | `pytkdocs.cli.TYPE_CHECKING` | ثابت |
