"""生成 promotion_template.xlsx 模板文件"""
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

wb = openpyxl.Workbook()

header_font = Font(bold=True, color='FFFFFF', size=11)
header_fill = PatternFill(start_color='4472C4', end_color='4472C4', fill_type='solid')
thin_border = Border(
    left=Side(style='thin'), right=Side(style='thin'),
    top=Side(style='thin'), bottom=Side(style='thin'),
)

# ── Sheet 1: 推广表 ──
ws1 = wb.active
ws1.title = '推广表'
headers1 = ['ASIN', '开始时间', '结束时间', 'Deal price']
ws1.append(headers1)
for col_idx, h in enumerate(headers1, 1):
    cell = ws1.cell(row=1, column=col_idx)
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = Alignment(horizontal='center')
    cell.border = thin_border

examples1 = [
    ['B0DJ71KZXF', '2026-01-01', '2026-03-31', 139.99],
    ['B07N8N6C85', '2026-02-01', '2026-02-28', 89.99],
    ['B0CHB7TNWH', '2026-03-15', '2026-04-15', 49.99],
]
for row_data in examples1:
    ws1.append(row_data)
for row in ws1.iter_rows(min_row=2, max_row=ws1.max_row, max_col=len(headers1)):
    for cell in row:
        cell.border = thin_border

ws1.column_dimensions['A'].width = 18
ws1.column_dimensions['B'].width = 14
ws1.column_dimensions['C'].width = 14
ws1.column_dimensions['D'].width = 14

# ── Sheet 2: 基础信息表 ──
ws2 = wb.create_sheet('基础信息表')
headers2 = ['ASIN', '产品简称', 'MSRP', 'MAP']
ws2.append(headers2)
for col_idx, h in enumerate(headers2, 1):
    cell = ws2.cell(row=1, column=col_idx)
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = Alignment(horizontal='center')
    cell.border = thin_border

examples2 = [
    ['B0DJ71KZXF', 'DE 空气炸锅', 179.99, 149.99],
    ['B07N8N6C85', 'DE 咖啡机', 99.99, 89.99],
    ['B0CHB7TNWH', 'DE 蓝牙耳机', 59.99, 49.99],
]
for row_data in examples2:
    ws2.append(row_data)
for row in ws2.iter_rows(min_row=2, max_row=ws2.max_row, max_col=len(headers2)):
    for cell in row:
        cell.border = thin_border

ws2.column_dimensions['A'].width = 18
ws2.column_dimensions['B'].width = 18
ws2.column_dimensions['C'].width = 12
ws2.column_dimensions['D'].width = 12

output_path = __file__.replace('generate_template.py', 'promotion_template.xlsx')
wb.save(output_path)
print(f'OK: 模板已生成 -> {output_path}')
