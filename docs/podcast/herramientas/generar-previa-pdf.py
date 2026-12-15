import sys,re,os
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'generar-manual.py'),encoding='utf8').read()
head=src.split('# ---------- story')[0]
sys.argv=['x',ROOT,'/dev/null']
exec(head)
t=open(os.path.join(ROOT,'docs/podcast/previa/')+'T01-previa-presentacion.md',encoding='utf8').read()
h1=re.search(r'^# (.+)$',t,re.M).group(1); STATE['cur']=h1
story=[NextPageTemplate('normal'),PageBreak(),Marker(h1)]
band=Table([[Paragraph('PREVIA · MARTES 5 DE ENERO DE 2027 · 4:45–5:00',ParagraphStyle('x',parent=S['kicker'],textColor=colors.HexColor('#BFEFF4')))],[Paragraph('Presentación de Adulto Protector',S['h1ep'])]],colWidths=[CW])
band.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),DARK),('LEFTPADDING',(0,0),(-1,-1),12),('TOPPADDING',(0,0),(-1,0),12),('BOTTOMPADDING',(0,-1),(-1,-1),14),('LINEBELOW',(0,-1),(-1,-1),4,TEAL)]))
story+=[band,Spacer(1,10),Paragraph('FICHA DEL EPISODIO',S['kicker'])]+md(t,skip_h1=True)
story+=[PageBreak(),Paragraph('HOJAS DE CONTROL · PREVIA',S['kicker'])]
story+=checklist('Antes de grabar',[('Nombre y presentación de una línea del presentador completados','Guion'),('Revisión SOS Infante aprobada','Cuenta'),('Cifras verificadas contra los casos fuente','Guion')])
story+=checklist('Grabación, edición y publicación',[('Grabado, editado y masterizado a −16 LUFS','Audio'),('Cues de identidad sonora en su lugar','Audio'),('Publicado como bonus el 5 de enero a las 06:00 + YouTube público','Distribución'),('Pregunta de comunidad y encuesta activas','Comunidad')])
story+=take_log()
doc=Doc(sys.argv_out if False else os.path.join(ROOT,'docs/podcast/previa/')+'Previa-Adulto-Protector-guion.pdf')
doc.build(story); print('ok',doc.page)
