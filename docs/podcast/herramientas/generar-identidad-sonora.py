#!/usr/bin/env python3
"""Identidad sonora de «Adulto Protector · SOS Infante». Producción Focow.

Todo el audio es síntesis original (numpy), sin muestras ni loops de terceros:
libre de regalías a nombre de SOS Infante.

Concepto: un LATIDO (Shungo = corazón) + un MOTIVO de cuatro notas que canta
«SOS · In · fan · te» (Re5 · La4 · Re5 · Fa#5): llamada que sube y queda abierta,
protectora y esperanzada. Tonalidad: Re mayor / Si menor relativo.

Uso:  python3 generar-identidad-sonora.py <carpeta_salida>
Requiere: numpy y ffmpeg en el PATH.
"""
import json, os, subprocess, sys
import numpy as np

SR = 48000
OUT = sys.argv[1] if len(sys.argv) > 1 else 'audio'
RNG = np.random.default_rng(2027)


def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
N = {n: i for i, n in enumerate(['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B'])}
def m(name):  # 'F#5' -> midi
    return N[name[:-1]] + 12 * (int(name[-1]) + 1)


def buf(sec): return np.zeros((2, int(SR * sec) + 1))


def place(dst, sig, t, pan=0.0, gain=1.0):
    i = int(t * SR)
    if sig.ndim == 1:
        l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
        sig = np.vstack([sig * l * 1.414, sig * r * 1.414])
    n = min(sig.shape[1], dst.shape[1] - i)
    if n > 0: dst[:, i:i + n] += sig[:, :n] * gain


def env(n, a=0.005, d=1.0, sustain=0.0):
    t = np.arange(n) / SR
    e = np.exp(-t / max(d, 1e-3)) * (1 - sustain) + sustain
    att = np.minimum(1, t / max(a, 1e-4))
    return e * att


def smooth(x, k):
    if k <= 1: return x
    c = np.cumsum(np.concatenate([np.zeros(k), x]))
    return (c[k:] - c[:-k]) / k


# ---------------- instrumentos
def pluck(midi, dur=2.0, bright=0.5, decay=0.996):
    """Cuerda pulsada (Karplus-Strong vectorizado por periodos): guitarra cálida."""
    f = hz(midi); P = int(SR / f); n = int(dur * SR)
    y = np.zeros(n + P + 1)
    burst = RNG.uniform(-1, 1, P)
    burst = smooth(burst, max(1, int(3 - 2 * bright)))[:P] if bright < 1 else burst
    y[:P] = burst
    for s in range(P, n + P, P):
        prev = y[s - P:s + 1]
        seg = decay * 0.5 * (prev[:-1] + prev[1:])
        e = min(s + P, len(y))
        y[s:e] = seg[:e - s]
    y = y[P:P + n]
    y *= env(n, a=0.002, d=dur * 0.9, sustain=0)
    return y / (np.max(np.abs(y)) + 1e-9)


def bell(midi, dur=2.5, soft=1.0):
    """Celesta / vibráfono: parciales con decaimientos distintos."""
    f = hz(midi); n = int(dur * SR); t = np.arange(n) / SR
    parts = [(1, 1.0, dur * 0.55), (2.0, 0.35 * soft, dur * 0.25), (3.0, 0.12 * soft, dur * 0.12), (4.07, 0.06 * soft, 0.15)]
    y = sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t / d) for k, a, d in parts)
    y *= 1 + 0.04 * np.sin(2 * np.pi * 5.2 * t)  # vibrato de amplitud
    y *= np.minimum(1, t / 0.004)
    return y / (np.max(np.abs(y)) + 1e-9)


def keys(midi, dur=3.0):
    """Piano suave."""
    f = hz(midi) ; n = int(dur * SR); t = np.arange(n) / SR
    y = np.zeros(n)
    for k in range(1, 9):
        fk = f * k * (1 + 0.0004 * k * k)
        y += (1 / k ** 1.3) * np.sin(2 * np.pi * fk * t) * np.exp(-t * (0.9 + 0.7 * k) / (dur / 3))
    y *= np.minimum(1, t / 0.006)
    return y / (np.max(np.abs(y)) + 1e-9)


def pad(midis, dur, a=1.2, r=1.5):
    n = int(dur * SR); t = np.arange(n) / SR
    L = np.zeros(n); R = np.zeros(n)
    for mi in midis:
        f = hz(m(mi) if isinstance(mi, str) else mi)
        for det, side in ((-0.11, 0), (0.0, 0.5), (0.13, 1)):
            ph = RNG.uniform(0, 2 * np.pi)
            s = np.sin(2 * np.pi * f * (1 + det / 100) * t + ph) + 0.18 * np.sin(2 * np.pi * 2 * f * (1 + det / 100) * t + ph)
            L += s * (1 - side); R += s * side
    e = np.minimum(1, t / a) * np.minimum(1, (dur - t) / r).clip(0, 1)
    trem = 1 + 0.06 * np.sin(2 * np.pi * 0.23 * t)
    y = np.vstack([L, R]) * e * trem
    return y / (np.max(np.abs(y)) + 1e-9)


def bass(midi, dur):
    f = hz(midi); n = int(dur * SR); t = np.arange(n) / SR
    y = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 2 * f * t)
    y *= np.minimum(1, t / 0.02) * np.exp(-t / (dur * 0.8)) * np.minimum(1, (dur - t) / 0.08).clip(0, 1)
    return y / (np.max(np.abs(y)) + 1e-9)


def thump(f0=58, dur=0.35):
    """Medio latido: golpe grave con caída de tono."""
    n = int(dur * SR); t = np.arange(n) / SR
    f = f0 * (1 + 0.6 * np.exp(-t / 0.03))
    ph = 2 * np.pi * np.cumsum(f) / SR
    body = np.sin(ph) * np.exp(-t / 0.09)
    # armónicos 2x-3x: el latido se percibe también en altavoces de teléfono
    upper = (0.55 * np.sin(2 * ph) + 0.3 * np.sin(3.02 * ph)) * np.exp(-t / 0.045)
    click = RNG.normal(0, 1, n) * np.exp(-t / 0.004) * 0.08
    y = (body + upper + click) * np.minimum(1, t / 0.003)
    return y / (np.max(np.abs(y)) + 1e-9)


def heartbeat(gain=1.0):
    hb = np.zeros(int(0.65 * SR))
    a = thump(60); b = thump(52)
    hb[:len(a)] += a; i = int(0.19 * SR); hb[i:i + len(b)] += 0.7 * b
    return hb * gain


def shaker(dur=0.12):
    n = int(dur * SR); t = np.arange(n) / SR
    x = RNG.normal(0, 1, n); x = x - smooth(x, 6)  # paso alto simple
    return x * np.exp(-t / 0.03) * np.minimum(1, t / 0.008) * 0.5


# ---------------- reverb (convolución FFT)
def make_ir(sec=2.4, dark=8):
    n = int(sec * SR); t = np.arange(n) / SR
    ir = np.vstack([smooth(RNG.normal(0, 1, n), dark), smooth(RNG.normal(0, 1, n), dark)])
    ir *= np.exp(-t / (sec / 6.5)); ir[:, :int(0.012 * SR)] = 0
    return ir / np.sqrt(np.sum(ir ** 2, axis=1, keepdims=True))
IR = make_ir()


def reverb(x, wet=0.22):
    n = x.shape[1] + IR.shape[1]; nf = 1 << (n - 1).bit_length()
    out = np.zeros((2, n))
    for c in range(2):
        out[c] = np.fft.irfft(np.fft.rfft(x[c], nf) * np.fft.rfft(IR[c], nf), nf)[:n]
    dry = np.zeros((2, n)); dry[:, :x.shape[1]] = x
    return dry * (1 - wet) + out * wet * 0.5


def fade(x, fin=0.0, fout=0.0):
    n = x.shape[1]
    if fin: k = int(fin * SR); x[:, :k] *= np.linspace(0, 1, k)
    if fout: k = int(fout * SR); x[:, n - k:] *= np.linspace(1, 0, k) ** 1.5
    return x


def trim(x, sec): return x[:, :int(sec * SR)]


def loopify(x, loop_sec):
    """Envuelve la cola de reverb al inicio: el bucle empalma sin corte."""
    L = int(loop_sec * SR); y = x[:, :L].copy(); tail = x[:, L:]
    k = min(tail.shape[1], L); y[:, :k] += tail[:, :k]
    return y


# ---------------- piezas
MOTIF = ['D5', 'A4', 'D5', 'F#5']  # SOS · In · fan · te
CHORD = {'D': ['D3', 'A3', 'D4', 'F#4'], 'Bm': ['B2', 'F#3', 'B3', 'D4'], 'G': ['G2', 'D3', 'B3', 'D4'],
         'A': ['A2', 'E3', 'A3', 'C#4'], 'Dsus2': ['D3', 'A3', 'E4', 'A4'], 'Asus4': ['A2', 'E3', 'A3', 'D4']}
ROOT = {'D': 'D2', 'Bm': 'B1', 'G': 'G1', 'A': 'A1', 'Dsus2': 'D2', 'Asus4': 'A1'}


def motif(dst, t0, step=0.27, last=2.4, notes=MOTIF, gain=1.0, with_pluck=True):
    for i, nn in enumerate(notes):
        mm = m(nn); d = last if i == len(notes) - 1 else 1.4
        acc = 1.0 if i in (0, len(notes) - 1) else 0.78
        place(dst, bell(mm, d + 0.6) * 0.55 * acc, t0 + i * step, pan=-0.15 + 0.1 * i, gain=gain)
        if with_pluck:
            place(dst, pluck(mm - 12, d, bright=0.7) * 0.45 * acc, t0 + i * step, pan=0.2 - 0.1 * i, gain=gain)
    return t0 + (len(notes) - 1) * step


def audio_logo(version='completo'):
    if version == 'completo':
        x = buf(5.0)
        place(x, heartbeat(0.9), 0.0)
        tl = motif(x, 0.62)
        place(x, pad(CHORD['D'], 3.6, a=0.4, r=1.6) * 0.32, tl - 0.15)
        place(x, bass(m('D2'), 2.6) * 0.5, tl)
        return trim(fade(reverb(x, 0.25), fout=0.6), 4.6)
    if version == 'corto':
        x = buf(3.0)
        place(x, heartbeat(0.7), 0.0)
        tl = motif(x, 0.45, step=0.2, last=1.6)
        place(x, bass(m('D2'), 1.6) * 0.4, tl)
        return trim(fade(reverb(x, 0.22), fout=0.4), 2.8)
    if version == 'firma':  # solo «fan-te»
        x = buf(2.2)
        motif(x, 0.02, step=0.2, last=1.4, notes=['D5', 'F#5'])
        return trim(fade(reverb(x, 0.25), fout=0.4), 2.0)


def arpeggio(dst, chord, t0, beats, beat, gain=0.42, pattern=(0, 2, 3, 1, 2, 3, 1, 3)):
    notes = [m(n) for n in CHORD[chord]]
    for k in range(int(beats * 2)):
        nn = notes[pattern[k % len(pattern)]] + 12
        place(dst, pluck(nn, 1.3, bright=0.55, decay=0.995) * gain * (1.0 if k % 2 == 0 else 0.75), t0 + k * beat / 2,
              pan=0.35 if k % 2 else -0.35)


def cortinilla_apertura():
    bpm = 96; beat = 60 / bpm; x = buf(11.0)
    prog = ['D', 'Bm', 'G', 'A']
    for i, c in enumerate(prog):
        t = i * 2 * beat
        arpeggio(x, c, t, 2, beat)
        place(x, pad(CHORD[c], 2 * beat + 0.8, a=0.15, r=0.6) * 0.22, t)
        place(x, bass(m(ROOT[c]), 2 * beat) * 0.42, t)
        for k in range(4): place(x, shaker(), t + k * beat / 2 + beat / 4, pan=0.5, gain=0.18)
    t_logo = 8 * beat
    place(x, heartbeat(0.8), t_logo - 0.6)
    tl = motif(x, t_logo, step=0.25)
    place(x, pad(CHORD['D'], 3.4, a=0.3, r=1.4) * 0.3, tl - 0.1)
    place(x, bass(m('D2'), 2.4) * 0.45, tl)
    return trim(fade(reverb(x, 0.2), fout=0.8), 9.6)


def cama_gancho(cycles=4):
    """Contemplativa, Si menor, 70 bpm: para la escena del gancho. Bucle sin corte."""
    bpm = 70; beat = 60 / bpm; bar = 4 * beat; prog = ['Bm', 'G', 'D', 'A']
    loop = cycles * len(prog) * bar; x = buf(loop + 4)
    mel = {'Bm': ['F#5', 'D5', 'B4', 'C#5'], 'G': ['D5', 'B4', 'G4', 'A4'], 'D': ['A4', 'F#4', 'D5', 'E5'], 'A': ['C#5', 'E5', 'A4', 'E4']}
    for cyc in range(cycles):
        for i, c in enumerate(prog):
            t = (cyc * len(prog) + i) * bar
            place(x, pad(CHORD[c], bar + 1.2, a=0.9, r=1.0) * 0.30, t)
            place(x, bass(m(ROOT[c]) + 12, bar) * 0.22, t)
            place(x, heartbeat(0.35), t)
            seq = mel[c]
            hits = [0, 1.5, 2.5] if (cyc + i) % 2 == 0 else [0.5, 2, 3]
            for k, h in enumerate(hits):
                place(x, keys(m(seq[(k + cyc) % 4]), 2.6) * 0.22, t + h * beat, pan=RNG.uniform(-0.4, 0.4))
    y = reverb(x, 0.3)
    return loopify(y, loop)


def cama_cierre(cycles=6):
    """Cálida, Re mayor, 92 bpm: para «qué hacer», cierre y promos. Bucle sin corte."""
    bpm = 92; beat = 60 / bpm; bar = 4 * beat; prog = ['D', 'A', 'Bm', 'G']
    loop = cycles * len(prog) * bar; x = buf(loop + 4)
    for cyc in range(cycles):
        for i, c in enumerate(prog):
            t = (cyc * len(prog) + i) * bar
            arpeggio(x, c, t, 4, beat, gain=0.34)
            place(x, pad(CHORD[c], bar + 0.8, a=0.4, r=0.7) * 0.2, t)
            place(x, bass(m(ROOT[c]), beat * 1.8) * 0.38, t)
            place(x, bass(m(ROOT[c]), beat * 1.6) * 0.28, t + 2 * beat)
            for k in range(8): place(x, shaker(), t + k * beat / 2 + beat / 4, pan=0.45, gain=0.13 if k % 2 else 0.09)
    y = reverb(x, 0.2)
    return loopify(y, loop)


def colchon_aviso(sec=32):
    """Neutro, sin pulso, para el aviso de contenido y momentos delicados (E08)."""
    x = buf(sec + 4); seg = sec / 2
    place(x, pad(CHORD['Dsus2'], seg + 2, a=3, r=3) * 0.3, 0)
    place(x, pad(CHORD['Asus4'], seg + 2, a=3, r=3) * 0.3, seg - 1)
    place(x, pad(CHORD['Dsus2'], 4, a=1.5, r=2) * 0.3, sec - 1)
    return loopify(reverb(x, 0.35), sec)


def separador():
    x = buf(2.2); motif(x, 0.02, step=0.18, last=1.3, notes=['A4', 'D5'], gain=0.8)
    return trim(fade(reverb(x, 0.25), fout=0.4), 2.0)


def stinger_dato():
    x = buf(2.2); place(x, heartbeat(0.9), 0); place(x, bell(m('A5'), 1.6) * 0.5, 0.42)
    return trim(fade(reverb(x, 0.25), fout=0.4), 2.0)


def stinger_que_hacer():
    x = buf(2.8)
    for i, nn in enumerate(['D4', 'F#4', 'A4', 'D5']):
        place(x, pluck(m(nn), 1.4, bright=0.7) * 0.5, i * 0.11, pan=-0.3 + 0.2 * i)
    place(x, bell(m('F#5'), 2.0) * 0.55, 0.46); place(x, bass(m('D2'), 1.4) * 0.35, 0.46)
    return trim(fade(reverb(x, 0.22), fout=0.5), 2.6)


def stinger_pregunta():
    x = buf(3.0); tl = motif(x, 0.02, step=0.24, last=1.8, notes=['D5', 'A4', 'D5', 'E5'])
    place(x, pad(CHORD['Asus4'], 2.2, a=0.3, r=1.0) * 0.25, tl - 0.1)
    return trim(fade(reverb(x, 0.28), fout=0.5), 2.8)


def outro(sec=26):
    bed = cama_cierre(cycles=3)
    x = buf(sec + 1); n = min(bed.shape[1], x.shape[1]); x[:, :n] += bed[:, :n] * 0.9
    end = sec - 5.0
    x[:, int((end - 2) * SR):] *= np.linspace(1, 0.25, x.shape[1] - int((end - 2) * SR))
    lg = audio_logo('completo'); place(x, lg, end - 0.6, gain=1.1)
    return trim(fade(x, fin=0.3, fout=1.0), sec)


def promo(sec):
    bed = cama_cierre(cycles=3)
    x = buf(sec + 1); n = min(bed.shape[1], x.shape[1]); x[:, :n] += bed[:, :n] * 0.85
    end = sec - 4.4; k = int((end - 1.5) * SR)
    x[:, k:] *= np.linspace(1, 0.15, x.shape[1] - k)
    place(x, audio_logo('completo'), end - 0.6, gain=1.1)
    return trim(fade(x, fin=0.2, fout=0.8), sec)


# ---------------- exportación
def render(x, name, target, folder, loop=False):
    d = os.path.join(OUT, folder); os.makedirs(d, exist_ok=True)
    x = x / (np.max(np.abs(x)) + 1e-9) * 0.7
    raw = x.T.astype(np.float32).tobytes()
    base = ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', 'pipe:0']
    meas = subprocess.run([a if a != 'error' else 'info' for a in base] + ['-af', f'loudnorm=I={target}:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'],
                          input=raw, capture_output=True).stderr.decode()
    js = json.loads(meas[meas.rfind('{'):])
    af = (f"loudnorm=I={target}:TP=-1.5:LRA=11:linear=true:measured_I={js['input_i']}:measured_TP={js['input_tp']}:"
          f"measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']},aresample={SR}")
    meta = ['-metadata', f'title={name}', '-metadata', 'artist=SOS Infante', '-metadata', 'album=Adulto Protector · Identidad sonora',
            '-metadata', 'copyright=© 2027 SOS Infante. Producido por Focow. Libre de regalías para uso de SOS Infante.',
            '-metadata', 'comment=Síntesis original Focow']
    subprocess.run(base + ['-af', af, '-c:a', 'flac', '-sample_fmt', 's32', '-bits_per_raw_sample', '24'] + meta +
                   ['-y', os.path.join(d, name + '.flac')], input=raw, check=True)
    subprocess.run(base + ['-af', af, '-c:a', 'libmp3lame', '-b:a', '320k'] + meta + ['-y', os.path.join(d, name + '.mp3')], input=raw, check=True)
    dur = x.shape[1] / SR
    print(f'{folder}/{name}: {dur:.2f} s → {target} LUFS{" (bucle)" if loop else ""}')
    return {'archivo': f'{folder}/{name}', 'duracion_s': round(dur, 2), 'lufs': target, 'bucle': loop}


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); inv = []
    inv.append(render(audio_logo('completo'), 'audio-logo-completo', -16, '01-audio-logo'))
    inv.append(render(audio_logo('corto'), 'audio-logo-corto', -16, '01-audio-logo'))
    inv.append(render(audio_logo('firma'), 'audio-logo-firma', -17, '01-audio-logo'))
    inv.append(render(cortinilla_apertura(), 'cortinilla-apertura', -16, '02-cortinillas'))
    inv.append(render(outro(), 'cortina-cierre-creditos', -18, '02-cortinillas'))
    inv.append(render(cama_gancho(), 'cama-gancho-si-menor-70bpm', -20, '03-camas', loop=True))
    inv.append(render(cama_cierre(), 'cama-cierre-re-mayor-92bpm', -20, '03-camas', loop=True))
    inv.append(render(colchon_aviso(), 'colchon-aviso-y-temas-delicados', -24, '03-camas', loop=True))
    inv.append(render(separador(), 'separador-bloque', -19, '04-separadores'))
    inv.append(render(stinger_dato(), 'stinger-el-dato', -19, '04-separadores'))
    inv.append(render(stinger_que_hacer(), 'stinger-que-hacer', -18, '04-separadores'))
    inv.append(render(stinger_pregunta(), 'stinger-pregunta-de-la-semana', -18, '04-separadores'))
    inv.append(render(promo(30), 'cama-promo-30s', -16, '05-promos'))
    inv.append(render(promo(15), 'cama-promo-15s', -16, '05-promos'))
    json.dump(inv, open(os.path.join(OUT, 'inventario.json'), 'w'), ensure_ascii=False, indent=2)
