"""Module 5 — Excel workbook (openpyxl).

Workbook binary hai, repo mein nahi jaati — ye script chalao,
bhopal_water.xlsx dobara ban jayegi. Guide: docs/excel-guide.md

Run: python3 src/build_excel.py
"""
import csv
import pathlib

from openpyxl import Workbook
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
OUT = ROOT / "bhopal_water.xlsx"

TEAL = "0E5A6D"
LIGHT = "E6F2F5"
AMBER = "F5A623"
header_font = Font(bold=True, color="FFFFFF")
header_fill = PatternFill("solid", fgColor=TEAL)
title_font = Font(bold=True, size=14, color=TEAL)
money_fmt = '#,##0'
pct_fmt = '0.0"%"'


def read_csv(name):
    with open(DATA / name, newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    return rows[0], rows[1:]


def style_header(ws, row, ncols):
    for c in range(1, ncols + 1):
        cell = ws.cell(row=row, column=c)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="center", wrap_text=True)


def autofit(ws, widths):
    for i, w in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(i)].width = w


def dump_sheet(wb, title, csv_name, widths, numeric_cols=()):
    ws = wb.create_sheet(title)
    header, rows = read_csv(csv_name)
    ws.append(header)
    style_header(ws, 1, len(header))
    for r in rows:
        ws.append([float(v) if i in numeric_cols else v
                   for i, v in enumerate(r)])
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions
    autofit(ws, widths)
    return ws


def main():
    wb = Workbook()

    # --- Summary sheet: KPI + formula wale hisaab ---
    ws = wb.active
    ws.title = "Summary"
    ws["A1"] = "Bhopal Water Supply — Summary"
    ws["A1"].font = title_font
    ws["A2"] = ("Source: Module 1 ke sourced CSVs (IMD normal, BMC figures). "
                "2030 wala BMC projection hai.")
    supply_h, supply_rows = read_csv("supply_sources.csv")
    demand_h, demand_rows = read_csv("demand_capacity.csv")
    demand = {r[0]: float(r[1]) for r in demand_rows}

    ws.append([])
    ws.append(["Metric", "MLD", "Note"])
    style_header(ws, 4, 3)
    summary = [
        ("Total daily supply", demand["Total daily supply (four sources)"],
         "4 source ka kul"),
        ("Installed capacity", demand["Installed supply capacity"], ""),
        ("Average consumption", demand["Average daily consumption"], ""),
        ("Peak demand", demand["Peak daily demand"], "Garmi ka peak"),
        ("Projected demand 2030 (BMC projection)",
         demand["Projected demand 2030"], "Projection, pakka number nahi"),
        ("Capacity after AMRUT-2.0",
         demand["Capacity after AMRUT-2.0 expansion"], ""),
    ]
    start = 5
    for i, (metric, value, note) in enumerate(summary):
        ws.cell(row=start + i, column=1, value=metric)
        c = ws.cell(row=start + i, column=2, value=value)
        c.number_format = money_fmt
        ws.cell(row=start + i, column=3, value=note)
    # Formula rows — values upar wali cells se bante hain
    r = start + len(summary) + 1
    ws.cell(row=r, column=1, value="Headroom at peak (capacity - peak)")
    ws.cell(row=r, column=2, value="=B6-B8").number_format = money_fmt
    ws.cell(row=r + 1, column=1, value="2030 gap vs capacity (projection - capacity)")
    ws.cell(row=r + 1, column=2, value="=B9-B6").number_format = money_fmt
    ws.cell(row=r + 2, column=1, value="Peak demand as % of capacity")
    ws.cell(row=r + 2, column=2, value="=100*B8/B6").number_format = pct_fmt
    for row in range(r, r + 3):
        ws.cell(row=row, column=1).font = Font(bold=True)
    # Gap positive ho to amber highlight
    ws.conditional_formatting.add(
        f"B{r + 1}", CellIsRule(operator="greaterThan", formula=["0"],
                                fill=PatternFill("solid", fgColor=AMBER)))
    autofit(ws, [44, 14, 36])

    # --- Supply sheet: share formula ke saath ---
    ws2 = dump_sheet(wb, "Supply by Source", "supply_sources.csv",
                     [18, 13, 44, 30, 40], numeric_cols=(1,))
    ws2["F1"] = "share_pct"
    style_header(ws2, 1, 6)
    for row in range(2, 2 + len(supply_rows)):
        c = ws2.cell(row=row, column=6,
                     value=f"=100*B{row}/SUM($B$2:$B$5)")
        c.number_format = pct_fmt
    ws2.column_dimensions["F"].width = 12

    # --- Baaki raw data sheets ---
    dump_sheet(wb, "Demand & Capacity", "demand_capacity.csv",
               [42, 13, 44, 30, 40], numeric_cols=(1,))
    ws4 = dump_sheet(wb, "Rainfall Normal", "rainfall_normal.csv",
                     [16, 20, 26, 36, 40], numeric_cols=(1,))
    total_row = 14
    ws4.cell(row=total_row, column=1, value="Annual total").font = Font(bold=True)
    c = ws4.cell(row=total_row, column=2, value="=SUM(B2:B13)")
    c.number_format = money_fmt
    c.font = Font(bold=True)
    ws4.cell(row=total_row + 1, column=1,
             value="Monsoon Jun-Sep").font = Font(bold=True)
    c = ws4.cell(row=total_row + 1, column=2, value="=SUM(B7:B10)")
    c.number_format = money_fmt
    c.font = Font(bold=True)
    dump_sheet(wb, "Lake Levels", "lake_levels.csv",
               [16, 26, 12, 20, 44, 30, 40], numeric_cols=(2,))

    wb.save(OUT)
    print(f"Workbook ban gayi: {OUT.name} "
          f"({len(wb.sheetnames)} sheets: {', '.join(wb.sheetnames)})")


if __name__ == "__main__":
    main()
