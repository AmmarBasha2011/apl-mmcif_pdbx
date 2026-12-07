# مكتبة mmcif_pdbx للغة APL

مكتبة pdbx للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pdbx`.

## التثبيت

```
عمار مكتبة تحميل mmcif_pdbx
```

أو من داخل مشروعك:

```apl
استورد pdbx
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pdbx`، فلازم تكون متسطبة:

```
pip install mmcif-pdbx
```

## الكلمات اللي بتضيفها

**66 عنصراً عربياً** (الدوال: 62، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بدبكس_حمّل` | `pdbx.load` | دالة |
| `بدبكس_دومبس` | `pdbx.dumps` | دالة |
| `بدبكس_ريدير_بدبكس_ريدير` | `pdbx.reader.PdbxReader` | دالة |
| `بدبكس_ريدير_بدبكس_ريدير_اقرأ` | `pdbx.reader.PdbxReader.read` | دالة |
| `بدبكس_فرّغ` | `pdbx.dump` | دالة |
| `بدبكس_كونتينيرس_بيانات_كاتيجوري` | `pdbx.containers.DataCategory` | دالة |
| `بدبكس_كونتينيرس_بيانات_كاتيجوري_أساس` | `pdbx.containers.DataCategoryBase` | دالة |
| `بدبكس_كونتينيرس_بيانات_كاتيجوري_أساس_جلب` | `pdbx.containers.DataCategoryBase.get` | دالة |
| `بدبكس_كونتينيرس_بيانات_كاتيجوري_أساس_ضبط_اتريبوت_اسم_قائمة` | `pdbx.containers.DataCategoryBase.set_attribute_name_list` | دالة |
| `بدبكس_كونتينيرس_بيانات_كاتيجوري_أساس_ضبط_اسم` | `pdbx.containers.DataCategoryBase.set_name` | دالة |
| `بدبكس_كونتينيرس_بيانات_كاتيجوري_أساس_ضبط_رو_قائمة` | `pdbx.containers.DataCategoryBase.set_row_list` | دالة |
| `بدبكس_كونتينيرس_بيانات_كاتيجوري_ألحق` | `pdbx.containers.DataCategory.append` | دالة |
| `بدبكس_كونتينيرس_بيانات_كاتيجوري_ألحق_اتريبوت` | `pdbx.containers.DataCategory.append_attribute` | دالة |
| `بدبكس_كونتينيرس_بيانات_كاتيجوري_ألحق_اتريبوت_مدّد_روس` | `pdbx.containers.DataCategory.append_attribute_extend_rows` | دالة |
| `بدبكس_كونتينيرس_بيانات_كاتيجوري_احذف_رو` | `pdbx.containers.DataCategory.remove_row` | دالة |
| `بدبكس_كونتينيرس_بيانات_كاتيجوري_برينت_يت` | `pdbx.containers.DataCategory.print_it` | دالة |
| `بدبكس_كونتينيرس_بيانات_كاتيجوري_جلب_أقصى_اتريبوت_قائمة_طول` | `pdbx.containers.DataCategory.get_max_attribute_list_length` | دالة |
| `بدبكس_كونتينيرس_بيانات_كاتيجوري_جلب_اتريبوت_فهرس` | `pdbx.containers.DataCategory.get_attribute_index` | دالة |
| `بدبكس_كونتينيرس_بيانات_كاتيجوري_جلب_رو` | `pdbx.containers.DataCategory.get_row` | دالة |
| `بدبكس_كونتينيرس_بيانات_كاتيجوري_جلب_فورمات_نوع_قائمة` | `pdbx.containers.DataCategory.get_format_type_list` | دالة |
| `بدبكس_كونتينيرس_بيانات_كاتيجوري_جلب_فول_رو` | `pdbx.containers.DataCategory.get_full_row` | دالة |
| `بدبكس_كونتينيرس_بيانات_كاتيجوري_جلب_قيمة` | `pdbx.containers.DataCategory.get_value` | دالة |
| `بدبكس_كونتينيرس_بيانات_كاتيجوري_جلب_قيمة_فورماتيد` | `pdbx.containers.DataCategory.get_value_formatted` | دالة |
| `بدبكس_كونتينيرس_بيانات_كاتيجوري_جلب_قيمة_فورماتيد_حسب_فهرس` | `pdbx.containers.DataCategory.get_value_formatted_by_index` | دالة |
| `بدبكس_كونتينيرس_بيانات_كاتيجوري_ريبلاك_سوبسترينج` | `pdbx.containers.DataCategory.replace_substring` | دالة |
| `بدبكس_كونتينيرس_بيانات_كاتيجوري_ريبلاك_قيمة` | `pdbx.containers.DataCategory.replace_value` | دالة |
| `بدبكس_كونتينيرس_بيانات_كاتيجوري_رينام_اتريبوت` | `pdbx.containers.DataCategory.rename_attribute` | دالة |
| `بدبكس_كونتينيرس_بيانات_كاتيجوري_ضبط_قيمة` | `pdbx.containers.DataCategory.set_value` | دالة |
| `بدبكس_كونتينيرس_بيانات_كاتيجوري_فرّغ_يت` | `pdbx.containers.DataCategory.dump_it` | دالة |
| `بدبكس_كونتينيرس_بيانات_كاتيجوري_يملك_اتريبوت` | `pdbx.containers.DataCategory.has_attribute` | دالة |
| `بدبكس_كونتينيرس_بيانات_كاتيجوري_ينفوك_اتريبوت_ميثود` | `pdbx.containers.DataCategory.invoke_attribute_method` | دالة |
| `بدبكس_كونتينيرس_بيانات_كاتيجوري_ينفوك_كاتيجوري_ميثود` | `pdbx.containers.DataCategory.invoke_category_method` | دالة |
| `بدبكس_كونتينيرس_بيانات_كونتينير` | `pdbx.containers.DataContainer` | دالة |
| `بدبكس_كونتينيرس_بيانات_كونتينير_جلب_جلوبال` | `pdbx.containers.DataContainer.get_global` | دالة |
| `بدبكس_كونتينيرس_بيانات_كونتينير_ضبط_جلوبال` | `pdbx.containers.DataContainer.set_global` | دالة |
| `بدبكس_كونتينيرس_بيانات_كونتينير_ينفوك_بيانات_بلوك_ميثود` | `pdbx.containers.DataContainer.invoke_data_block_method` | دالة |
| `بدبكس_كونتينيرس_ديفينيتيون_كونتينير` | `pdbx.containers.DefinitionContainer` | دالة |
| `بدبكس_كونتينيرس_ديفينيتيون_كونتينير_برينت_يت` | `pdbx.containers.DefinitionContainer.print_it` | دالة |
| `بدبكس_كونتينيرس_ديفينيتيون_كونتينير_هل_اتريبوت` | `pdbx.containers.DefinitionContainer.is_attribute` | دالة |
| `بدبكس_كونتينيرس_ديفينيتيون_كونتينير_هل_كاتيجوري` | `pdbx.containers.DefinitionContainer.is_category` | دالة |
| `بدبكس_كونتينيرس_سيف_اسم` | `pdbx.containers.CifName` | دالة |
| `بدبكس_كونتينيرس_سيف_اسم_اتريبوت_جزء` | `pdbx.containers.CifName.attribute_part` | دالة |
| `بدبكس_كونتينيرس_سيف_اسم_كاتيجوري_جزء` | `pdbx.containers.CifName.category_part` | دالة |
| `بدبكس_كونتينيرس_كونتينير_أساس` | `pdbx.containers.ContainerBase` | دالة |
| `بدبكس_كونتينيرس_كونتينير_أساس_ألحق` | `pdbx.containers.ContainerBase.append` | دالة |
| `بدبكس_كونتينيرس_كونتينير_أساس_احذف` | `pdbx.containers.ContainerBase.remove` | دالة |
| `بدبكس_كونتينيرس_كونتينير_أساس_برينت_يت` | `pdbx.containers.ContainerBase.print_it` | دالة |
| `بدبكس_كونتينيرس_كونتينير_أساس_جلب_نوع` | `pdbx.containers.ContainerBase.get_type` | دالة |
| `بدبكس_كونتينيرس_كونتينير_أساس_جلب_وبجيكت` | `pdbx.containers.ContainerBase.get_object` | دالة |
| `بدبكس_كونتينيرس_كونتينير_أساس_جلب_وبجيكت_اسم_قائمة` | `pdbx.containers.ContainerBase.get_object_name_list` | دالة |
| `بدبكس_كونتينيرس_كونتينير_أساس_ريبلاك` | `pdbx.containers.ContainerBase.replace` | دالة |
| `بدبكس_كونتينيرس_كونتينير_أساس_رينام` | `pdbx.containers.ContainerBase.rename` | دالة |
| `بدبكس_كونتينيرس_كونتينير_أساس_ضبط_اسم` | `pdbx.containers.ContainerBase.set_name` | دالة |
| `بدبكس_كونتينيرس_كونتينير_أساس_ضبط_نوع` | `pdbx.containers.ContainerBase.set_type` | دالة |
| `بدبكس_كونتينيرس_كونتينير_أساس_يكسيستس` | `pdbx.containers.ContainerBase.exists` | دالة |
| `بدبكس_لودس` | `pdbx.loads` | دالة |
| `بدبكس_وريتير_بدبكس_وريتير` | `pdbx.writer.PdbxWriter` | دالة |
| `بدبكس_وريتير_بدبكس_وريتير_اكتب` | `pdbx.writer.PdbxWriter.write` | دالة |
| `بدبكس_وريتير_بدبكس_وريتير_اكتب_كونتينير` | `pdbx.writer.PdbxWriter.write_container` | دالة |
| `بدبكس_وريتير_بدبكس_وريتير_ضبط_رو_قسّم` | `pdbx.writer.PdbxWriter.set_row_partition` | دالة |
| `بدبكس_يرورس_بدبكس_خطأ` | `pdbx.errors.PdbxError` | دالة |
| `بدبكس_يرورس_بدبكس_سينتاكس_خطأ` | `pdbx.errors.PdbxSyntaxError` | دالة |
| `بدبكس_وريتير_DO_ديفينيتيون_يندينت` | `pdbx.writer.DO_DEFINITION_INDENT` | ثابت |
| `بدبكس_وريتير_سباسينج` | `pdbx.writer.SPACING` | ثابت |
| `بدبكس_وريتير_ماكسيموم_LINE_طول` | `pdbx.writer.MAXIMUM_LINE_LENGTH` | ثابت |
| `بدبكس_وريتير_يندينت_ديفينيتيون` | `pdbx.writer.INDENT_DEFINITION` | ثابت |
