# DOCX Generation With docx-js

Use this reference when creating a new `.docx` from scratch with the `docx`
npm package.

## Setup

```javascript
const fs = require("fs");
const {
  AlignmentType,
  BorderStyle,
  Column,
  Document,
  ExternalHyperlink,
  Footer,
  FootnoteReferenceRun,
  Header,
  HeadingLevel,
  ImageRun,
  InternalHyperlink,
  LevelFormat,
  PageBreak,
  PageNumber,
  PageOrientation,
  Packer,
  Paragraph,
  PositionalTab,
  PositionalTabAlignment,
  PositionalTabLeader,
  PositionalTabRelativeTo,
  SectionType,
  ShadingType,
  Table,
  TableCell,
  TableOfContents,
  TableRow,
  TabStopPosition,
  TabStopType,
  TextRun,
  WidthType,
} = require("docx");

const doc = new Document({ sections: [{ children: [] }] });
Packer.toBuffer(doc).then((buffer) => fs.writeFileSync("output.docx", buffer));
```

Validate after writing:

```bash
python scripts/office/validate.py output.docx
```

## Page Size

`docx` defaults to A4. Set the page explicitly.

```javascript
sections: [{
  properties: {
    page: {
      size: { width: 12240, height: 15840 },
      margin: { top: 1440, right: 1440, bottom: 1440, left: 1440 },
    },
  },
  children: [],
}]
```

Common dimensions in DXA:

- US Letter: 12240 x 15840
- A4: 11906 x 16838
- 1 inch: 1440 DXA

For landscape, pass portrait dimensions and set
`orientation: PageOrientation.LANDSCAPE`; the library swaps width and height in
the generated XML.

## Styles and TOC

Use exact built-in style IDs so Word and Google Docs understand headings.

```javascript
const doc = new Document({
  styles: {
    default: { document: { run: { font: "Arial", size: 24 } } },
    paragraphStyles: [
      {
        id: "Heading1",
        name: "Heading 1",
        basedOn: "Normal",
        next: "Normal",
        quickFormat: true,
        run: { size: 32, bold: true, font: "Arial" },
        paragraph: { spacing: { before: 240, after: 240 }, outlineLevel: 0 },
      },
      {
        id: "Heading2",
        name: "Heading 2",
        basedOn: "Normal",
        next: "Normal",
        quickFormat: true,
        run: { size: 28, bold: true, font: "Arial" },
        paragraph: { spacing: { before: 180, after: 180 }, outlineLevel: 1 },
      },
    ],
  },
  sections: [{
    children: [
      new TableOfContents("Table of Contents", {
        hyperlink: true,
        headingStyleRange: "1-3",
      }),
      new Paragraph({
        heading: HeadingLevel.HEADING_1,
        children: [new TextRun("Title")],
      }),
    ],
  }],
});
```

## Lists

Do not manually type bullet characters. Use numbering definitions.

```javascript
const doc = new Document({
  numbering: {
    config: [
      {
        reference: "bullets",
        levels: [{
          level: 0,
          format: LevelFormat.BULLET,
          text: "\u2022",
          alignment: AlignmentType.LEFT,
          style: { paragraph: { indent: { left: 720, hanging: 360 } } },
        }],
      },
      {
        reference: "numbers",
        levels: [{
          level: 0,
          format: LevelFormat.DECIMAL,
          text: "%1.",
          alignment: AlignmentType.LEFT,
          style: { paragraph: { indent: { left: 720, hanging: 360 } } },
        }],
      },
    ],
  },
  sections: [{
    children: [
      new Paragraph({
        numbering: { reference: "bullets", level: 0 },
        children: [new TextRun("Bullet item")],
      }),
      new Paragraph({
        numbering: { reference: "numbers", level: 0 },
        children: [new TextRun("Numbered item")],
      }),
    ],
  }],
});
```

Same numbering reference continues a sequence. A different reference starts a
new sequence.

## Tables

Use DXA widths. Set table width, `columnWidths`, and cell width.

```javascript
const border = { style: BorderStyle.SINGLE, size: 1, color: "CCCCCC" };
const borders = { top: border, bottom: border, left: border, right: border };

new Table({
  width: { size: 9360, type: WidthType.DXA },
  columnWidths: [4680, 4680],
  rows: [
    new TableRow({
      children: [
        new TableCell({
          borders,
          width: { size: 4680, type: WidthType.DXA },
          shading: { fill: "D5E8F0", type: ShadingType.CLEAR },
          margins: { top: 80, bottom: 80, left: 120, right: 120 },
          children: [new Paragraph("Cell")],
        }),
      ],
    }),
  ],
});
```

Avoid percentage widths when the output may be opened in Google Docs.

## Images

`ImageRun.type` is required. Supply complete alt text.

```javascript
new Paragraph({
  children: [
    new ImageRun({
      type: "png",
      data: fs.readFileSync("image.png"),
      transformation: { width: 200, height: 150 },
      altText: { title: "Chart", description: "Revenue chart", name: "chart" },
    }),
  ],
});
```

## Page Breaks, Links, Notes, and Columns

Page breaks must be inside a paragraph.

```javascript
new Paragraph({ children: [new PageBreak()] });
new Paragraph({ pageBreakBefore: true, children: [new TextRun("New page")] });
```

External link:

```javascript
new Paragraph({
  children: [new ExternalHyperlink({
    link: "https://example.com",
    children: [new TextRun({ text: "Example", style: "Hyperlink" })],
  })],
});
```

Footnotes:

```javascript
const doc = new Document({
  footnotes: {
    1: { children: [new Paragraph("Source: Annual Report 2024")] },
  },
  sections: [{
    children: [new Paragraph({
      children: [new TextRun("Revenue grew"), new FootnoteReferenceRun(1)],
    })],
  }],
});
```

Right-aligned tab stop:

```javascript
new Paragraph({
  children: [new TextRun("Company"), new TextRun("\tJanuary 2026")],
  tabStops: [{ type: TabStopType.RIGHT, position: TabStopPosition.MAX }],
});
```

Columns:

```javascript
sections: [{
  properties: {
    column: { count: 2, space: 720, equalWidth: true, separate: true },
  },
  children: [],
}]
```

Use `type: SectionType.NEXT_COLUMN` for explicit column breaks.

## Common Failures

- `\n` inside a text run does not create proper paragraphs.
- Standalone `PageBreak` creates invalid XML.
- Missing `ImageRun.type` breaks images.
- Table shading should use `ShadingType.CLEAR`.
- Custom heading styles without outline levels will not feed a TOC.
- Tables used as divider rules create empty boxes; use paragraph borders.

