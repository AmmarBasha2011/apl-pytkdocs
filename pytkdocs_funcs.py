"""مولّد تلقائياً — مكتبة pytkdocs لـ APL.

مكتبة pytkdocs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytkdocs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTKDOCS_FUNCS = {
    "بيتكدوكس_بارسيرس_اتريبوتيس_بيك_تارجيت": "pytkdocs.parsers.attributes.pick_target",
    "بيتكدوكس_بارسيرس_اتريبوتيس_جلب_أزواج": "pytkdocs.parsers.attributes.get_pairs",
    "بيتكدوكس_بارسيرس_اتريبوتيس_جلب_مودول_ور_كلاس_اتريبوتيس": "pytkdocs.parsers.attributes.get_module_or_class_attributes",
    "بيتكدوكس_بارسيرس_اتريبوتيس_جلب_نوديس": "pytkdocs.parsers.attributes.get_nodes",
    "بيتكدوكس_بارسيرس_اتريبوتيس_ريكورس_عند_نود": "pytkdocs.parsers.attributes.recurse_on_node",
    "بيتكدوكس_بارسيرس_اتريبوتيس_كومبين": "pytkdocs.parsers.attributes.combine",
    "بيتكدوكس_بارسيرس_اتريبوتيس_ميرج": "pytkdocs.parsers.attributes.merge",
    "بيتكدوكس_بارسيرس_اتريبوتيس_ونبارس_انوتاتيون": "pytkdocs.parsers.attributes.unparse_annotation",
    "بيتكدوكس_بارسيرس_دوكسترينجس_أساس_اتريبوت": "pytkdocs.parsers.docstrings.base.Attribute",
    "بيتكدوكس_بارسيرس_دوكسترينجس_أساس_انوتاتيد_وبجيكت": "pytkdocs.parsers.docstrings.base.AnnotatedObject",
    "بيتكدوكس_بارسيرس_دوكسترينجس_أساس_باراميتير": "pytkdocs.parsers.docstrings.base.Parameter",
    "بيتكدوكس_بارسيرس_دوكسترينجس_أساس_بارسير": "pytkdocs.parsers.docstrings.base.Parser",
    "بيتكدوكس_بارسيرس_دوكسترينجس_أساس_بارسير_بارس": "pytkdocs.parsers.docstrings.base.Parser.parse",
    "بيتكدوكس_بارسيرس_دوكسترينجس_أساس_بارسير_بارس_سيكتيونس": "pytkdocs.parsers.docstrings.base.Parser.parse_sections",
    "بيتكدوكس_بارسيرس_دوكسترينجس_أساس_بارسير_خطأ": "pytkdocs.parsers.docstrings.base.Parser.error",
    "بيتكدوكس_بارسيرس_دوكسترينجس_أساس_سيكتيون": "pytkdocs.parsers.docstrings.base.Section",
    "بيتكدوكس_بارسيرس_دوكسترينجس_أساس_ونافيلابل_بارسير": "pytkdocs.parsers.docstrings.base.UnavailableParser",
    "بيتكدوكس_بارسيرس_دوكسترينجس_أساس_ونافيلابل_بارسير_بارس": "pytkdocs.parsers.docstrings.base.UnavailableParser.parse",
    "بيتكدوكس_بارسيرس_دوكسترينجس_جوجل_جوجل": "pytkdocs.parsers.docstrings.google.Google",
    "بيتكدوكس_بارسيرس_دوكسترينجس_جوجل_جوجل_اقرأ_اتريبوتيس_سيكتيون": "pytkdocs.parsers.docstrings.google.Google.read_attributes_section",
    "بيتكدوكس_بارسيرس_دوكسترينجس_جوجل_جوجل_اقرأ_باراميتيرس_سيكتيون": "pytkdocs.parsers.docstrings.google.Google.read_parameters_section",
    "بيتكدوكس_بارسيرس_دوكسترينجس_جوجل_جوجل_اقرأ_بلوك": "pytkdocs.parsers.docstrings.google.Google.read_block",
    "بيتكدوكس_بارسيرس_دوكسترينجس_جوجل_جوجل_اقرأ_بلوك_عناصر": "pytkdocs.parsers.docstrings.google.Google.read_block_items",
    "بيتكدوكس_بارسيرس_دوكسترينجس_جوجل_جوجل_اقرأ_ريتورن_سيكتيون": "pytkdocs.parsers.docstrings.google.Google.read_return_section",
    "بيتكدوكس_بارسيرس_دوكسترينجس_جوجل_جوجل_اقرأ_كيورد_ارجومينتس_سيكتيون": "pytkdocs.parsers.docstrings.google.Google.read_keyword_arguments_section",
    "بيتكدوكس_بارسيرس_دوكسترينجس_جوجل_جوجل_اقرأ_يكسامبليس_سيكتيون": "pytkdocs.parsers.docstrings.google.Google.read_examples_section",
    "بيتكدوكس_بارسيرس_دوكسترينجس_جوجل_جوجل_اقرأ_يكسيبتيونس_سيكتيون": "pytkdocs.parsers.docstrings.google.Google.read_exceptions_section",
    "بيتكدوكس_بارسيرس_دوكسترينجس_جوجل_جوجل_اقرأ_يلد_سيكتيون": "pytkdocs.parsers.docstrings.google.Google.read_yield_section",
    "بيتكدوكس_بارسيرس_دوكسترينجس_جوجل_جوجل_بارس_سيكتيونس": "pytkdocs.parsers.docstrings.google.Google.parse_sections",
    "بيتكدوكس_بارسيرس_دوكسترينجس_جوجل_هل_يمبتي_سطر": "pytkdocs.parsers.docstrings.google.is_empty_line",
    "بيتكدوكس_بارسيرس_دوكسترينجس_ريستروكتوريد_نص_اتريبوتيس_قاموس": "pytkdocs.parsers.docstrings.restructured_text.AttributesDict",
    "بيتكدوكس_بارسيرس_دوكسترينجس_ريستروكتوريد_نص_بارس_كونتيكست": "pytkdocs.parsers.docstrings.restructured_text.ParseContext",
    "بيتكدوكس_بارسيرس_دوكسترينجس_ريستروكتوريد_نص_بارسيد_ديريكتيف": "pytkdocs.parsers.docstrings.restructured_text.ParsedDirective",
    "بيتكدوكس_بارسيرس_دوكسترينجس_ريستروكتوريد_نص_بارسيد_قيم": "pytkdocs.parsers.docstrings.restructured_text.ParsedValues",
    "بيتكدوكس_بارسيرس_دوكسترينجس_ريستروكتوريد_نص_ريستروكتوريد_نص": "pytkdocs.parsers.docstrings.restructured_text.RestructuredText",
    "بيتكدوكس_بارسيرس_دوكسترينجس_ريستروكتوريد_نص_ريستروكتوريد_نص_بارس_سيكتيونس": "pytkdocs.parsers.docstrings.restructured_text.RestructuredText.parse_sections",
    "بيتكدوكس_بارسيرس_دوكسترينجس_ريستروكتوريد_نص_فيلد_نوع": "pytkdocs.parsers.docstrings.restructured_text.FieldType",
    "بيتكدوكس_بارسيرس_دوكسترينجس_ريستروكتوريد_نص_فيلد_نوع_مطابقات": "pytkdocs.parsers.docstrings.restructured_text.FieldType.matches",
    "بيتكدوكس_بارسيرس_دوكسترينجس_ماركدون_ماركدون": "pytkdocs.parsers.docstrings.markdown.Markdown",
    "بيتكدوكس_بارسيرس_دوكسترينجس_ماركدون_ماركدون_بارس_سيكتيونس": "pytkdocs.parsers.docstrings.markdown.Markdown.parse_sections",
    "بيتكدوكس_ديبوج_باكاج": "pytkdocs.debug.Package",
    "بيتكدوكس_ديبوج_برينت_ديبوج_معلومات": "pytkdocs.debug.print_debug_info",
    "بيتكدوكس_ديبوج_جلب_ديبوج_معلومات": "pytkdocs.debug.get_debug_info",
    "بيتكدوكس_ديبوج_جلب_فيرسيون": "pytkdocs.debug.get_version",
    "بيتكدوكس_ديبوج_فاريابل": "pytkdocs.debug.Variable",
    "بيتكدوكس_ديبوج_ينفيرونمينت": "pytkdocs.debug.Environment",
    "بيتكدوكس_سيرياليزير_انوتاتيون_إلى_نص": "pytkdocs.serializer.annotation_to_string",
    "بيتكدوكس_سيرياليزير_جينيريك_ميتا": "pytkdocs.serializer.GenericMeta",
    "بيتكدوكس_سيرياليزير_ريبويلد_وبتيونال": "pytkdocs.serializer.rebuild_optional",
    "بيتكدوكس_سيرياليزير_سيرياليز_اتريبوت": "pytkdocs.serializer.serialize_attribute",
    "بيتكدوكس_سيرياليزير_سيرياليز_انوتاتيد_وبجيكت": "pytkdocs.serializer.serialize_annotated_object",
    "بيتكدوكس_سيرياليزير_سيرياليز_باراميتير": "pytkdocs.serializer.serialize_parameter",
    "بيتكدوكس_سيرياليزير_سيرياليز_دوكسترينج_سيكتيون": "pytkdocs.serializer.serialize_docstring_section",
    "بيتكدوكس_سيرياليزير_سيرياليز_ساورك": "pytkdocs.serializer.serialize_source",
    "بيتكدوكس_سيرياليزير_سيرياليز_سيجناتور": "pytkdocs.serializer.serialize_signature",
    "بيتكدوكس_سيرياليزير_سيرياليز_سيجناتور_باراميتير": "pytkdocs.serializer.serialize_signature_parameter",
    "بيتكدوكس_سيرياليزير_سيرياليز_وبجيكت": "pytkdocs.serializer.serialize_object",
    "بيتكدوكس_كلي_بروسيس_إعداد": "pytkdocs.cli.process_config",
    "بيتكدوكس_كلي_بروسيس_جسون": "pytkdocs.cli.process_json",
    "بيتكدوكس_كلي_جلب_بارسير": "pytkdocs.cli.get_parser",
    "بيتكدوكس_كلي_ديسكارديد_ستداوت": "pytkdocs.cli.discarded_stdout",
    "بيتكدوكس_كلي_مين": "pytkdocs.cli.main",
    "بيتكدوكس_كلي_يكستراكت_دوكسترينج_بارسينج_يرورس": "pytkdocs.cli.extract_docstring_parsing_errors",
    "بيتكدوكس_كلي_يكستراكت_يرورس": "pytkdocs.cli.extract_errors",
    "بيتكدوكس_لودير_جلب_فيلدس": "pytkdocs.loader.get_fields",
    "بيتكدوكس_لودير_جلب_وبجيكت_تري": "pytkdocs.loader.get_object_tree",
    "بيتكدوكس_لودير_فيلد_هل_ينهيريتيد": "pytkdocs.loader.field_is_inherited",
    "بيتكدوكس_لودير_قسّم_اتر_اسم": "pytkdocs.loader.split_attr_name",
    "بيتكدوكس_لودير_لودير": "pytkdocs.loader.Loader",
    "بيتكدوكس_لودير_لودير_أضف_فيلدس": "pytkdocs.loader.Loader.add_fields",
    "بيتكدوكس_لودير_لودير_جلب_اتريبوت_دوكومينتاتيون": "pytkdocs.loader.Loader.get_attribute_documentation",
    "بيتكدوكس_لودير_لودير_جلب_انوتاتيد_داتاكلاس_فيلد": "pytkdocs.loader.Loader.get_annotated_dataclass_field",
    "بيتكدوكس_لودير_لودير_جلب_بروبيرتي_دوكومينتاتيون": "pytkdocs.loader.Loader.get_property_documentation",
    "بيتكدوكس_لودير_لودير_جلب_بيدانتيك_فيلد_دوكومينتاتيون": "pytkdocs.loader.Loader.get_pydantic_field_documentation",
    "بيتكدوكس_لودير_لودير_جلب_دجانجو_فيلد_دوكومينتاتيون": "pytkdocs.loader.Loader.get_django_field_documentation",
    "بيتكدوكس_لودير_لودير_جلب_ريجولار_ميثود_دوكومينتاتيون": "pytkdocs.loader.Loader.get_regular_method_documentation",
    "بيتكدوكس_لودير_لودير_جلب_ستاتيكميثود_دوكومينتاتيون": "pytkdocs.loader.Loader.get_staticmethod_documentation",
    "بيتكدوكس_لودير_لودير_جلب_فونكتيون_دوكومينتاتيون": "pytkdocs.loader.Loader.get_function_documentation",
    "بيتكدوكس_لودير_لودير_جلب_كلاس_دوكومينتاتيون": "pytkdocs.loader.Loader.get_class_documentation",
    "بيتكدوكس_لودير_لودير_جلب_كلاسميثود_دوكومينتاتيون": "pytkdocs.loader.Loader.get_classmethod_documentation",
    "بيتكدوكس_لودير_لودير_جلب_مارشمالو_فيلد_دوكومينتاتيون": "pytkdocs.loader.Loader.get_marshmallow_field_documentation",
    "بيتكدوكس_لودير_لودير_جلب_مودول_دوكومينتاتيون": "pytkdocs.loader.Loader.get_module_documentation",
    "بيتكدوكس_لودير_لودير_جلب_ميثود_دوكومينتاتيون": "pytkdocs.loader.Loader.get_method_documentation",
    "بيتكدوكس_لودير_لودير_جلب_وبجيكت_دوكومينتاتيون": "pytkdocs.loader.Loader.get_object_documentation",
    "بيتكدوكس_لودير_لودير_ديتيكت_فيلد_موديل": "pytkdocs.loader.Loader.detect_field_model",
    "بيتكدوكس_لودير_لودير_سيليكت": "pytkdocs.loader.Loader.select",
    "بيتكدوكس_لودير_لودير_صفّي_اسم_اوت": "pytkdocs.loader.Loader.filter_name_out",
    "بيتكدوكس_لودير_وبجيكت_نود": "pytkdocs.loader.ObjectNode",
    "بيتكدوكس_لودير_وبجيكت_نود_بارينت_هل_كلاس": "pytkdocs.loader.ObjectNode.parent_is_class",
    "بيتكدوكس_لودير_وبجيكت_نود_هل_بروبيرتي": "pytkdocs.loader.ObjectNode.is_property",
    "بيتكدوكس_لودير_وبجيكت_نود_هل_ستاتيكميثود": "pytkdocs.loader.ObjectNode.is_staticmethod",
    "بيتكدوكس_لودير_وبجيكت_نود_هل_فونكتيون": "pytkdocs.loader.ObjectNode.is_function",
    "بيتكدوكس_لودير_وبجيكت_نود_هل_كلاس": "pytkdocs.loader.ObjectNode.is_class",
    "بيتكدوكس_لودير_وبجيكت_نود_هل_كلاسميثود": "pytkdocs.loader.ObjectNode.is_classmethod",
    "بيتكدوكس_لودير_وبجيكت_نود_هل_كوراوتين_فونكتيون": "pytkdocs.loader.ObjectNode.is_coroutine_function",
    "بيتكدوكس_لودير_وبجيكت_نود_هل_مخزّن_بروبيرتي": "pytkdocs.loader.ObjectNode.is_cached_property",
    "بيتكدوكس_لودير_وبجيكت_نود_هل_مودول": "pytkdocs.loader.ObjectNode.is_module",
    "بيتكدوكس_لودير_وبجيكت_نود_هل_ميثود": "pytkdocs.loader.ObjectNode.is_method",
    "بيتكدوكس_لودير_وبجيكت_نود_هل_ميثود_ديسكريبتور": "pytkdocs.loader.ObjectNode.is_method_descriptor",
    "بيتكدوكس_وبجيكتس_اتريبوت": "pytkdocs.objects.Attribute",
    "بيتكدوكس_وبجيكتس_ساورك": "pytkdocs.objects.Source",
    "بيتكدوكس_وبجيكتس_فونكتيون": "pytkdocs.objects.Function",
    "بيتكدوكس_وبجيكتس_كلاس": "pytkdocs.objects.Class",
    "بيتكدوكس_وبجيكتس_مودول": "pytkdocs.objects.Module",
    "بيتكدوكس_وبجيكتس_ميثود": "pytkdocs.objects.Method",
    "بيتكدوكس_وبجيكتس_وبجيكت": "pytkdocs.objects.Object",
    "بيتكدوكس_وبجيكتس_وبجيكت_أضف_تشيلد": "pytkdocs.objects.Object.add_child",
    "بيتكدوكس_وبجيكتس_وبجيكت_أضف_تشيلدرين": "pytkdocs.objects.Object.add_children",
    "بيتكدوكس_وبجيكتس_وبجيكت_بارس_دوكسترينج": "pytkdocs.objects.Object.parse_docstring",
    "بيتكدوكس_وبجيكتس_وبجيكت_بارس_كل_دوكسترينجس": "pytkdocs.objects.Object.parse_all_docstrings",
    "بيتكدوكس_وبجيكتس_وبجيكت_يملك_كونتينتس": "pytkdocs.objects.Object.has_contents",
}

PYTKDOCS_CONSTS = {
    "بيتكدوكس_كلي_TYPE_تشيكينج": "pytkdocs.cli.TYPE_CHECKING",
}

IMPORT_MODULES = ['pytkdocs', 'pytkdocs.cli', 'pytkdocs.debug', 'pytkdocs.loader', 'pytkdocs.objects', 'pytkdocs.parsers.attributes', 'pytkdocs.parsers.docstrings.base', 'pytkdocs.parsers.docstrings.google', 'pytkdocs.parsers.docstrings.markdown', 'pytkdocs.parsers.docstrings.restructured_text', 'pytkdocs.serializer']
IMPORT_CHECK = r"(?<![\w.])(?:pytkdocs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTKDOCS_HELP = [
    "# pytkdocs - مكتبة pytkdocs للغة APL",
]

_PYTKDOCS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytkdocs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTKDOCS_CONSTS:
        return PYTKDOCS_CONSTS[word]
    if word in PYTKDOCS_FUNCS:
        return PYTKDOCS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTKDOCS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTKDOCS_TOKEN.sub(_pytkdocs_replace, text)
