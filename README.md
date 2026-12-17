# مكتبة poi للغة APL

مكتبة poi للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `poi`.

## التثبيت

```
عمار مكتبة تحميل poi
```

أو من داخل مشروعك:

```apl
استورد poi
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `poi`، فلازم تكون متسطبة:

```
pip install poi
```

## الكلمات اللي بتضيفها

**60 عنصراً عربياً** (الدوال: 59، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بوي_بوك_بوك` | `poi.book.Book` | دالة |
| `بوي_بوك_بوك_أضف_شيت` | `poi.book.Book.add_sheet` | دالة |
| `بوي_بوك_بوك_اكتب` | `poi.book.Book.write` | دالة |
| `بوي_بوك_بوك_اكتب_إلى_بايتات_يو` | `poi.book.Book.write_to_bytes_io` | دالة |
| `بوي_شيت_شيت` | `poi.sheet.Sheet` | دالة |
| `بوي_شيت_شيت_إلى_بايتات_يو` | `poi.sheet.Sheet.to_bytes_io` | دالة |
| `بوي_شيت_شيت_اتاتش_إلى_يكسيست_وركشيت` | `poi.sheet.Sheet.attach_to_exist_worksheet` | دالة |
| `بوي_شيت_شيت_اكتب` | `poi.sheet.Sheet.write` | دالة |
| `بوي_شيت_شيت_اكتب_إلى_بايتات_يو` | `poi.sheet.Sheet.write_to_bytes_io` | دالة |
| `بوي_شيت_شيت_اكتب_إلى_وركشيت` | `poi.sheet.Sheet.write_to_worksheet` | دالة |
| `بوي_شيت_شيت_برينت` | `poi.sheet.Sheet.print` | دالة |
| `بوي_فيسيتورس_برينتير_برينت_فيسيتور` | `poi.visitors.printer.print_visitor` | دالة |
| `بوي_فيسيتورس_وريتير_استدعاء_حسب_سيج` | `poi.visitors.writer.call_by_sig` | دالة |
| `بوي_فيسيتورس_وريتير_جلب_نص_ويدث` | `poi.visitors.writer.get_string_width` | دالة |
| `بوي_فيسيتورس_وريتير_فورمات_فروم_ستيل` | `poi.visitors.writer.format_from_style` | دالة |
| `بوي_فيسيتورس_وريتير_فورمات_يكسيل_تاريخ` | `poi.visitors.writer.format_excel_date` | دالة |
| `بوي_فيسيتورس_وريتير_فورمات_يكسيل_رقم` | `poi.visitors.writer.format_excel_number` | دالة |
| `بوي_فيسيتورس_وريتير_وريتير_فيسيتور` | `poi.visitors.writer.writer_visitor` | دالة |
| `بوي_نوديس_بريميتيف_بوكس` | `poi.nodes.PrimitiveBox` | دالة |
| `بوي_نوديس_بوكس` | `poi.nodes.Box` | دالة |
| `بوي_نوديس_بوكس_أضف_تشيلد_سبان` | `poi.nodes.Box.add_child_span` | دالة |
| `بوي_نوديس_بوكس_اسيرت_تشيلدرين_باوند` | `poi.nodes.Box.assert_children_bound` | دالة |
| `بوي_نوديس_بوكس_اكسيبت` | `poi.nodes.Box.accept` | دالة |
| `بوي_نوديس_بوكس_كالكولات_رو_سبان` | `poi.nodes.Box.calculate_row_span` | دالة |
| `بوي_نوديس_بوكس_كالكولات_كولومن_سبان` | `poi.nodes.Box.calculate_column_span` | دالة |
| `بوي_نوديس_بوكس_لياوت_تشيلد_يليمينت` | `poi.nodes.Box.layout_child_element` | دالة |
| `بوي_نوديس_بوكس_ينستانك` | `poi.nodes.BoxInstance` | دالة |
| `بوي_نوديس_تابل` | `poi.nodes.Table` | دالة |
| `بوي_نوديس_تابل_ستيل` | `poi.nodes.TableStyle` | دالة |
| `بوي_نوديس_رو` | `poi.nodes.Row` | دالة |
| `بوي_نوديس_رو_أضف_تشيلد_سبان` | `poi.nodes.Row.add_child_span` | دالة |
| `بوي_نوديس_رو_لياوت_تشيلد_يليمينت` | `poi.nodes.Row.layout_child_element` | دالة |
| `بوي_نوديس_رو_هيغت_رد_نداء` | `poi.nodes.RowHeightCallback` | دالة |
| `بوي_نوديس_ستيل_شرط` | `poi.nodes.StyleCondition` | دالة |
| `بوي_نوديس_سيل` | `poi.nodes.Cell` | دالة |
| `بوي_نوديس_سيل_ستيل` | `poi.nodes.CellStyle` | دالة |
| `بوي_نوديس_كول` | `poi.nodes.Col` | دالة |
| `بوي_نوديس_كول_أضف_تشيلد_سبان` | `poi.nodes.Col.add_child_span` | دالة |
| `بوي_نوديس_كول_لياوت_تشيلد_يليمينت` | `poi.nodes.Col.layout_child_element` | دالة |
| `بوي_نوديس_كولومن` | `poi.nodes.Column` | دالة |
| `بوي_نوديس_كولومن_قاموس` | `poi.nodes.ColumnDict` | دالة |
| `بوي_نوديس_كومينت_خيارات` | `poi.nodes.CommentOptions` | دالة |
| `بوي_نوديس_يماج` | `poi.nodes.Image` | دالة |
| `بوي_نوديس_يماج_خيارات` | `poi.nodes.ImageOptions` | دالة |
| `بوي_وتيلس_جلب_وبج_اتر` | `poi.utils.get_obj_attr` | دالة |
| `بوي_وريتير_بايتات_IO_ورك_بوك` | `poi.writer.BytesIOWorkBook` | دالة |
| `بوي_وريتير_بايتات_IO_ورك_بوك_أضف_فورمات` | `poi.writer.BytesIOWorkBook.add_format` | دالة |
| `بوي_وريتير_بايتات_IO_ورك_بوك_أضف_وركشيت` | `poi.writer.BytesIOWorkBook.add_worksheet` | دالة |
| `بوي_وريتير_بايتات_IO_ورك_بوك_أغلق` | `poi.writer.BytesIOWorkBook.close` | دالة |
| `بوي_وريتير_بايتات_IO_ورك_بوك_اقرأ` | `poi.writer.BytesIOWorkBook.read` | دالة |
| `بوي_وريتير_بايتات_IO_ورك_بوك_وركشيتس` | `poi.writer.BytesIOWorkBook.worksheets` | دالة |
| `بوي_وريتير_ورك_بوك` | `poi.writer.WorkBook` | دالة |
| `بوي_وريتير_ورك_بوك_أضف_فورمات` | `poi.writer.WorkBook.add_format` | دالة |
| `بوي_وريتير_ورك_بوك_أضف_وركشيت` | `poi.writer.WorkBook.add_worksheet` | دالة |
| `بوي_وريتير_ورك_بوك_وركشيتس` | `poi.writer.WorkBook.worksheets` | دالة |
| `بوي_وريتير_وريتير` | `poi.writer.Writer` | دالة |
| `بوي_وريتير_وريتير_أدرج_يماج` | `poi.writer.Writer.insert_image` | دالة |
| `بوي_وريتير_وريتير_اكتب` | `poi.writer.Writer.write` | دالة |
| `بوي_وريتير_وريتير_ميرج_مدى` | `poi.writer.Writer.merge_range` | دالة |
| `بوي_وريتير_MAX_SAFE_ينتيجير` | `poi.writer.MAX_SAFE_INTEGER` | ثابت |
