---
name: xlsx
description: "Create, read, edit, clean, format, recalculate, validate, or convert spreadsheet files such as .xlsx, .xlsm, .csv, and .tsv. Use when the primary deliverable or input is a spreadsheet file, including financial models and messy tabular data."
---

# XLSX

Spreadsheet work should preserve formulas, formatting, and recalculation
behavior unless the user asks for a static export. Use formulas for workbook
logic, verify calculated values, and never ship formula errors.

Run script paths from this skill directory, or prefix them with the skill's
absolute path.

## Common Path

1. Identify whether the user needs analysis, cleanup, editing, formatting,
   conversion, or a new workbook.
2. Inspect sheets and columns before making assumptions:

   ```bash
   extract-text input.xlsx | head -120
   extract-text --format xlsx input.xlsm | head -120
   ```

3. Use `pandas` for data analysis and bulk tabular transformation.
4. Use `openpyxl` when formulas, formats, comments, charts, sheet structure, or
   template preservation matter.
5. If formulas are added or changed, recalculate and scan for errors:

   ```bash
   python scripts/recalc.py output.xlsx 30
   ```

6. Fix every `#REF!`, `#DIV/0!`, `#VALUE!`, `#N/A`, `#NAME?`, `#NULL!`, and
   `#NUM!` before delivery.

## Formulas

Use workbook formulas instead of computing model values in Python and writing
hardcoded results.

```python
sheet["B10"] = "=SUM(B2:B9)"
sheet["C5"] = "=(C4-C2)/C2"
sheet["D20"] = "=AVERAGE(D2:D19)"
```

Only hardcode source inputs. Document hardcoded assumptions with a nearby note
or comment when provenance matters.

## Existing Workbooks

When modifying a template or user workbook:

- Match the existing formatting and conventions.
- Preserve formulas unless replacing them is the requested change.
- Never load with `data_only=True` and then save; that destroys formulas.
- Check row/column offsets carefully. Excel is 1-indexed; pandas is 0-indexed.
- Test a few sample formulas before filling a whole model.

## New Workbooks

Use consistent professional formatting. For financial models, unless the
existing template or user says otherwise:

- Blue font: hardcoded scenario inputs.
- Black font: formulas.
- Green font: links within the workbook.
- Red font: links to external files.
- Yellow fill: important assumptions needing attention.
- Years as text labels.
- Currency with units in headers, such as `Revenue ($mm)`.
- Zeros displayed as `-`.
- Negatives in parentheses.
- Percentages usually at one decimal place.
- Multiples as `0.0x`.

Read `references/spreadsheet-workflows.md` for openpyxl patterns, financial
format strings, and formula verification details.

## Recalculation Script

`scripts/recalc.py` uses LibreOffice to calculate formulas, saves the workbook,
then reopens with `openpyxl` to count formulas and report Excel error cells as
JSON.

Success looks like:

```json
{
  "status": "success",
  "total_errors": 0,
  "error_summary": {},
  "total_formulas": 42
}
```

If `status` is `errors_found`, fix the listed cells and rerun.

## Dependencies

Useful commands: `extract-text`, `soffice`/LibreOffice, optional `gcc` for the
LibreOffice socket shim.

Python packages: `pandas`, `openpyxl`.

