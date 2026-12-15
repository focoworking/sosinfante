import json, re, sys, os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
                                PageBreak, NextPageTemplate, KeepTogether, Flowable, CondPageBreak)
from reportlab.platypus.tableofcontents import TableOfContents

ROOT = sys.argv[1]; OUT = sys.argv[2]
P = os.path.join(ROOT, 'docs/podcast')

F = '/usr/share/fonts/truetype/crosextra/'
pdfmetrics.registerFont(TTFont('Sans', F + 'Carlito-Regular.ttf'))
pdfmetrics.registerFont(TTFont('Sans-B', F + 'Carlito-Bold.ttf'))
pdfmetrics.registerFont(TTFont('Sans-I', F + 'Carlito-Italic.ttf'))
pdfmetrics.registerFont(TTFont('Sans-BI', F + 'Carlito-BoldItalic.ttf'))
pdfmetrics.registerFont(TTFont('Serif', F + 'Caladea-Regular.ttf'))
pdfmetrics.registerFont(TTFont('Serif-B', F + 'Caladea-Bold.ttf'))
pdfmetrics.registerFont(TTFont('Serif-I', F + 'Caladea-Italic.ttf'))
pdfmetrics.registerFont(TTFont('Serif-BI', F + 'Caladea-BoldItalic.ttf'))
pdfmetrics.registerFont(TTFont('Mono', '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'))
registerFontFamily('Sans', normal='Sans', bold='Sans-B', italic='Sans-I', boldItalic='Sans-BI')
registerFontFamily('Serif', normal='Serif', bold='Serif-B', italic='Serif-I', boldItalic='Serif-BI')

TEAL = colors.HexColor('#1EB5C4'); DARK = colors.HexColor('#0F2A33'); INK = colors.HexColor('#1F2A30')
MUTED = colors.HexColor('#5B6B72'); TINT = colors.HexColor('#E6F6F8'); LINE = colors.HexColor('#C9DDE1')
WARN = colors.HexColor('#FFF4E0'); WARNB = colors.HexColor('#E0A030'); CUE = colors.HexColor('#F1F3F4')

S = {}
S['body'] = ParagraphStyle('body', fontName='Sans', fontSize=10, leading=14, textColor=INK, spaceAfter=5)
S['small'] = ParagraphStyle('small', parent=S['body'], fontSize=8.5, leading=11.5, spaceAfter=0)
S['cell'] = ParagraphStyle('cell', parent=S['body'], fontSize=9, leading=12, spaceAfter=0)
S['cellh'] = ParagraphStyle('cellh', parent=S['cell'], fontName='Sans-B', textColor=colors.white)
S['h1'] = ParagraphStyle('h1', fontName='Sans-B', fontSize=24, leading=28, textColor=DARK, spaceAfter=10)
S['h1ep'] = ParagraphStyle('h1ep', parent=S['h1'], fontSize=22, leading=26, textColor=colors.white)
S['kicker'] = ParagraphStyle('kicker', fontName='Sans-B', fontSize=9, leading=12, textColor=TEAL, spaceAfter=2)
S['h2'] = ParagraphStyle('h2', fontName='Sans-B', fontSize=14, leading=18, textColor=DARK, spaceBefore=12, spaceAfter=6)
S['h3'] = ParagraphStyle('h3', fontName='Sans-B', fontSize=11.5, leading=15, textColor=TEAL, spaceBefore=8, spaceAfter=4)
S['bullet'] = ParagraphStyle('bullet', parent=S['body'], leftIndent=14, bulletIndent=3, spaceAfter=2)
S['code'] = ParagraphStyle('code', fontName='Mono', fontSize=8.5, leading=12, textColor=INK)
S['quote'] = ParagraphStyle('quote', parent=S['body'], fontName='Sans-I', textColor=INK, spaceAfter=0)
# guion
S['g'] = ParagraphStyle('g', fontName='Serif', fontSize=13, leading=20, textColor=colors.black, spaceAfter=8)
S['gb'] = ParagraphStyle('gb', parent=S['g'], leftIndent=18, bulletIndent=4, spaceAfter=4)
S['gh'] = ParagraphStyle('gh', fontName='Sans-B', fontSize=12, leading=16, textColor=TEAL, spaceBefore=14, spaceAfter=6)
S['speaker'] = ParagraphStyle('speaker', fontName='Sans-B', fontSize=9, leading=11, textColor=MUTED, spaceBefore=4, spaceAfter=2)
S['cue'] = ParagraphStyle('cue', fontName='Sans-B', fontSize=9.5, leading=12, textColor=DARK)
S['toc1'] = ParagraphStyle('toc1', fontName='Sans-B', fontSize=11, leading=16, textColor=DARK, leftIndent=0)
S['toc2'] = ParagraphStyle('toc2', fontName='Sans', fontSize=10, leading=14, textColor=INK, leftIndent=14)

W, H = A4
LM = RM = 20 * mm; TM = 22 * mm; BM = 20 * mm
CW = W - LM - RM

STATE = {'ep': ''}

class Marker(Flowable):
    def __init__(self, text): super().__init__(); self.text = text; self.width = self.height = 0
    def wrap(self, *a): return 0, 0
    def draw(self): STATE['ep'] = self.text

def esc(t): return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

def inline(t):
    t = esc(t)
    t = re.sub(r'`([^`]+)`', r'<font face="Mono" size="8.5">\1</font>', t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<i>\1</i>', t)
    t = re.sub(r'https://www\.sosinfante\.org(/[^\s<·|)]*)?', lambda m: 'sosinfante.org' + (m.group(1) or ''), t)
    return t

def box(flow, bg, border=None, pad=8):
    t = Table([[flow]], colWidths=[CW])
    st = [('BACKGROUND', (0, 0), (-1, -1), bg), ('LEFTPADDING', (0, 0), (-1, -1), pad), ('RIGHTPADDING', (0, 0), (-1, -1), pad),
          ('TOPPADDING', (0, 0), (-1, -1), pad), ('BOTTOMPADDING', (0, 0), (-1, -1), pad)]
    if border: st.append(('LINEBEFORE', (0, 0), (0, -1), 3, border))
    t.setStyle(TableStyle(st)); return t

def mdtable(rows, widths=None):
    head, body = rows[0], rows[1:]
    n = len(head)
    if not widths:
        lens = [max(len(r[i]) if i < len(r) else 0 for r in rows) for i in range(n)]
        tot = sum(min(l, 70) + 8 for l in lens)
        widths = [CW * (min(l, 70) + 8) / tot for l in lens]
    data = [[Paragraph(inline(c), S['cellh']) for c in head]] + [[Paragraph(inline(r[i] if i < len(r) else ''), S['cell']) for i in range(n)] for r in body]
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), DARK), ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                           ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, TINT]), ('LINEBELOW', (0, 0), (-1, -1), 0.4, LINE),
                           ('LEFTPADDING', (0, 0), (-1, -1), 5), ('RIGHTPADDING', (0, 0), (-1, -1), 5),
                           ('TOPPADDING', (0, 0), (-1, -1), 4), ('BOTTOMPADDING', (0, 0), (-1, -1), 4)]))
    return t

def md(text, guion=False, skip_h1=False, toc_h2=False):
    out = []; lines = text.split('\n'); i = 0
    in_guion = guion
    while i < len(lines):
        l = lines[i]; s = l.strip()
        if s.startswith('```'):
            j = i + 1; code = []
            while j < len(lines) and not lines[j].strip().startswith('```'): code.append(lines[j]); j += 1
            out.append(box(Paragraph('<br/>'.join(esc(c) for c in code), S['code']), CUE, pad=7)); out.append(Spacer(1, 6))
            i = j + 1; continue
        if s.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                r = [c.strip() for c in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r':?-+:?', c) for c in r): rows.append(r)
                i += 1
            if len(rows[0]) == 2 and rows[0][0] == 'Campo':
                out.append(mdtable(rows, [CW * 0.27, CW * 0.73]))
            else:
                out.append(mdtable(rows))
            out.append(Spacer(1, 8)); continue
        if s.startswith('>'):
            q = []
            while i < len(lines) and lines[i].strip().startswith('>'):
                q.append(lines[i].strip()[1:].strip()); i += 1
            paras = [Paragraph(inline(x), S['quote']) for x in ' \n'.join(q).split('\n \n') if x.strip()]
            alert = 'protocolo' in ' '.join(q).lower()
            out.append(box(paras if len(paras) > 1 else paras[0], WARN if alert else TINT, WARNB if alert else TEAL)); out.append(Spacer(1, 8)); continue
        if s.startswith('# '):
            if not skip_h1: out.append(Paragraph(inline(s[2:]), S['h1']))
            i += 1; continue
        if s.startswith('## '):
            title = s[3:]
            if title == 'Guion':
                in_guion = True
                out.append(PageBreak())
                out.append(Paragraph('GUION DE LOCUCIÓN', S['kicker']))
                out.append(Paragraph(esc(STATE.get('cur', '')), S['h2']))
                out.append(Paragraph('Lectura natural, unas 140 palabras por minuto. <b>Negrita</b> = énfasis. '
                                     'Las cajas grises son indicaciones de producción: no se leen al aire.', S['small']))
                out.append(Spacer(1, 10))
            else:
                p = Paragraph(inline(title), S['h2'])
                if toc_h2: p._toc = (1, title)
                out.append(CondPageBreak(60)); out.append(p)
            i += 1; continue
        if s.startswith('### '):
            out.append(CondPageBreak(70 if in_guion else 50))
            out.append(Paragraph(inline(s[4:]), S['gh'] if in_guion else S['h3'])); i += 1; continue
        if s == '---':
            if in_guion: out.append(Spacer(1, 6))
            i += 1; continue
        m = re.match(r'^(\s*)([-*]|\d+\.)\s+(.*)', l)
        if m:
            bullet = '•' if m.group(2) in '-*' else m.group(2)
            st = S['gb'] if in_guion else S['bullet']
            out.append(Paragraph(inline(m.group(3)), st, bulletText=bullet)); i += 1; continue
        if not s: i += 1; continue
        # paragraph: join following non-empty plain lines
        para = [s]; j = i + 1
        while j < len(lines) and lines[j].strip() and not re.match(r'^(\s*)([-*]|\d+\.)\s|^[#|>`]', lines[j].strip()) and not (not in_guion and lines[j].strip().startswith('**')):
            para.append(lines[j].strip()); j += 1
        text = ' '.join(para); i = j
        if in_guion:
            cm = re.fullmatch(r'\*\*\[(.+?)\]\*\*(.*)', text)
            if cm:
                out.append(box(Paragraph('▸ ' + inline(cm.group(1)), S['cue']), CUE, pad=5)); out.append(Spacer(1, 6))
                if cm.group(2).strip(): out.append(Paragraph('VOZ', S['speaker'])); out.append(Paragraph(inline(cm.group(2).strip()), S['g']))
                continue
            sm = re.match(r'^\*\*(VOZ[^*]*):\*\*\s*(.*)', text)
            if sm:
                out.append(Paragraph(esc(sm.group(1)), S['speaker']))
                if sm.group(2): out.append(Paragraph(inline(sm.group(2)), S['g']))
                continue
            if text.startswith('**Fuentes:**'):
                out.append(Paragraph(inline(text), S['small'])); continue
            out.append(Paragraph(inline(text), S['g']))
        else:
            out.append(Paragraph(inline(text), S['body']))
    return out

def checklist(title, items, cols=('Hecho', 'Tarea', 'Responsable', 'Fecha')):
    data = [[Paragraph(c, S['cellh']) for c in cols]]
    for it, who in items:
        data.append(['', Paragraph(inline(it), S['cell']), Paragraph(who, S['cell']), ''])
    t = Table(data, colWidths=[14 * mm, CW - 14 * mm - 34 * mm - 24 * mm, 34 * mm, 24 * mm], repeatRows=1)
    st = [('BACKGROUND', (0, 0), (-1, 0), DARK), ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'), ('LINEBELOW', (0, 0), (-1, -1), 0.4, LINE),
          ('TOPPADDING', (0, 0), (-1, -1), 5), ('BOTTOMPADDING', (0, 0), (-1, -1), 5)]
    t.setStyle(TableStyle(st))
    return [Paragraph(title, S['h3']), CheckCol(t)]

class CheckCol(Flowable):
    """Table wrapper that draws empty checkboxes in column 0."""
    def __init__(self, t): super().__init__(); self.t = t
    def wrap(self, aw, ah): self.w, self.h = self.t.wrap(aw, ah); return self.w, self.h
    def split(self, aw, ah): return [CheckCol(x) for x in self.t.split(aw, ah)]
    def draw(self):
        self.t.drawOn(self.canv, 0, 0)
        rh = self.t._rowHeights; y = self.h
        for k, h in enumerate(rh):
            y -= h
            if k == 0 and self.t._rowHeights and self.t._cellvalues[0][0] != '': continue
            self.canv.setStrokeColor(DARK); self.canv.setLineWidth(0.8)
            self.canv.rect(5 * mm - 1.5 * mm + 2, y + h / 2 - 2 * mm, 4 * mm, 4 * mm)

def take_log():
    data = [[Paragraph(c, S['cellh']) for c in ('Toma', 'Bloque / capítulo', 'Inicio', 'Fin', 'Notas (ruido, error, repetir)')]]
    for _ in range(12): data.append(['', '', '', '', ''])
    t = Table(data, colWidths=[14 * mm, 46 * mm, 18 * mm, 18 * mm, CW - 96 * mm], rowHeights=[None] + [9 * mm] * 12)
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), DARK), ('GRID', (0, 0), (-1, -1), 0.4, LINE)]))
    return [Paragraph('Registro de grabación', S['h3']), t]

def notes_box(title, h=40 * mm):
    t = Table([[Paragraph(title, S['small'])], ['']], colWidths=[CW], rowHeights=[None, h])
    t.setStyle(TableStyle([('BOX', (0, 0), (-1, -1), 0.6, LINE), ('BACKGROUND', (0, 0), (-1, 0), TINT)]))
    return t

# ---------- page decorations
def cover(c, doc):
    c.saveState()
    c.setFillColor(DARK); c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setFillColor(TEAL); c.rect(0, H - 14 * mm, W, 14 * mm, fill=1, stroke=0)
    c.setFillColor(TEAL); c.circle(W - 40 * mm, H * 0.62, 70 * mm, fill=1, stroke=0)
    c.setFillColor(DARK); c.circle(W - 40 * mm, H * 0.62, 52 * mm, fill=1, stroke=0)
    c.setFillColor(TEAL); c.circle(W - 40 * mm, H * 0.62, 34 * mm, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont('Sans-B', 11); c.drawString(LM, H - 30 * mm, 'MANUAL DE PRODUCCIÓN · USO INTERNO')
    c.setFont('Sans-B', 46); c.drawString(LM, H * 0.40, 'ADULTO')
    c.drawString(LM, H * 0.40 - 50, 'PROTECTOR')
    c.setFillColor(TEAL); c.setFont('Sans-B', 16)
    c.drawString(LM, H * 0.40 - 84, 'Temporada 1 · #TienesQueCreerme')
    c.setFillColor(colors.white); c.setFont('Sans', 12)
    c.drawString(LM, H * 0.40 - 108, 'Previa + tráiler + 12 episodios · guiones, fichas, metadatos y hojas de control')
    c.setFont('Sans', 10); c.setFillColor(colors.HexColor('#9FC9D0'))
    c.drawString(LM, 30 * mm, 'El podcast de SOS Infante')
    c.setFillColor(colors.white); c.setFont('Sans-B', 12)
    c.drawString(LM, 22 * mm, 'Producción integral: Focow')
    c.setFont('Sans', 9); c.setFillColor(colors.HexColor('#9FC9D0'))
    c.drawRightString(W - RM, 22 * mm, 'Diciembre 2026 · v2')
    c.restoreState()

def normal(c, doc):
    c.saveState()
    c.setFillColor(TEAL); c.rect(0, H - 6 * mm, W, 6 * mm, fill=1, stroke=0)
    c.setFont('Sans-B', 8); c.setFillColor(DARK)
    c.drawString(LM, H - 13 * mm, 'ADULTO PROTECTOR · MANUAL DE PRODUCCIÓN T01')
    c.setFont('Sans', 8); c.setFillColor(MUTED)
    if STATE['ep']: c.drawRightString(W - RM, H - 13 * mm, STATE['ep'])
    c.setStrokeColor(LINE); c.setLineWidth(0.5); c.line(LM, 14 * mm, W - RM, 14 * mm)
    c.drawString(LM, 9 * mm, 'Producción Focow para SOS Infante · Documento interno: no distribuir guiones antes de su publicación')
    c.setFont('Sans-B', 9); c.setFillColor(DARK); c.drawRightString(W - RM, 9 * mm, str(doc.page))
    c.restoreState()

class Doc(BaseDocTemplate):
    def __init__(self, fn, **kw):
        super().__init__(fn, pagesize=A4, leftMargin=LM, rightMargin=RM, topMargin=TM, bottomMargin=BM,
                         title='Adulto Protector — Manual de producción T01', author='Focow para SOS Infante',
                         subject='Podcast Adulto Protector, temporada 1', creator='Focow', **kw)
        fr = Frame(LM, BM, CW, H - TM - BM, id='f')
        self.addPageTemplates([PageTemplate('cover', [Frame(LM, BM, CW, H - TM - BM)], onPage=cover),
                               PageTemplate('normal', [fr], onPageEnd=normal)])
    def handle_documentBegin(self):
        STATE['ep'] = ''
        super().handle_documentBegin()
    def afterFlowable(self, f):
        if hasattr(f, '_toc'):
            lvl, txt = f._toc
            key = 'k%d' % id(f)
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(txt, key, level=lvl)
            self.notify('TOCEntry', (lvl, txt, self.page, key))

def H1(txt, kicker=None):
    p = Paragraph(esc(txt), S['h1']); p._toc = (0, txt)
    r = [PageBreak(), Marker(txt)]
    if kicker: r.append(Paragraph(kicker, S['kicker']))
    r.append(p); return r

def read(n): return open(os.path.join(P, n), encoding='utf8').read()

# ---------- story
data = json.load(open(os.path.join(P, 'episodios.json'), encoding='utf8'))
eps = data['episodios']
story = [NextPageTemplate('normal'), Spacer(1, 1)]

# TOC
toc = TableOfContents(); toc.levelStyles = [S['toc1'], S['toc2']]; toc.dotsMinLevel = 0
story += [PageBreak(), Marker('Índice'), Paragraph('Índice', S['h1']), toc]

# 1 Cómo usar
story += H1('Cómo usar este manual', 'SECCIÓN 1')
story += md('''Este documento contiene **todo lo necesario para producir la previa, el tráiler y los 12 episodios** de la temporada 1 sin abrir otro archivo: reglas, ficha técnica, flujo de trabajo, cómo publicar y, por cada episodio, su ficha de metadatos, su guion listo para cabina y sus hojas de control.

**Orden de trabajo por episodio:**

1. Leer la ficha del episodio y abrir las páginas de los casos fuente en sosinfante.org.
2. Verificar cada cifra del guion contra la página del caso (organismo y año). Si no coincide, manda la web.
3. Enviar el guion a revisión técnica de SOS Infante (psicología y legal). Anotar cambios en la hoja de notas.
4. Grabar con el guion impreso. Completar el registro de grabación.
5. Editar, mezclar y masterizar con la ficha técnica.
6. Cargar metadatos, capítulos y transcripción, con la sección de publicación como guía.
7. Marcar cada casilla de la hoja de control. **Un episodio sin todas las casillas marcadas no se publica.**

**Convenciones del guion:**''', toc_h2=False)
story.append(mdtable([['Marca', 'Qué significa'],
                      ['Caja gris ▸ [MÚSICA], [CORTINILLA], [PAUSA]', 'Indicación de producción. No se lee al aire.'],
                      ['VOZ:', 'Inicio de un turno de la conducción.'],
                      ['**Negrita** en el guion', 'Énfasis de lectura: bajar el ritmo, marcar la palabra.'],
                      ['[nombre]', 'Nombre de la voz de conducción, aún por definir.'],
                      ['Títulos en turquesa', 'Bloques o capítulos. Coinciden con las marcas de tiempo de la ficha.'],
                      ['[AVISO DE CONTENIDO]', 'Insertar el texto fijo del aviso (sección 2).']], [CW * 0.38, CW * 0.62]))

# 2 Formato
story += H1('Formato fijo del episodio', 'SECCIÓN 2')
story += md('''Todos los episodios siguen la misma estructura. La audiencia aprende el formato y lo recomienda; producción gana velocidad.''')
story.append(mdtable([['Bloque', 'Tiempo aprox.', 'Contenido'],
                      ['Gancho', '0:00–0:40', 'Escena o pregunta. Cama musical suave. Sin datos todavía.'],
                      ['Cortinilla + presentación', '0:40–0:50', '«Soy [nombre] y esto es Adulto Protector, el podcast de SOS Infante.»'],
                      ['Aviso de contenido', '0:50–1:10', 'Texto fijo. En E10, versión reforzada con líneas de ayuda.'],
                      ['Respuesta directa (AEO)', '1:10–2:00', 'La pregunta del episodio, respondida en 40–60 palabras.'],
                      ['El dato', '2:00–5:00', 'Cifra + organismo + año. Siempre igual que en la web.'],
                      ['Qué significa', '5:00–8:00', 'Por qué importa, qué mecanismo revela.'],
                      ['Qué hacer', '8:00–11:00', 'Lista de pasos numerados: la herramienta del episodio.'],
                      ['Pregunta de la semana', '11:00–11:40', 'Invitación a responder en Spotify / YouTube.'],
                      ['Cierre fijo', '11:40–12:30', 'Dónde están las fuentes, compartir, emergencias, crédito Focow.']],
                     [CW * 0.27, CW * 0.17, CW * 0.56]))
txt = read('salvaguarda-y-produccion.md')
aviso = txt.split('## 3.')[1].split('## 4.')[0]; cierre = txt.split('## 4.')[1].split('## 5.')[0]
story += md('### Texto fijo del aviso de contenido' + aviso.split('\n', 1)[1])
story += md('### Texto fijo del cierre' + cierre.split('\n', 1)[1])

# 3 Salvaguarda
story += H1('Salvaguarda editorial', 'SECCIÓN 3')
story += md('## Reglas no negociables' + txt.split('## 1. Reglas editoriales (no negociables)')[1].split('## 3.')[0].replace('## 2. Protocolo de comunidad', '## Protocolo de comunidad'))

# 4 Técnica
story += H1('Ficha técnica y grabación', 'SECCIÓN 4')
story += md('## Parámetros de audio' + txt.split('## 5. Ficha técnica de audio')[1].split('## 6.')[0])
story += md('''## Equipo y sala

- **Micrófono dinámico** cardioide (rechaza la sala mejor que uno de condensador) a 5–10 cm de la boca, con filtro antipop.
- **Interfaz o grabador** a 48 kHz / 24 bit. Ganancia con picos de voz entre −12 y −6 dBFS.
- **Auriculares cerrados** para la voz y para dirección.
- **Sala:** la más pequeña y con más tela posible (cortinas, sofá, ropa). Apagar aire acondicionado, nevera cercana y notificaciones.
- **Voz experta en remoto:** que grabe en local en su teléfono o computador (doble terminal) además de la llamada. Se sincroniza en edición.

## Antes de pulsar grabar

- Guion impreso, páginas numeradas, sin grapa (pasan sin ruido).
- Agua a temperatura ambiente. Nada de lácteos antes de grabar.
- 30 segundos de **silencio de sala** al inicio (sirve para la limpieza de ruido).
- Leer en voz alta las cifras difíciles antes: 86.962 · 52.051 · 4,15 % · 1.388 · 20.913.
- Un error = pausa de 3 segundos, chasquido de dedos (marca visible en la onda) y repetir la frase completa.

## Postproducción (orden)

1. Limpiar: quitar errores, respiraciones excesivas y silencios largos (> 1,2 s).
2. Reducción de ruido suave usando el silencio de sala. Enhance Speech solo si la sala falló.
3. EQ (pasa altos ~80 Hz), de-esser, compresión ligera (2:1–3:1).
4. Música: cortinilla y cama en gancho y cierre, −18 a −22 dB bajo la voz.
5. Masterizar a −16 LUFS integrados (estéreo) o −19 LUFS (mono), pico real ≤ −1 dBTP.
6. Exportar WAV máster y MP3 de publicación. Escribir etiquetas ID3 y arte embebido.
7. Escuchar completo una vez, de principio a fin, en auriculares y en el altavoz del teléfono.''')

# 5 Publicación
story += H1('Publicación y metadatos', 'SECCIÓN 5')
story += md('''## Spotify for Creators (alojamiento y RSS)

1. Crear el show con la cuenta institucional de SOS Infante (Focow con acceso de administración). Cargar nombre, descripción, categorías, idioma y arte desde la ficha del show (sección 6).
2. **Nuevo episodio** → subir el MP3 máster.
3. Pegar **título** y **descripción** de la ficha del episodio. Debajo de la descripción, pegar los **capítulos** con su marca de tiempo y el bloque de enlaces fijos.
4. Indicar **temporada 1**, **número de episodio** y tipo (tráiler en E00, completo en el resto). Contenido explícito: **no**.
5. Activar transcripción automática; revisarla y corregir nombres propios y cifras.
6. Añadir la **pregunta de la semana** (Q&A) y la **encuesta** de la ficha.
7. Programar la publicación: **martes 06:00, hora de Quito / Miami**.
8. Tras publicar E01: marcarlo como **episodio para empezar** del show.

## YouTube y YouTube Music (por RSS)

1. YouTube Studio → **Contenido → Podcasts → Nuevo podcast → Enviar feed RSS**.
2. Pegar la URL del RSS de Spotify for Creators. YouTube envía un código de verificación al correo propietario del feed: debe ser el correo institucional de SOS Infante.
3. Elegir: subir episodios futuros automáticamente. Visibilidad inicial: **privado**, para revisar antes.
4. Por cada episodio: cambiar el título por el **título YouTube** de la ficha, pegar la descripción larga **con los capítulos** (YouTube no los toma del RSS), añadir etiquetas (palabras clave) y pasar a **público** a la hora de lanzamiento.
5. Publicar el **comentario fijado** con la pregunta de la semana.
6. Reglas: sin anuncios dinámicos en el audio; un audio ya publicado no se reemplaza, se vuelve a subir ese episodio desde el RSS.

## Apple Podcasts, Amazon Music, iVoox

Enviar una sola vez la URL del RSS. Los episodios nuevos llegan solos.

## Etiqueta UTM para todos los enlaces

`?utm_source={spotify|youtube|apple}&utm_medium=podcast&utm_campaign=t01&utm_content=eNN` (NN = número de episodio con dos cifras).''')

# 6 Ficha del show
story += H1('Ficha del show', 'SECCIÓN 6')
story += md(read('metadatos-serie.md'), skip_h1=True)

# 7 Calendario + mapa
story += H1('Calendario y mapa de la temporada', 'SECCIÓN 7')
story.append(Paragraph('Mapa de episodios', S['h2']))
story.append(mdtable([['#', 'Fecha', 'Título', 'Duración']] +
                     [[f"{e['episodio']:02d}", e['fecha'], e['titulo'], e['duracion_objetivo']] for e in eps],
                     [CW * 0.06, CW * 0.14, CW * 0.66, CW * 0.14]))
story += md(read('calendario.md'), skip_h1=True)

# 7b Previa
pv = read('previa/T01-previa-presentacion.md')
STATE['cur'] = 'T01 · Previa — Presentación'
story += H1('Previa · Presentación de Adulto Protector', 'PREVIA · MARTES 5 DE ENERO DE 2027 · 4:45–5:00')
story += [Paragraph('FICHA DE LA PREVIA', S['kicker'])] + md(pv, skip_h1=True)
story += [PageBreak(), Paragraph('HOJAS DE CONTROL · PREVIA', S['kicker'])]
story += checklist('Antes de grabar', [
    ('Nombre y presentación de una línea del presentador completados', 'Guion'),
    ('Revisión técnica SOS Infante aprobada', 'Cuenta'),
    ('Cifras verificadas contra los casos fuente', 'Guion')])
story += checklist('Grabación, edición y publicación', [
    ('Grabado, editado y masterizado a −16 LUFS / ≤ −1 dBTP', 'Audio'),
    ('Cues de identidad sonora en su lugar', 'Audio'),
    ('Publicada como bonus el 5 de enero a las 06:00 + YouTube público', 'Distribución'),
    ('Pregunta de comunidad, encuesta y #TienesQueCreerme activos', 'Comunidad')])
story += [CondPageBreak(110 * mm)] + take_log()

# 8 Episodios
for e in eps:
    t = read(e['archivo'])
    h1 = re.search(r'^# (.+)$', t, re.M).group(1)
    STATE['cur'] = h1
    code = 'T01E%02d' % e['episodio']
    story += [PageBreak(), Marker(h1)]
    band = Table([[Paragraph('EPISODIO %02d · %s · %s' % (e['episodio'], e['fecha'], e['duracion_objetivo']), ParagraphStyle('x', parent=S['kicker'], textColor=colors.HexColor('#BFEFF4')))],
                  [Paragraph(esc(h1.split('·', 1)[1].strip() if '·' in h1 else h1), S['h1ep'])]], colWidths=[CW])
    band.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), DARK), ('LEFTPADDING', (0, 0), (-1, -1), 12),
                              ('TOPPADDING', (0, 0), (-1, 0), 12), ('BOTTOMPADDING', (0, -1), (-1, -1), 14), ('LINEBELOW', (0, -1), (-1, -1), 4, TEAL)]))
    band._toc = (1, h1)
    if e['episodio'] == 0:
        story += [Paragraph('Episodios', S['h1'])]
        story[-1]._toc = (0, 'Episodios: fichas, guiones y control')
        story.append(Spacer(1, 4))
    story += [band, Spacer(1, 10), Paragraph('FICHA DEL EPISODIO', S['kicker'])]
    story += md(t, skip_h1=True)
    # control pages
    story += [PageBreak(), Paragraph('HOJAS DE CONTROL · ' + code, S['kicker']), Paragraph(esc(h1), S['h2'])]
    story += checklist('Preproducción', [
        ('Cifras del guion verificadas contra los casos fuente en sosinfante.org', 'Guion'),
        ('Revisión técnica SOS Infante (psicología / legal) aprobada', 'Cuenta'),
        ('Pronunciación de cifras y nombres propios ensayada', 'Voz'),
    ] + ([('Líneas de ayuda de cada país verificadas esta semana', 'Cuenta')] if e['episodio'] == 10 else []))
    story += checklist('Grabación y edición', [
        ('Grabado con 30 s de silencio de sala', 'Audio'),
        ('Editado: errores, silencios, respiraciones', 'Audio'),
        ('Mezcla con cortinilla y cama musical con licencia', 'Audio'),
        ('Máster a −16 LUFS / ≤ −1 dBTP · WAV + MP3 · ID3 + arte', 'Audio'),
        ('Escucha completa final (auriculares + teléfono)', 'Dirección'),
    ])
    story += checklist('Publicación y comunidad', [
        ('Título, descripción, capítulos y enlaces cargados en Spotify', 'Distribución'),
        ('Transcripción revisada (cifras y nombres)', 'Contenido'),
        ('Pregunta de la semana (Q&A) y encuesta activas', 'Comunidad'),
        ('YouTube: título, descripción con capítulos, etiquetas, público', 'Distribución'),
        ('Comentario fijado en YouTube', 'Comunidad'),
        ('Clips 9:16 con subtítulos y número de emergencias', 'Contenido'),
        ('Moderación diaria L+1 a L+6 e informe semanal', 'Comunidad'),
    ])
    story += [CondPageBreak(110 * mm)] + take_log() + [Spacer(1, 10), notes_box('Notas de revisión SOS Infante / cambios al guion', 32 * mm)]

# Anexo: plantilla
story += H1('Anexo · Plantilla para nuevos episodios', 'ANEXO')
story += md('''Para la temporada 2. Rellenar en este orden y no grabar hasta tener todos los campos.''')
story.append(mdtable([['Campo', 'Valor'],
                      ['Pregunta que responde', 'Lo que la gente busca, en sus palabras'],
                      ['Título (Spotify / Apple)', 'Consulta real + gancho. Máx. ~70 caracteres'],
                      ['Título YouTube', 'Más explícito; número del episodio al final'],
                      ['Casos fuente', 'URLs de sosinfante.org/casos-reales/ con fuente oficial'],
                      ['Dato central', 'Cifra + organismo + año'],
                      ['Herramienta', 'Lista de 3–6 pasos de «qué hacer»'],
                      ['Descripción', '3 frases; gancho en las primeras 20 palabras; sin «En este episodio»'],
                      ['Palabras clave', '6–10, incluidas en título y descripción'],
                      ['Hashtags', '#AdultoProtector + 3–4 temáticos'],
                      ['Pregunta de la semana', 'Personal, fácil de responder, sin pedir datos de un caso'],
                      ['Encuesta', '3–4 opciones'],
                      ['Clips', '4–5 frases de menos de 15 palabras'],
                      ['CTA', 'Una sola página de destino'],
                      ['FAQ web', '3 preguntas con respuesta de 40–60 palabras']], [CW * 0.3, CW * 0.7]))
story += [Spacer(1, 14), notes_box('Ideas de temas para la temporada 2 (desde la comunidad)', 70 * mm)]

doc = Doc(OUT)
doc.multiBuild(story)
print('ok', doc.page)
