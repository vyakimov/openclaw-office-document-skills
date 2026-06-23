# DOCX OOXML Editing

Use this reference for direct XML edits after:

```bash
python scripts/office/unpack.py input.docx unpacked/
```

Pack with:

```bash
python scripts/office/pack.py unpacked/ output.docx --original input.docx
```

## General XML Rules

- Most Word content lives in `word/document.xml`.
- Relationships live in `word/_rels/*.rels`.
- Package content declarations live in `[Content_Types].xml`.
- Preserve namespace prefixes already used in the document.
- In `<w:pPr>`, keep paragraph property order sane: style, numbering, spacing,
  indent, justification, then run properties.
- Add `xml:space="preserve"` to `<w:t>` when the text begins or ends with
  whitespace.
- Use smart quote entities in new XML text when professional typography matters:
  `&#x2018;`, `&#x2019;`, `&#x201C;`, `&#x201D;`.

## Tracked Changes

Use `Codex` as the default author unless the user asks otherwise.

Insertion:

```xml
<w:ins w:id="1" w:author="Codex" w:date="2026-06-23T00:00:00Z">
  <w:r><w:t>inserted text</w:t></w:r>
</w:ins>
```

Deletion:

```xml
<w:del w:id="2" w:author="Codex" w:date="2026-06-23T00:00:00Z">
  <w:r><w:delText>deleted text</w:delText></w:r>
</w:del>
```

Minimal change:

```xml
<w:r><w:t>The term is </w:t></w:r>
<w:del w:id="1" w:author="Codex" w:date="2026-06-23T00:00:00Z">
  <w:r><w:delText>30</w:delText></w:r>
</w:del>
<w:ins w:id="2" w:author="Codex" w:date="2026-06-23T00:00:00Z">
  <w:r><w:t>60</w:t></w:r>
</w:ins>
<w:r><w:t> days.</w:t></w:r>
```

Rules:

- Replace whole `<w:r>` elements with `<w:del>`/`<w:ins>` siblings.
- Preserve original `<w:rPr>` inside replacement runs when keeping formatting.
- Inside `<w:del>`, use `<w:delText>` and `<w:delInstrText>`.
- When deleting a whole paragraph/list item, mark the paragraph mark deleted by
  adding `<w:del/>` inside `<w:pPr><w:rPr>`.

Whole paragraph deletion pattern:

```xml
<w:p>
  <w:pPr>
    <w:rPr>
      <w:del w:id="1" w:author="Codex" w:date="2026-06-23T00:00:00Z"/>
    </w:rPr>
  </w:pPr>
  <w:del w:id="2" w:author="Codex" w:date="2026-06-23T00:00:00Z">
    <w:r><w:delText>Entire paragraph content.</w:delText></w:r>
  </w:del>
</w:p>
```

Pre-redlined documents:

- To reject another author's insertion, nest your deletion inside their
  `<w:ins>`.
- To restore another author's deletion, add your `<w:ins>` after their
  `<w:del>`.

## Comments

Create comment parts:

```bash
python scripts/comment.py unpacked/ 0 "Comment text with &amp; and &#x2019;"
python scripts/comment.py unpacked/ 1 "Reply text" --parent 0
```

Then add markers in `word/document.xml`.

Markers are direct children of `<w:p>`, never inside `<w:r>`:

```xml
<w:commentRangeStart w:id="0"/>
<w:r><w:t>commented text</w:t></w:r>
<w:commentRangeEnd w:id="0"/>
<w:r>
  <w:rPr><w:rStyle w:val="CommentReference"/></w:rPr>
  <w:commentReference w:id="0"/>
</w:r>
```

For replies, nest the reply range inside the parent range and add both comment
references.

## Images

1. Copy the image into `word/media/`.
2. Add a relationship in `word/_rels/document.xml.rels`.
3. Add a content type in `[Content_Types].xml` if the extension is new.
4. Reference the relationship ID in `word/document.xml`.

Relationship:

```xml
<Relationship Id="rId5"
  Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image"
  Target="media/image1.png"/>
```

Content type:

```xml
<Default Extension="png" ContentType="image/png"/>
```

Drawing extent uses EMUs: `914400` equals 1 inch.

## Validation

`pack.py` auto-repairs some common issues before writing the output:

- `durableId` values above OOXML limits
- missing `xml:space="preserve"` on whitespace-sensitive text nodes

It does not fix malformed XML, invalid nesting, missing relationships, or
wrong content types. Run `validate.py` directly when debugging.

