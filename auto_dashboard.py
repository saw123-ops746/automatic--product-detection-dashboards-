import pandas as pd
from openpyxl import Workbook
from openpyxl.chart import PieChart, BarChart, Reference
from openpyxl.styles import Font
import os

# -------- LOAD DATASET --------
df = pd.read_csv("factory_data.csv")

# -------- AUTO COUNT --------
product_counts = df["Product"].value_counts()
status_counts = df["Status"].value_counts()

wb = Workbook()
ws = wb.active
ws.title = "Factory Dashboard"

# -------- TITLE --------
ws["A1"] = "SMART FACTORY AUTO DASHBOARD"
ws["A1"].font = Font(size=16, bold=True)

# -------- WRITE PRODUCT DATA --------
ws["A3"] = "Product"
ws["B3"] = "Count"

row = 4
for product, count in product_counts.items():
    ws[f"A{row}"] = product
    ws[f"B{row}"] = count
    row += 1

# -------- BAR CHART (Product Wise) --------
bar = BarChart()
bar.title = "Product Distribution"
data = Reference(ws, min_col=2, min_row=3, max_row=row-1)
cats = Reference(ws, min_col=1, min_row=4, max_row=row-1)

bar.add_data(data, titles_from_data=True)
bar.set_categories(cats)

ws.add_chart(bar, "D3")

# -------- WRITE STATUS DATA --------
status_start = row + 2
ws[f"A{status_start}"] = "Status"
ws[f"B{status_start}"] = "Count"

r = status_start + 1
for status, count in status_counts.items():
    ws[f"A{r}"] = status
    ws[f"B{r}"] = count
    r += 1

# -------- PIE CHART (Correct vs Incorrect) --------
pie = PieChart()
pie.title = "Quality Percentage"

data = Reference(ws, min_col=2, min_row=status_start, max_row=r-1)
cats = Reference(ws, min_col=1, min_row=status_start+1, max_row=r-1)

pie.add_data(data, titles_from_data=True)
pie.set_categories(cats)

ws.add_chart(pie, "D20")

# -------- SAVE --------
file_path = "Factory_Auto_Dashboard.xlsx"
wb.save(file_path)

print("Dynamic Dashboard Generated Successfully ✅")

# -------- AUTO OPEN --------
os.startfile(file_path)