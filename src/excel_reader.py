from pathlib import Path
from openpyxl import load_workbook

TEMPLATE_FOLDER = Path(__file__).resolve().parent.parent / "templates"


def read_excel(filename):
    file_path = TEMPLATE_FOLDER / filename

    if not file_path.exists():
        print(f"❌ File Not Found : {filename}")
        return None

    wb = load_workbook(file_path)
    ws = wb.active

    rows = list(ws.iter_rows(values_only=True))

    print(f"✅ {filename} Loaded Successfully")
    print(f"   Sheet Name : {ws.title}")
    print(f"   Total Rows : {len(rows)-1}")
    print(f"   Total Columns : {len(rows[0])}")

    return rows