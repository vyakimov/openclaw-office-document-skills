# OpenClaw Office Document Skills

Four installable skills for working with common document formats:

- `docx`: Word document creation, reading, XML editing, comments, and tracked changes.
- `pptx`: PowerPoint deck reading, template editing, creation, validation, and visual QA.
- `xlsx`: Spreadsheet creation, cleanup, formulas, formatting, and LibreOffice recalculation.
- `pdf-reading`: PDF reading, inventory, extraction, rasterization, forms, images, and attachments.

Each skill is self-contained under `skills/<name>/`.

## Install

Copy the desired folders into an OpenClaw workspace `skills/` directory, or
install the whole repository with your normal OpenClaw skill install workflow.

Example local copy:

```bash
cp -R skills/docx ~/.openclaw/workspace/skills/
cp -R skills/pptx ~/.openclaw/workspace/skills/
cp -R skills/xlsx ~/.openclaw/workspace/skills/
cp -R skills/pdf-reading ~/.openclaw/workspace/skills/
```

## Validate

```bash
python scripts/validate_skills.py skills
python -m compileall -q skills/docx/scripts skills/pptx/scripts skills/xlsx/scripts
```

## Dependencies

See `references/dependencies.md` for commands and Python/Node packages used by
the skills.

