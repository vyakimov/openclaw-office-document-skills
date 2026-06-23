# Dependencies

The skills degrade gracefully for read-only instruction use, but scripts and
rendering workflows need local tools.

## Commands

- `extract-text`: plain text extraction for Office files.
- `pandoc`: tracked-change-aware DOCX text export.
- `soffice`: LibreOffice conversion/recalculation and accepting tracked changes.
- `pdftoppm`, `pdfinfo`, `pdffonts`, `pdftotext`, `pdfimages`, `pdfdetach`:
  Poppler PDF tools.
- `qpdf`: PDF structure checks and repair for inspection workflows.
- `pdftk`: optional detailed PDF form field dump.
- `gcc`: optional; needed only when the LibreOffice AF_UNIX socket shim must be
  compiled in sandboxed environments.
- `node`, `npm`: Office document generation libraries.
- `git`: redline validation diff output.

## Python Packages

- `defusedxml`
- `lxml`
- `openpyxl`
- `pandas`
- `Pillow`
- `pypdf`
- `pdfplumber`
- optional: `pypdfium2`, `pytesseract`, `pdf2image`, `PyMuPDF`

## Node Packages

- `docx`
- `pptxgenjs`
- optional for PPTX icon rendering: `react-icons`, `react`, `react-dom`, `sharp`

