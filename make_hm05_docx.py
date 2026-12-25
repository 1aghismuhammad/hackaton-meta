from pathlib import Path
import re, json
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

src = Path('.orchestration/HM05-compare-ideas.md')
out = Path('HM05-Perbandingan-Ide-MyRepublic-SIMinvest.docx')
text = src.read_text(encoding='utf-8')
fixes = {
    '�?”': '—', '�?"': '–', '�?�?': '–', '�+': ' → ', 'A-': '×',
    '�60': '–60', '�1.3': '§1.3',
    '�%^': '≈', 'I"_max': 'Δ_max', 'I" =': 'Δ =', 'I"(': 'Δ(',
    'I"': 'Δ', 'A� ': '÷ ', '�%�': '≥', '2A-': '2×', 'NA-': 'N×',
    '�%\x0f': '≤', '\x0f': '≤', '�^': '-', 'A\x1e': '§',
    '2A-': '2×', '�%\x0e': '≤', '�%^': '≈',
}
for bad, good in fixes.items():
    text = text.replace(bad, good)

def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd'); shd.set(qn('w:fill'), fill); tcPr.append(shd)

def render_inline(p, value):
    token = re.compile(r'(\*\*.*?\*\*|\*.*?\*|`[^`]+`)')
    pos = 0
    for m in token.finditer(value):
        if m.start() > pos: p.add_run(value[pos:m.start()])
        t = m.group(0)
        if t.startswith('**'):
            r = p.add_run(t[2:-2]); r.bold = True
        elif t.startswith('`'):
            r = p.add_run(t[1:-1]); r.font.name = 'Consolas'; r.font.size = Pt(9)
        else:
            r = p.add_run(t[1:-1]); r.italic = True
        pos = m.end()
    if pos < len(value): p.add_run(value[pos:])

def set_cell_text(cell, value, header=False):
    cell.text = ''
    for i, line in enumerate(value.split('\n')):
        p = cell.paragraphs[0] if i == 0 else cell.add_paragraph()
        p.paragraph_format.space_after = Pt(3); render_inline(p, line)
        if header:
            for r in p.runs: r.bold = True
    if header: shade(cell, 'DCE6F1')

doc = Document(); sec = doc.sections[0]
sec.top_margin = Inches(.65); sec.bottom_margin = Inches(.65)
sec.left_margin = Inches(.7); sec.right_margin = Inches(.7)
styles = doc.styles
styles['Normal'].font.name = 'Arial'; styles['Normal'].font.size = Pt(10)
styles['Normal'].paragraph_format.space_after = Pt(5)
for name, size, color in [('Title',24,'16324F'),('Heading 1',17,'16324F'),('Heading 2',13,'00685C'),('Heading 3',11,'00685C')]:
    st=styles[name]; st.font.name='Arial'; st.font.size=Pt(size); st.font.bold=True; st.font.color.rgb=RGBColor.from_string(color)
header=sec.header.paragraphs[0]; header.alignment=WD_ALIGN_PARAGRAPH.RIGHT
header.add_run('BAHAN DISKUSI • PRA-DISKUSI TIM').font.size=Pt(8)
footer=sec.footer.paragraphs[0]; footer.alignment=WD_ALIGN_PARAGRAPH.CENTER
footer.add_run('HM05 | MyRepublic vs SIMinvest | Bukan keputusan final tim').font.size=Pt(8)

lines=text.splitlines(); i=0; first=True
while i<len(lines):
    line=lines[i].strip()
    if not line: i+=1; continue
    if line.startswith('|'):
        rows=[]
        while i<len(lines) and lines[i].strip().startswith('|'):
            cells=[c.strip().replace('<br>','\n') for c in lines[i].strip().strip('|').split('|')]
            if all(set(c)<=set('-: ') for c in cells): i+=1; continue
            rows.append(cells); i+=1
        if rows:
            cols=max(map(len,rows)); table=doc.add_table(rows=0,cols=cols); table.style='Table Grid'; table.autofit=True
            for ri,row in enumerate(rows):
                cells=table.add_row().cells
                for ci in range(cols): set_cell_text(cells[ci],row[ci] if ci<len(row) else '',ri==0)
            doc.add_paragraph()
        continue
    if line=='---': i+=1; continue
    if line.startswith('# '):
        title=line[2:].replace('HM05 — ','')
        if first: p=doc.add_paragraph(style='Title'); render_inline(p,title); first=False
        else: doc.add_heading(title,level=1)
        i+=1; continue
    if line.startswith('## '): doc.add_heading(line[3:],level=1); i+=1; continue
    if line.startswith('### '): doc.add_heading(line[4:],level=2); i+=1; continue
    if line.startswith('#### '): doc.add_heading(line[5:],level=3); i+=1; continue
    if line.startswith('>'):
        p=doc.add_paragraph(); p.paragraph_format.left_indent=Inches(.25); p.paragraph_format.space_after=Pt(8)
        r=p.add_run(line.lstrip('> ').strip().strip('*')); r.italic=True
        sh=OxmlElement('w:shd'); sh.set(qn('w:fill'),'F2F6F7'); p._p.get_or_add_pPr().append(sh)
        i+=1; continue
    if re.match(r'^[-*] ',line): p=doc.add_paragraph(style='List Bullet'); render_inline(p,line[2:]); i+=1; continue
    if re.match(r'^\d+\. ',line): p=doc.add_paragraph(style='List Number'); render_inline(p,re.sub(r'^\d+\. ', '',line)); i+=1; continue
    p=doc.add_paragraph(); render_inline(p,line); i+=1

doc.core_properties.title='Dua Kartu Ide Komparatif: MyRepublic vs SIMinvest'
doc.core_properties.subject='Bahan diskusi use case Martech Hackathon'
doc.core_properties.author='Tim Hackathon — bahan kerja'
doc.save(out)
print(json.dumps({'output':str(out.resolve()),'paragraphs':len(doc.paragraphs),'tables':len(doc.tables),'bytes':out.stat().st_size},ensure_ascii=False))