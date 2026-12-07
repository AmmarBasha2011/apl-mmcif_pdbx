"""مولّد تلقائياً — مكتبة mmcif_pdbx لـ APL.

مكتبة pdbx للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pdbx، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MMCIF_PDBX_FUNCS = {
    "بدبكس_حمّل": "pdbx.load",
    "بدبكس_دومبس": "pdbx.dumps",
    "بدبكس_ريدير_بدبكس_ريدير": "pdbx.reader.PdbxReader",
    "بدبكس_ريدير_بدبكس_ريدير_اقرأ": "pdbx.reader.PdbxReader.read",
    "بدبكس_فرّغ": "pdbx.dump",
    "بدبكس_كونتينيرس_بيانات_كاتيجوري": "pdbx.containers.DataCategory",
    "بدبكس_كونتينيرس_بيانات_كاتيجوري_أساس": "pdbx.containers.DataCategoryBase",
    "بدبكس_كونتينيرس_بيانات_كاتيجوري_أساس_جلب": "pdbx.containers.DataCategoryBase.get",
    "بدبكس_كونتينيرس_بيانات_كاتيجوري_أساس_ضبط_اتريبوت_اسم_قائمة": "pdbx.containers.DataCategoryBase.set_attribute_name_list",
    "بدبكس_كونتينيرس_بيانات_كاتيجوري_أساس_ضبط_اسم": "pdbx.containers.DataCategoryBase.set_name",
    "بدبكس_كونتينيرس_بيانات_كاتيجوري_أساس_ضبط_رو_قائمة": "pdbx.containers.DataCategoryBase.set_row_list",
    "بدبكس_كونتينيرس_بيانات_كاتيجوري_ألحق": "pdbx.containers.DataCategory.append",
    "بدبكس_كونتينيرس_بيانات_كاتيجوري_ألحق_اتريبوت": "pdbx.containers.DataCategory.append_attribute",
    "بدبكس_كونتينيرس_بيانات_كاتيجوري_ألحق_اتريبوت_مدّد_روس": "pdbx.containers.DataCategory.append_attribute_extend_rows",
    "بدبكس_كونتينيرس_بيانات_كاتيجوري_احذف_رو": "pdbx.containers.DataCategory.remove_row",
    "بدبكس_كونتينيرس_بيانات_كاتيجوري_برينت_يت": "pdbx.containers.DataCategory.print_it",
    "بدبكس_كونتينيرس_بيانات_كاتيجوري_جلب_أقصى_اتريبوت_قائمة_طول": "pdbx.containers.DataCategory.get_max_attribute_list_length",
    "بدبكس_كونتينيرس_بيانات_كاتيجوري_جلب_اتريبوت_فهرس": "pdbx.containers.DataCategory.get_attribute_index",
    "بدبكس_كونتينيرس_بيانات_كاتيجوري_جلب_رو": "pdbx.containers.DataCategory.get_row",
    "بدبكس_كونتينيرس_بيانات_كاتيجوري_جلب_فورمات_نوع_قائمة": "pdbx.containers.DataCategory.get_format_type_list",
    "بدبكس_كونتينيرس_بيانات_كاتيجوري_جلب_فول_رو": "pdbx.containers.DataCategory.get_full_row",
    "بدبكس_كونتينيرس_بيانات_كاتيجوري_جلب_قيمة": "pdbx.containers.DataCategory.get_value",
    "بدبكس_كونتينيرس_بيانات_كاتيجوري_جلب_قيمة_فورماتيد": "pdbx.containers.DataCategory.get_value_formatted",
    "بدبكس_كونتينيرس_بيانات_كاتيجوري_جلب_قيمة_فورماتيد_حسب_فهرس": "pdbx.containers.DataCategory.get_value_formatted_by_index",
    "بدبكس_كونتينيرس_بيانات_كاتيجوري_ريبلاك_سوبسترينج": "pdbx.containers.DataCategory.replace_substring",
    "بدبكس_كونتينيرس_بيانات_كاتيجوري_ريبلاك_قيمة": "pdbx.containers.DataCategory.replace_value",
    "بدبكس_كونتينيرس_بيانات_كاتيجوري_رينام_اتريبوت": "pdbx.containers.DataCategory.rename_attribute",
    "بدبكس_كونتينيرس_بيانات_كاتيجوري_ضبط_قيمة": "pdbx.containers.DataCategory.set_value",
    "بدبكس_كونتينيرس_بيانات_كاتيجوري_فرّغ_يت": "pdbx.containers.DataCategory.dump_it",
    "بدبكس_كونتينيرس_بيانات_كاتيجوري_يملك_اتريبوت": "pdbx.containers.DataCategory.has_attribute",
    "بدبكس_كونتينيرس_بيانات_كاتيجوري_ينفوك_اتريبوت_ميثود": "pdbx.containers.DataCategory.invoke_attribute_method",
    "بدبكس_كونتينيرس_بيانات_كاتيجوري_ينفوك_كاتيجوري_ميثود": "pdbx.containers.DataCategory.invoke_category_method",
    "بدبكس_كونتينيرس_بيانات_كونتينير": "pdbx.containers.DataContainer",
    "بدبكس_كونتينيرس_بيانات_كونتينير_جلب_جلوبال": "pdbx.containers.DataContainer.get_global",
    "بدبكس_كونتينيرس_بيانات_كونتينير_ضبط_جلوبال": "pdbx.containers.DataContainer.set_global",
    "بدبكس_كونتينيرس_بيانات_كونتينير_ينفوك_بيانات_بلوك_ميثود": "pdbx.containers.DataContainer.invoke_data_block_method",
    "بدبكس_كونتينيرس_ديفينيتيون_كونتينير": "pdbx.containers.DefinitionContainer",
    "بدبكس_كونتينيرس_ديفينيتيون_كونتينير_برينت_يت": "pdbx.containers.DefinitionContainer.print_it",
    "بدبكس_كونتينيرس_ديفينيتيون_كونتينير_هل_اتريبوت": "pdbx.containers.DefinitionContainer.is_attribute",
    "بدبكس_كونتينيرس_ديفينيتيون_كونتينير_هل_كاتيجوري": "pdbx.containers.DefinitionContainer.is_category",
    "بدبكس_كونتينيرس_سيف_اسم": "pdbx.containers.CifName",
    "بدبكس_كونتينيرس_سيف_اسم_اتريبوت_جزء": "pdbx.containers.CifName.attribute_part",
    "بدبكس_كونتينيرس_سيف_اسم_كاتيجوري_جزء": "pdbx.containers.CifName.category_part",
    "بدبكس_كونتينيرس_كونتينير_أساس": "pdbx.containers.ContainerBase",
    "بدبكس_كونتينيرس_كونتينير_أساس_ألحق": "pdbx.containers.ContainerBase.append",
    "بدبكس_كونتينيرس_كونتينير_أساس_احذف": "pdbx.containers.ContainerBase.remove",
    "بدبكس_كونتينيرس_كونتينير_أساس_برينت_يت": "pdbx.containers.ContainerBase.print_it",
    "بدبكس_كونتينيرس_كونتينير_أساس_جلب_نوع": "pdbx.containers.ContainerBase.get_type",
    "بدبكس_كونتينيرس_كونتينير_أساس_جلب_وبجيكت": "pdbx.containers.ContainerBase.get_object",
    "بدبكس_كونتينيرس_كونتينير_أساس_جلب_وبجيكت_اسم_قائمة": "pdbx.containers.ContainerBase.get_object_name_list",
    "بدبكس_كونتينيرس_كونتينير_أساس_ريبلاك": "pdbx.containers.ContainerBase.replace",
    "بدبكس_كونتينيرس_كونتينير_أساس_رينام": "pdbx.containers.ContainerBase.rename",
    "بدبكس_كونتينيرس_كونتينير_أساس_ضبط_اسم": "pdbx.containers.ContainerBase.set_name",
    "بدبكس_كونتينيرس_كونتينير_أساس_ضبط_نوع": "pdbx.containers.ContainerBase.set_type",
    "بدبكس_كونتينيرس_كونتينير_أساس_يكسيستس": "pdbx.containers.ContainerBase.exists",
    "بدبكس_لودس": "pdbx.loads",
    "بدبكس_وريتير_بدبكس_وريتير": "pdbx.writer.PdbxWriter",
    "بدبكس_وريتير_بدبكس_وريتير_اكتب": "pdbx.writer.PdbxWriter.write",
    "بدبكس_وريتير_بدبكس_وريتير_اكتب_كونتينير": "pdbx.writer.PdbxWriter.write_container",
    "بدبكس_وريتير_بدبكس_وريتير_ضبط_رو_قسّم": "pdbx.writer.PdbxWriter.set_row_partition",
    "بدبكس_يرورس_بدبكس_خطأ": "pdbx.errors.PdbxError",
    "بدبكس_يرورس_بدبكس_سينتاكس_خطأ": "pdbx.errors.PdbxSyntaxError",
}

MMCIF_PDBX_CONSTS = {
    "بدبكس_وريتير_DO_ديفينيتيون_يندينت": "pdbx.writer.DO_DEFINITION_INDENT",
    "بدبكس_وريتير_سباسينج": "pdbx.writer.SPACING",
    "بدبكس_وريتير_ماكسيموم_LINE_طول": "pdbx.writer.MAXIMUM_LINE_LENGTH",
    "بدبكس_وريتير_يندينت_ديفينيتيون": "pdbx.writer.INDENT_DEFINITION",
}

IMPORT_MODULES = ['pdbx', 'pdbx.containers', 'pdbx.errors', 'pdbx.reader', 'pdbx.writer']
IMPORT_CHECK = r"(?<![\w.])(?:pdbx)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MMCIF_PDBX_HELP = [
    "# mmcif_pdbx - مكتبة pdbx للغة APL",
]

_MMCIF_PDBX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mmcif_pdbx_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MMCIF_PDBX_CONSTS:
        return MMCIF_PDBX_CONSTS[word]
    if word in MMCIF_PDBX_FUNCS:
        return MMCIF_PDBX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MMCIF_PDBX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MMCIF_PDBX_TOKEN.sub(_mmcif_pdbx_replace, text)
