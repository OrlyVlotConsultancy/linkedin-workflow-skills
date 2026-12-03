"""Create a blank, private-by-content workbook for later Google Sheets import.

Usage: python create_workbook.py OUTPUT.xlsx [--schema PATH]
Does not upload, authenticate or contact any service.
"""
import argparse
import json
from pathlib import Path

def create(output, schema):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.worksheet.datavalidation import DataValidation
    from openpyxl.utils import get_column_letter
    if schema.get("format") != "linkedin-workbook-v1" or schema.get("version") != 1:
        raise ValueError("Unsupported workbook schema")
    wb = Workbook()
    wb.remove(wb.active)
    for name, headers in schema["tabs"].items():
        ws = wb.create_sheet(name)
        ws.append(headers)
        ws.freeze_panes = "A2"
        ws.auto_filter.ref = f"A1:{get_column_letter(len(headers))}1001"
        ws.sheet_view.showGridLines = False
        for cell in ws[1]:
            cell.font = Font(name="Aptos", bold=True, color="FFFFFF", size=11)
            cell.fill = PatternFill("solid", fgColor="203A43")
            cell.alignment = Alignment(wrap_text=True, vertical="center")
        ws.row_dimensions[1].height = 36
        for index, header in enumerate(headers, 1):
            wide = any(k in header for k in ("text", "excerpt", "evidence", "json", "reason"))
            ws.column_dimensions[get_column_letter(index)].width = 55 if wide else 30 if "url" in header else 23
            enum = schema.get("enums", {}).get(f"{name}.{header}")
            if enum:
                dv = DataValidation(type="list", formula1='"'+','.join(enum)+'"', allow_blank=True)
                dv.errorTitle = "Choose an existing status"
                dv.error = "Use the documented workbook status values."
                dv.showErrorMessage = True
                dv.errorStyle = "stop"
                ws.add_data_validation(dv)
                dv.add(f"{get_column_letter(index)}2:{get_column_letter(index)}1001")
    for key, value in schema["settings"].items():
        wb["Settings"].append([key, value, ""])
    for ws in wb:
        for row in ws.iter_rows(min_row=2, max_row=max(2, ws.max_row)):
            for cell in row:
                cell.font = Font(name="Aptos", size=11)
                cell.alignment = Alignment(wrap_text=True, vertical="top")
    output = Path(output)
    if output.exists():
        raise FileExistsError("Will not replace an existing workbook; choose a new output path")
    output.parent.mkdir(parents=True, exist_ok=True)
    wb.save(output)
    return output

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--schema", type=Path, default=Path(__file__).resolve().parent.parent / "assets" / "workbook-schema.json")
    args = parser.parse_args()
    output = create(args.output, json.loads(args.schema.read_text(encoding="utf-8")))
    print(json.dumps({"local_workbook":str(output.resolve()), "native_google_sheet_created":False}))

if __name__ == "__main__":
    main()
