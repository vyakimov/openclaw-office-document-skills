# Spreadsheet Workflows

Use this reference for workbook creation/editing details that are too long for
the main skill.

## Read and Inspect

```python
import pandas as pd

df = pd.read_excel("input.xlsx")
all_sheets = pd.read_excel("input.xlsx", sheet_name=None)
print(df.head())
print(df.info())
```

Use `dtype={"id": str}` for identifiers that must preserve leading zeros. Use
`parse_dates=[...]` only when the source dates are clean enough to parse
reliably.

## Create a Workbook With openpyxl

```python
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill

wb = Workbook()
ws = wb.active
ws.title = "Model"

ws["A1"] = "Revenue"
ws["B1"] = "2026"
ws["B2"] = 100
ws["B3"] = "=B2*1.1"

ws["A1"].font = Font(bold=True)
ws["B3"].number_format = "$#,##0;($#,##0);-"
ws.column_dimensions["A"].width = 22
ws.column_dimensions["B"].width = 14

wb.save("output.xlsx")
```

## Edit Existing Workbooks

```python
from openpyxl import load_workbook

wb = load_workbook("existing.xlsx")
ws = wb["Sheet1"]
ws["A1"] = "New value"
ws.insert_rows(2)
ws.delete_cols(3)
wb.save("modified.xlsx")
```

Do not save a workbook opened with `data_only=True`; formulas will be replaced
by cached values.

## Formula Checks

Before filling formulas across many columns or rows:

- Confirm the first formula points to the intended source cells.
- Confirm the final formula points to the intended source cells.
- Check row offsets from pandas: DataFrame index 0 usually maps to Excel row 2
  when row 1 is headers.
- Check far-right fiscal-year columns with `openpyxl.utils.get_column_letter`.
- Handle zero denominators with `IFERROR`, `IF`, or explicit denominator
  checks where appropriate.

Example:

```python
from openpyxl.utils import get_column_letter

for col in range(2, 7):
    letter = get_column_letter(col)
    ws[f"{letter}10"] = f"=IFERROR({letter}8/{letter}9,0)"
```

## Financial Formats

Common number formats:

```python
CURRENCY = '$#,##0;($#,##0);-'
CURRENCY_1D = '$#,##0.0;($#,##0.0);-'
NUMBER = '#,##0;(#,##0);-'
PERCENT = '0.0%;(0.0%);-'
MULTIPLE = '0.0x;(0.0x);-'
```

Color conventions:

```python
from openpyxl.styles import Font, PatternFill

INPUT = Font(color="0000FF")
FORMULA = Font(color="000000")
INTERNAL_LINK = Font(color="008000")
EXTERNAL_LINK = Font(color="FF0000")
ASSUMPTION_FILL = PatternFill("solid", start_color="FFFF00")
```

## Recalculation

After saving a workbook with formulas:

```bash
python scripts/recalc.py output.xlsx 30
```

The script returns JSON. Treat any `errors_found` result as a failed build.
Rerun after every formula fix.

