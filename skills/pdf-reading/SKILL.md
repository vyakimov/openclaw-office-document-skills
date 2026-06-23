---
name: pdf-reading
description: "Read, inspect, and extract content from PDFs, including text, page images, tables, forms, embedded images, and attachments. Use for PDF understanding and extraction, not PDF creation, editing, filling, merging, splitting, or encryption."
---

# PDF Reading

Use this skill to understand what is inside a PDF and choose the cheapest
reliable extraction path. Text extraction is fast, visual inspection is more
complete, and many real PDFs need both.

## First Pass

Run an inventory before deep extraction:

```bash
pdfinfo document.pdf
pdffonts document.pdf
pdftotext -f 1 -l 1 document.pdf - | head -40
pdfimages -list document.pdf
pdfdetach -list document.pdf
```

Interpret it:

- No fonts usually means scanned or raster-only; skip text extraction and
  rasterize/OCR.
- Custom or unembedded fonts can produce garbled extracted text; rasterize a
  sample page to verify.
- `pdfimages` lists embedded raster images, not vector charts or diagrams.
- `pdfdetach` catches document-level attachments and many PDF portfolios.

## Strategy

- Text-heavy reports, articles, and contracts: extract text first; rasterize
  only pages where layout, figures, or signatures matter.
- Scanned documents: rasterize pages and use OCR for bulk text.
- Slide-deck PDFs: rasterize relevant pages; extracted text loses layout.
- Forms: read form fields programmatically, then rasterize pages for visual
  context.
- Data-heavy PDFs: combine `pdfplumber` table extraction with page images for
  charts and visual validation.

## Text

```bash
pdftotext -layout document.pdf output.txt
pdftotext -f 1 -l 5 document.pdf output.txt
```

```python
import pdfplumber

with pdfplumber.open("document.pdf") as pdf:
    for page in pdf.pages:
        print(page.extract_text())
```

Use `pdfplumber` when table structure, bounding boxes, columns, or per-page
positioning matter. Use `pypdf` only for simple text extraction.

## Visual Pages

Rasterize only the pages needed for the task:

```bash
pdftoppm -jpeg -r 150 -f 3 -l 3 document.pdf /tmp/page
ls /tmp/page-*.jpg
```

`pdftoppm` zero-pads page numbers based on total page count, so always inspect
the produced filenames.

## Images, Attachments, and Forms

```bash
pdfimages -png -f 3 -l 5 document.pdf /tmp/img
pdfimages -all document.pdf /tmp/img

mkdir -p /tmp/attachments
pdfdetach -saveall -o /tmp/attachments/ document.pdf
```

```python
from pypdf import PdfReader

reader = PdfReader("form.pdf")
for name, field in (reader.get_fields() or {}).items():
    print(name, field.get("/V", ""), field.get("/FT", ""))
```

For full field metadata, `pdftk form.pdf dump_data_fields` is useful when
available.

## Advanced Reference

Read `references/advanced-reading.md` when you need:

- `pypdfium2` rendering or text extraction
- `pdfplumber` coordinate/table settings
- OCR fallback with `pytesseract` or `pdf2image`
- `qpdf` inspection and repair commands
- encrypted/corrupted PDF handling

## Out Of Scope

For PDF creation, filling, merging, splitting, rotating, redaction,
watermarking, encryption, or page editing, use a PDF editing skill instead.

## Dependencies

Useful commands: `pdfinfo`, `pdffonts`, `pdftotext`, `pdftoppm`, `pdfimages`,
`pdfdetach`, `qpdf`, optional `pdftk`.

Python packages: `pypdf`, `pdfplumber`, optional `pypdfium2`, `pytesseract`,
`pdf2image`, `PyMuPDF`/`fitz`.

