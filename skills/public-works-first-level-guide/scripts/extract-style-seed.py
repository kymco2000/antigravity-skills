"""Build a NEW, blank, style-only DOCX from an authorized reference DOCX.
Does NOT copy source body, drawings, signatures, headers, attachments or metadata.
Use only with a reference cleared for style extraction. Style, numbering and theme attributes can carry custom names, aliases and identifiers: inspect all copied attributes before any publication. Not a full original template.
Requires python-docx and lxml. Output must be reviewed in Word before formal use.
"""
from argparse import ArgumentParser
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZIP_DEFLATED
from lxml import etree
from docx import Document
from docx.shared import Cm

NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
W = "{" + NS["w"] + "}"
PARTS = ("word/styles.xml", "word/numbering.xml", "word/theme/theme1.xml", "word/fontTable.xml")

def build(source, output):
    source, output = Path(source).resolve(), Path(output).resolve()
    if source == output or output.exists():
        raise ValueError("Use a new output path; never overwrite an original.")
    with ZipFile(source) as inp:
        originals = {name: inp.read(name) for name in PARTS}
    # A relationship can reference an external resource or another part; reject,
    # rather than carrying a source relationship into a new document.
    for name, data in originals.items():
        root = etree.fromstring(data, parser=etree.XMLParser(resolve_entities=False, no_network=True))
        if any("relationships" in k for e in root.iter() for k in e.attrib):
            raise ValueError("Reference contains relationship attributes: " + name)
    styles = etree.fromstring(originals["word/styles.xml"])
    ids = {}
    for label in ("Normal", "heading 1", "heading 2", "heading 3"):
        matches = styles.xpath("//w:style[w:name/@w:val=$label]", namespaces=NS, label=label)
        if len(matches) != 1:
            raise ValueError("Missing or ambiguous reference style: " + label)
        ids[label] = matches[0].get(W + "styleId")
    numbering = etree.fromstring(originals["word/numbering.xml"])
    heading_num_ids = []
    for label in ("heading 1", "heading 2", "heading 3"):
        style = styles.xpath("//w:style[w:name/@w:val=$label]", namespaces=NS, label=label)[0]
        matches = style.xpath("w:pPr/w:numPr/w:numId/@w:val", namespaces=NS)
        if len(matches) != 1:
            raise ValueError("Heading needs a linked multilevel list: " + label)
        heading_num_ids.append(matches[0])
    if len(set(heading_num_ids)) != 1 or not numbering.xpath(
        "./w:num[@w:numId=$num]", namespaces=NS, num=heading_num_ids[0]
    ):
        raise ValueError("Reference headings do not share a valid list; manual review required.")
    num = numbering.xpath("./w:num[@w:numId=$num]", namespaces=NS, num=heading_num_ids[0])[0]
    abstract_ids = num.xpath("w:abstractNumId/@w:val", namespaces=NS)
    if len(abstract_ids) != 1:
        raise ValueError("Invalid abstract numbering reference.")
    abstract = numbering.xpath("./w:abstractNum[@w:abstractNumId=$aid]", namespaces=NS, aid=abstract_ids[0])
    if len(abstract) != 1:
        raise ValueError("Missing or ambiguous abstract numbering.")
    for level, (label, pattern) in enumerate(zip(
        ("heading 1", "heading 2", "heading 3"), ("第%1章", "%1.%2.", "%1.%2.%3.")
    )):
        style = styles.xpath("//w:style[w:name/@w:val=$label]", namespaces=NS, label=label)[0]
        if style.xpath("w:pPr/w:numPr/w:ilvl/@w:val", namespaces=NS) not in ([], [str(level)]):
            raise ValueError("Unexpected heading level: " + label)
        levels = abstract[0].xpath("w:lvl[@w:ilvl=$level]", namespaces=NS, level=str(level))
        if len(levels) != 1 or levels[0].xpath("w:pStyle/@w:val", namespaces=NS) != [ids[label]] or levels[0].xpath("w:lvlText/@w:val", namespaces=NS) != [pattern]:
            raise ValueError("Reference heading list does not match the intended format: " + label)
    with TemporaryDirectory() as tmp:
        blank = Path(tmp) / "blank.docx"
        doc = Document()
        props = doc.core_properties
        for prop in ("author", "last_modified_by", "title", "subject", "keywords", "comments", "category"):
            setattr(props, prop, "")
        # Example body margins only; not a copy of the source's section layout.
        section = doc.sections[0]
        section.page_width, section.page_height = Cm(21), Cm(29.7)
        section.left_margin = section.right_margin = Cm(2)
        section.top_margin = section.bottom_margin = Cm(1.7)
        # Placeholder text only, no source content. Real chapters, cover and
        # tables must be inserted using the authorized project's full template.
        for label, text in [
            ("heading 1", "工程概要（示例標題）"),
            ("heading 2", "工程範圍（示例標題）"),
            ("heading 3", "工程項目（示例標題）"),
            ("Normal", "【依本案正式來源填寫；此為樣式種子，不是正式計畫書】"),
            ("heading 1", "人員組織（示例標題）"),
            ("heading 2", "組織職掌（示例標題）")
        ]:
            p = doc.add_paragraph(text)
            style = etree.SubElement(p._p.get_or_add_pPr(), W + "pStyle")
            style.set(W + "val", ids[label])
        doc.save(blank)
        with ZipFile(blank) as src, ZipFile(output, "x", compression=ZIP_DEFLATED) as dst:
            for info in src.infolist():
                name = info.filename
                if name == "word/stylesWithEffects.xml":
                    continue
                data = originals.get(name, src.read(name))
                if name in ("word/_rels/document.xml.rels", "[Content_Types].xml"):
                    root = etree.fromstring(data)
                    for node in list(root):
                        if "stylesWithEffects" in str(node.attrib):
                            root.remove(node)
                    data = etree.tostring(root, encoding="UTF-8", xml_declaration=True, standalone=True)
                dst.writestr(info, data)
    with ZipFile(output) as result:
        for name in PARTS:
            if result.read(name) != originals[name]:
                raise ValueError("Style part changed: " + name)
        if any(name.startswith("word/media/") for name in result.namelist()):
            raise ValueError("Unexpected media in style seed.")
    reopened = Document(output)
    expected = [ids[x] for x in ("heading 1", "heading 2", "heading 3", "Normal", "heading 1", "heading 2")]
    if [p.style.style_id for p in reopened.paragraphs] != expected:
        raise ValueError("Reopened document style IDs do not match reference.")
    return output

if __name__ == "__main__":
    arg = ArgumentParser(description=__doc__)
    arg.add_argument("source")
    arg.add_argument("output")
    args = arg.parse_args()
    print(build(args.source, args.output))

