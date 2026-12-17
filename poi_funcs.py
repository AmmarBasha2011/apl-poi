"""مولّد تلقائياً — مكتبة poi لـ APL.

مكتبة poi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية poi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

POI_FUNCS = {
    "بوي_بوك_بوك": "poi.book.Book",
    "بوي_بوك_بوك_أضف_شيت": "poi.book.Book.add_sheet",
    "بوي_بوك_بوك_اكتب": "poi.book.Book.write",
    "بوي_بوك_بوك_اكتب_إلى_بايتات_يو": "poi.book.Book.write_to_bytes_io",
    "بوي_شيت_شيت": "poi.sheet.Sheet",
    "بوي_شيت_شيت_إلى_بايتات_يو": "poi.sheet.Sheet.to_bytes_io",
    "بوي_شيت_شيت_اتاتش_إلى_يكسيست_وركشيت": "poi.sheet.Sheet.attach_to_exist_worksheet",
    "بوي_شيت_شيت_اكتب": "poi.sheet.Sheet.write",
    "بوي_شيت_شيت_اكتب_إلى_بايتات_يو": "poi.sheet.Sheet.write_to_bytes_io",
    "بوي_شيت_شيت_اكتب_إلى_وركشيت": "poi.sheet.Sheet.write_to_worksheet",
    "بوي_شيت_شيت_برينت": "poi.sheet.Sheet.print",
    "بوي_فيسيتورس_برينتير_برينت_فيسيتور": "poi.visitors.printer.print_visitor",
    "بوي_فيسيتورس_وريتير_استدعاء_حسب_سيج": "poi.visitors.writer.call_by_sig",
    "بوي_فيسيتورس_وريتير_جلب_نص_ويدث": "poi.visitors.writer.get_string_width",
    "بوي_فيسيتورس_وريتير_فورمات_فروم_ستيل": "poi.visitors.writer.format_from_style",
    "بوي_فيسيتورس_وريتير_فورمات_يكسيل_تاريخ": "poi.visitors.writer.format_excel_date",
    "بوي_فيسيتورس_وريتير_فورمات_يكسيل_رقم": "poi.visitors.writer.format_excel_number",
    "بوي_فيسيتورس_وريتير_وريتير_فيسيتور": "poi.visitors.writer.writer_visitor",
    "بوي_نوديس_بريميتيف_بوكس": "poi.nodes.PrimitiveBox",
    "بوي_نوديس_بوكس": "poi.nodes.Box",
    "بوي_نوديس_بوكس_أضف_تشيلد_سبان": "poi.nodes.Box.add_child_span",
    "بوي_نوديس_بوكس_اسيرت_تشيلدرين_باوند": "poi.nodes.Box.assert_children_bound",
    "بوي_نوديس_بوكس_اكسيبت": "poi.nodes.Box.accept",
    "بوي_نوديس_بوكس_كالكولات_رو_سبان": "poi.nodes.Box.calculate_row_span",
    "بوي_نوديس_بوكس_كالكولات_كولومن_سبان": "poi.nodes.Box.calculate_column_span",
    "بوي_نوديس_بوكس_لياوت_تشيلد_يليمينت": "poi.nodes.Box.layout_child_element",
    "بوي_نوديس_بوكس_ينستانك": "poi.nodes.BoxInstance",
    "بوي_نوديس_تابل": "poi.nodes.Table",
    "بوي_نوديس_تابل_ستيل": "poi.nodes.TableStyle",
    "بوي_نوديس_رو": "poi.nodes.Row",
    "بوي_نوديس_رو_أضف_تشيلد_سبان": "poi.nodes.Row.add_child_span",
    "بوي_نوديس_رو_لياوت_تشيلد_يليمينت": "poi.nodes.Row.layout_child_element",
    "بوي_نوديس_رو_هيغت_رد_نداء": "poi.nodes.RowHeightCallback",
    "بوي_نوديس_ستيل_شرط": "poi.nodes.StyleCondition",
    "بوي_نوديس_سيل": "poi.nodes.Cell",
    "بوي_نوديس_سيل_ستيل": "poi.nodes.CellStyle",
    "بوي_نوديس_كول": "poi.nodes.Col",
    "بوي_نوديس_كول_أضف_تشيلد_سبان": "poi.nodes.Col.add_child_span",
    "بوي_نوديس_كول_لياوت_تشيلد_يليمينت": "poi.nodes.Col.layout_child_element",
    "بوي_نوديس_كولومن": "poi.nodes.Column",
    "بوي_نوديس_كولومن_قاموس": "poi.nodes.ColumnDict",
    "بوي_نوديس_كومينت_خيارات": "poi.nodes.CommentOptions",
    "بوي_نوديس_يماج": "poi.nodes.Image",
    "بوي_نوديس_يماج_خيارات": "poi.nodes.ImageOptions",
    "بوي_وتيلس_جلب_وبج_اتر": "poi.utils.get_obj_attr",
    "بوي_وريتير_بايتات_IO_ورك_بوك": "poi.writer.BytesIOWorkBook",
    "بوي_وريتير_بايتات_IO_ورك_بوك_أضف_فورمات": "poi.writer.BytesIOWorkBook.add_format",
    "بوي_وريتير_بايتات_IO_ورك_بوك_أضف_وركشيت": "poi.writer.BytesIOWorkBook.add_worksheet",
    "بوي_وريتير_بايتات_IO_ورك_بوك_أغلق": "poi.writer.BytesIOWorkBook.close",
    "بوي_وريتير_بايتات_IO_ورك_بوك_اقرأ": "poi.writer.BytesIOWorkBook.read",
    "بوي_وريتير_بايتات_IO_ورك_بوك_وركشيتس": "poi.writer.BytesIOWorkBook.worksheets",
    "بوي_وريتير_ورك_بوك": "poi.writer.WorkBook",
    "بوي_وريتير_ورك_بوك_أضف_فورمات": "poi.writer.WorkBook.add_format",
    "بوي_وريتير_ورك_بوك_أضف_وركشيت": "poi.writer.WorkBook.add_worksheet",
    "بوي_وريتير_ورك_بوك_وركشيتس": "poi.writer.WorkBook.worksheets",
    "بوي_وريتير_وريتير": "poi.writer.Writer",
    "بوي_وريتير_وريتير_أدرج_يماج": "poi.writer.Writer.insert_image",
    "بوي_وريتير_وريتير_اكتب": "poi.writer.Writer.write",
    "بوي_وريتير_وريتير_ميرج_مدى": "poi.writer.Writer.merge_range",
}

POI_CONSTS = {
    "بوي_وريتير_MAX_SAFE_ينتيجير": "poi.writer.MAX_SAFE_INTEGER",
}

IMPORT_MODULES = ['poi', 'poi.book', 'poi.nodes', 'poi.sheet', 'poi.utils', 'poi.visitors.printer', 'poi.visitors.writer', 'poi.writer']
IMPORT_CHECK = r"(?<![\w.])(?:poi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

POI_HELP = [
    "# poi - مكتبة poi للغة APL",
]

_POI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _poi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in POI_CONSTS:
        return POI_CONSTS[word]
    if word in POI_FUNCS:
        return POI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def POI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _POI_TOKEN.sub(_poi_replace, text)
