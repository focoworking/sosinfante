#!/usr/bin/env python3
"""Maqueta del mapa sonoro de un episodio de «Adulto Protector» (sin voz).

Monta las piezas de la identidad sonora en el orden y con los niveles del episodio,
con huecos marcados donde entra la locución. Genera:
  - maqueta-mapa-sonoro-episodio.mp3
  - maqueta-marcas-audacity.txt (pista de etiquetas: Archivo → Importar → Etiquetas)
Los bloques de voz están acortados: en el episodio real duran lo que dure la lectura.
Uso: python3 generar-maqueta.py <carpeta audio>
"""
import os, subprocess, sys
import numpy as np

SR = 48000
A = sys.argv[1] if len(sys.argv) > 1 else 'audio'


def load(rel):
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', os.path.join(A, rel + '.flac'), '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).T.copy()


def db(g): return 10 ** (g / 20)


def loop_to(x, sec):
    n = int(sec * SR); reps = -(-n // x.shape[1])
    return np.tile(x, reps)[:, :n]


def fade(x, fi=0.0, fo=0.0):
    if fi: k = int(fi * SR); x[:, :k] *= np.linspace(0, 1, k)
    if fo: k = int(fo * SR); x[:, -k:] *= np.linspace(1, 0, k)
    return x


T = 0.0; MIX = np.zeros((2, SR * 200)); LABELS = []


def add(x, t, gain_db=0.0):
    i = int(t * SR); MIX[:, i:i + x.shape[1]] += x * db(gain_db)


def label(t0, t1, txt): LABELS.append((t0, t1, txt))


logo = load('01-audio-logo/audio-logo-completo'); cort = load('02-cortinillas/cortinilla-apertura')
gancho = load('03-camas/cama-gancho-si-menor-70bpm'); cierre = load('03-camas/cama-cierre-re-mayor-92bpm')
aviso = load('03-camas/colchon-aviso-y-temas-delicados'); sep = load('04-separadores/separador-bloque')
dato = load('04-separadores/stinger-el-dato'); qh = load('04-separadores/stinger-que-hacer')
preg = load('04-separadores/stinger-pregunta-de-la-semana'); outro = load('02-cortinillas/cortina-cierre-creditos')

# 1. Gancho: cama a -6 dB (bajo voz quedaría ~-26 LUFS)
g = fade(loop_to(gancho, 24), 1.5, 3.0); add(g, T, -6)
label(T + 1.0, T + 21, 'VOZ · GANCHO (escena o pregunta, 30–40 s reales) sobre cama-gancho a −22/−26 LUFS'); T += 22.5
# 2. Audio logo + cortinilla
add(logo, T, -1); label(T, T + 4.6, 'AUDIO LOGO completo (latido + SOS·In·fan·te)'); T += 4.0
add(cort, T); label(T + 5.0, T + 9.6, 'VOZ · «Soy [nombre] y esto es Adulto Protector, el podcast de SOS Infante» sobre la cola'); T += 9.6
# 3. Aviso de contenido
a = fade(loop_to(aviso, 16), 1.0, 2.5); add(a, T, -2); label(T + 0.5, T + 15, 'VOZ · AVISO DE CONTENIDO (texto fijo) sobre colchón-aviso'); T += 16
# 4. Respuesta directa (voz seca)
label(T, T + 8, 'VOZ SECA · respuesta directa en 40–60 palabras (sin música)'); T += 8
# 5. El dato
add(dato, T); label(T, T + 2, 'STINGER · el dato'); T += 2.2
label(T, T + 10, 'VOZ SECA · el dato (cifra + organismo + año)'); T += 10
add(sep, T); label(T, T + 2, 'SEPARADOR · cambio de bloque'); T += 2.2
label(T, T + 10, 'VOZ SECA · qué significa'); T += 10
# 6. Qué hacer: stinger + cama de cierre muy baja
add(qh, T); label(T, T + 2.6, 'STINGER · qué hacer'); T += 2.4
c = fade(loop_to(cierre, 18), 2.0, 3.0); add(c, T, -10)
label(T, T + 18, 'VOZ · lista de pasos sobre cama-cierre a −28/−30 LUFS (opcional; seco si el tema es delicado)'); T += 18
# 7. Pregunta de la semana
add(preg, T); label(T, T + 2.8, 'STINGER · pregunta de la semana'); T += 2.6
label(T, T + 9, 'VOZ SECA · pregunta de la semana + invitación a responder'); T += 9.5
# 8. Cierre + créditos
add(outro, T); label(T, T + 20, 'VOZ · cierre fijo (fuentes, compartir, emergencias, crédito Focow) sobre cortina-cierre'); label(T + 20.5, T + 26, 'AUDIO LOGO final'); T += 26

mix = MIX[:, :int((T + 0.5) * SR)]
mix = mix / (np.max(np.abs(mix)) + 1e-9) * 0.85
out = os.path.join(A, '06-maqueta'); os.makedirs(out, exist_ok=True)
subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', 'pipe:0',
                '-af', 'loudnorm=I=-18:TP=-1.5', '-ar', str(SR), '-c:a', 'libmp3lame', '-b:a', '192k',
                '-metadata', 'title=Maqueta mapa sonoro episodio', '-metadata', 'artist=SOS Infante · Focow',
                '-y', os.path.join(out, 'maqueta-mapa-sonoro-episodio.mp3')], input=mix.T.astype(np.float32).tobytes(), check=True)
with open(os.path.join(out, 'maqueta-marcas-audacity.txt'), 'w', encoding='utf8') as f:
    for t0, t1, txt in LABELS: f.write(f'{t0:.3f}\t{t1:.3f}\t{txt}\n')
print(f'maqueta: {T:.1f} s, {len(LABELS)} marcas')
