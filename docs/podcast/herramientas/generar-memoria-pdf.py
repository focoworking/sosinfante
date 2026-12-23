"""Convierte una memoria .md del podcast en PDF con el estilo del manual.
Uso: python3 generar-memoria-pdf.py <memoria.md> <salida.pdf>"""
import sys, re, os
md_in, pdf_out = sys.argv[1], sys.argv[2]
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'generar-manual.py'), encoding='utf8').read()
sys.argv = ['x', ROOT, '/dev/null']
exec(src.split('# ---------- story')[0])
t = open(md_in, encoding='utf8').read()
h1 = re.search(r'^# (.+)$', t, re.M).group(1)
STATE['cur'] = 'Memoria de producción · video piloto'
story = [Marker(h1)]
band = Table([[Paragraph('MEMORIA DE PRODUCCIÓN · FOCOW PARA SOS INFANTE', ParagraphStyle('x', parent=S['kicker'], textColor=colors.HexColor('#BFEFF4')))],
              [Paragraph(esc(h1.split('·', 1)[1].strip() if '·' in h1 else h1), S['h1ep'])]], colWidths=[CW])
band.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), DARK), ('LEFTPADDING', (0, 0), (-1, -1), 12),
                          ('TOPPADDING', (0, 0), (-1, 0), 12), ('BOTTOMPADDING', (0, -1), (-1, -1), 14), ('LINEBELOW', (0, -1), (-1, -1), 4, TEAL)]))
story += [band, Spacer(1, 10)] + md(t, skip_h1=True)
doc = Doc(pdf_out)
doc.pageTemplates = [pt for pt in doc.pageTemplates if pt.id == 'normal']
doc.build(story)
print('ok', doc.page)
