---
name: docx
description: "Create, read, edit, convert, validate, comment on, or redline Microsoft Word .docx files. Use when a Word document is an input or output, or when the user asks for a report, memo, letter, template, or formatted document as .docx."
---

# DOCX

Work with `.docx` as Office Open XML packages: inspect first, preserve the
original, edit the smallest part that matters, then validate and render-check
the result.

Run script paths from this skill directory, or prefix them with the skill's
absolute path.

## Common Path

1. Identify the mode: read, create, edit, convert, accept changes, add comments,
   or redline.
2. Keep the user-provided file unchanged. Write outputs beside the input or in a
   clearly named working directory.
3. For existing `.docx`, unpack before XML edits:

   ```bash
   python scripts/office/unpack.py input.docx unpacked/
   ```

4. Make focused edits. For comments and redlines, use `Codex` as the default
   author unless the user names another author.
5. Pack and validate:

   ```bash
   python scripts/office/pack.py unpacked/ output.docx --original input.docx
   python scripts/office/validate.py output.docx --original input.docx
   ```

6. When layout matters, convert to PDF and rasterize representative pages:

   ```bash
   python scripts/office/soffice.py --headless --convert-to pdf output.docx
   pdftoppm -jpeg -r 150 output.pdf page
   ls page-*.jpg
   ```

## Reading

Use the lightest reader that answers the question.

```bash
extract-text input.docx
pandoc --track-changes=all input.docx -o output.md
python scripts/office/unpack.py input.docx unpacked/
```

Use `pandoc --track-changes=all` when tracked changes are part of the answer.
Use raw XML when comments, bookmarks, fields, relationships, or exact formatting
matter.

Legacy `.doc` needs conversion before editing:

```bash
python scripts/office/soffice.py --headless --convert-to docx input.doc
```

## Creating New Documents

Prefer `docx` (`npm install -g docx`) for generated Word files. Read
`references/docx-js.md` before building anything beyond plain paragraphs.

High-risk defaults:

- Set page size and margins explicitly; `docx` defaults to A4.
- Use built-in heading style IDs (`Heading1`, `Heading2`) with outline levels
  if a table of contents is needed.
- Use real numbering definitions for bullets and lists. Do not type Unicode
  bullet characters into paragraphs.
- For tables, set table `width`, `columnWidths`, and matching cell widths.
- Set `ImageRun.type` and complete `altText` fields.

Validate every generated file with `scripts/office/validate.py`.

## Editing Existing Documents

For XML-level edits, read `references/ooxml-editing.md` when the task involves
tracked changes, comments, images, relationships, content types, or smart quote
entities.

Core rules:

- Replace whole `<w:r>` runs when wrapping content in `<w:ins>` or `<w:del>`.
- Preserve the original `<w:rPr>` inside replacement runs unless intentionally
  changing formatting.
- Use `<w:delText>` inside `<w:del>`, never `<w:t>`.
- Add `xml:space="preserve"` to `<w:t>` with leading or trailing whitespace.
- Put `<w:commentRangeStart>` and `<w:commentRangeEnd>` as children of `<w:p>`,
  not inside `<w:r>`.

Add comments with:

```bash
python scripts/comment.py unpacked/ 0 "Comment text with &amp; and &#x2019;"
python scripts/comment.py unpacked/ 1 "Reply text" --parent 0
```

Accept all tracked changes with LibreOffice:

```bash
python scripts/accept_changes.py input.docx clean.docx
```

## Scripts

- `scripts/office/unpack.py`: unzip, pretty-print XML, simplify redlines, merge
  adjacent Word runs, and escape smart quotes as XML entities.
- `scripts/office/pack.py`: condense XML, auto-repair common whitespace and ID
  issues, validate, and rebuild the Office ZIP.
- `scripts/office/validate.py`: validate Office XML, relationships, content
  types, redline integrity, comment markers, and common DOCX constraints.
- `scripts/comment.py`: create comment parts and print the exact marker pattern
  to add in `word/document.xml`.
- `scripts/accept_changes.py`: use LibreOffice to accept tracked changes.

## Dependencies

Useful commands: `extract-text`, `pandoc`, `soffice`/LibreOffice, `pdftoppm`,
`git`, `gcc` if the LibreOffice socket shim is needed.

Python packages used by scripts: `defusedxml`, `lxml`.

