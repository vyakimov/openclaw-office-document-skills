---
name: pptx
description: "Create, read, edit, validate, render-check, combine, split, or template Microsoft PowerPoint .pptx decks. Use whenever slides, decks, presentations, speaker notes, layouts, or .pptx files are input or output."
---

# PPTX

PowerPoint work is visual work. Extract text for coverage, inspect slide images
for layout, preserve the original deck, and validate the generated package
before handing it back.

Run script paths from this skill directory, or prefix them with the skill's
absolute path.

## Common Path

1. Decide whether the task is reading, template editing, or creation from
   scratch.
2. For existing decks, inspect both text and visuals:

   ```bash
   extract-text input.pptx
   python scripts/thumbnail.py input.pptx
   python scripts/office/unpack.py input.pptx unpacked/
   ```

3. For template edits, finish structural operations before text/image edits:
   duplicate/delete/reorder slides, then edit individual slide XML.
4. Run cleanup and pack:

   ```bash
   python scripts/clean.py unpacked/
   python scripts/office/pack.py unpacked/ output.pptx --original input.pptx
   ```

5. Render-check:

   ```bash
   python scripts/office/soffice.py --headless --convert-to pdf output.pptx
   rm -f slide-*.jpg
   pdftoppm -jpeg -r 150 output.pdf slide
   ls -1 "$PWD"/slide-*.jpg
   ```

## Reading

`extract-text` gives one `## Slide N` section per slide. Use thumbnails for
layout and template selection. Use raw XML when notes, relationships, charts,
media, layouts, or comments matter.

## Template Editing

Read `references/editing.md` before modifying an existing deck.

High-risk operations:

- Duplicate slides with `scripts/add_slide.py`; do not manually copy slide XML.
- Delete slides by removing the `<p:sldId>` entry, then run `scripts/clean.py`.
- Remove extra template elements entirely when the source has fewer items than
  the template, rather than clearing text and leaving empty shapes.
- Use separate `<a:p>` paragraphs for separate bullets or items.
- Use XML entities for smart quotes in new XML text.

## Creating From Scratch

Use `pptxgenjs` (`npm install -g pptxgenjs`) when there is no template or
reference deck. Read `references/pptxgenjs.md` before building anything
non-trivial.

After `pptxgenjs` writes a deck, recompress it:

```bash
python scripts/rezip.py output.pptx
```

Design defaults:

- Use a content-informed palette, not generic blue by reflex.
- Give every slide a visual element: image, chart, icon, shape, diagram, or
  meaningful layout.
- Prefer safe Office fonts for body text: Arial, Calibri, Cambria, Times New
  Roman, Courier New, Bookman Old Style, Century Schoolbook.
- Keep margins at least 0.5 inches and leave real gaps between content blocks.
- Avoid decorative edge bars, title underlines, and accent stripes as filler.
- Do not ship text that overflows its box.

## QA

Check text coverage:

```bash
extract-text output.pptx
extract-text output.pptx | grep -iE "\bx{3,}\b|lorem|ipsum|\bTODO|\[insert|this.*(page|slide).*layout"
```

Check rendered slides for:

- text overflow or cutoff
- overlapping elements
- low contrast
- leftover placeholders
- template decorations positioned for old text
- inconsistent alignment or cramped margins

Fix user-visible defects and re-render the affected slides. Stop once the deck
is clean; do not loop on tiny coordinate nudges.

## Scripts

- `scripts/thumbnail.py`: create labeled thumbnail grids for template analysis.
- `scripts/add_slide.py`: duplicate a slide or create one from a layout.
- `scripts/clean.py`: remove orphaned slides, notes, rels, media, and content
  type overrides.
- `scripts/rezip.py`: recompress `pptxgenjs` output.
- `scripts/office/unpack.py`, `pack.py`, `validate.py`, `soffice.py`: common
  Office XML helpers.

## Dependencies

Useful commands: `extract-text`, `soffice`/LibreOffice, `pdftoppm`, `node`,
`npm`, optional `gcc` for the LibreOffice socket shim.

Python packages: `Pillow`, `defusedxml`, `lxml`.

