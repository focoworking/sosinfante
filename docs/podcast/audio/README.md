# Identidad sonora · Adulto Protector · SOS Infante

Producción: **Focow**. Todo el audio de esta carpeta es **síntesis original** generada por código (`../herramientas/generar-identidad-sonora.py`), sin muestras, loops ni bibliotecas de terceros. **Libre de regalías para uso de SOS Infante**: no hay derechos que licenciar y YouTube no puede reclamar Content ID sobre ella.

## Concepto

**Un latido y cuatro notas.**

1. **El latido** (*lub-dub* grave): *Shungo* significa corazón en kichwa y da nombre al programa de atención de SOS Infante. El sonido dice «alguien está vivo y alguien lo está escuchando».
2. **El motivo «SOS · In · fan · te»**: cuatro notas, **Re5 · La4 · Re5 · Fa#5**, una por sílaba. Las tres primeras son una llamada simétrica (S-O-S sin la alarma del morse). La cuarta sube a la tercera mayor y queda abierta: protección y esperanza, no drama.
3. **Tímbrica**: celesta (claridad, infancia sin infantilizar) doblada por una cuerda pulsada cálida de timbre guitarrero, cercana a la audiencia latina. Debajo, un colchón armónico suave.
4. **Tonalidad**: Re mayor para la marca, el cierre y las promos; Si menor (relativo) para los ganchos. Es sensible pero no lúgubre.

Regla de marca: **el motivo de cuatro notas solo se usa para SOS Infante**. Variantes de dos notas («fan-te») para firmas y separadores.

## Inventario

Formatos: `.flac` máster 48 kHz / 24 bits (para la edición) y `.mp3` 320 kbps (para escuchar y compartir). Volumen ya normalizado; pico real ≤ −1,5 dBTP.

| Archivo | Dur. | LUFS | Uso | Nivel en la mezcla |
|---|---|---|---|---|
| `01-audio-logo/audio-logo-completo` | 4,6 s | −16 | Después del gancho; final de cada episodio, promo y video | Pleno |
| `01-audio-logo/audio-logo-corto` | 2,8 s | −16 | Clips, Shorts, Reels, cierres de stories | Pleno |
| `01-audio-logo/audio-logo-firma` | 2,0 s | −17 | Firma mínima: correo de voz, notificaciones, audiograma | Pleno |
| `02-cortinillas/cortinilla-apertura` | 9,6 s | −16 | Presentación del show; la voz entra en la cola (≈5 s) | Pleno, y −10 dB bajo la voz |
| `02-cortinillas/cortina-cierre-creditos` | 26 s | −18 | Cierre fijo + créditos; termina en el audio logo | −8 a −12 dB bajo la voz |
| `03-camas/cama-gancho-si-menor-70bpm` | 54,9 s · **bucle** | −20 | Escena del gancho | Voz arriba; cama a −22/−26 LUFS |
| `03-camas/cama-cierre-re-mayor-92bpm` | 62,6 s · **bucle** | −20 | «Qué hacer», promos, episodio de respuestas | −28/−30 LUFS bajo la voz |
| `03-camas/colchon-aviso-y-temas-delicados` | 32 s · **bucle** | −24 | Aviso de contenido; gancho y cierre de E08 | −30 LUFS o menos |
| `04-separadores/separador-bloque` | 2,0 s | −19 | Cambio de bloque neutro | Pleno, sin voz encima |
| `04-separadores/stinger-el-dato` | 2,0 s | −19 | Antes del dato (latido + campana) | Pleno |
| `04-separadores/stinger-que-hacer` | 2,6 s | −18 | Entrada a la herramienta práctica (arpegio ascendente) | Pleno |
| `04-separadores/stinger-pregunta-de-la-semana` | 2,8 s | −18 | Pregunta de la semana (motivo que queda en suspenso) | Pleno |
| `05-promos/cama-promo-30s` | 30 s | −16 | Spot de 30 s (la voz termina en el seg. 24) | −10 dB bajo la voz |
| `05-promos/cama-promo-15s` | 15 s | −16 | Spot de 15 s (la voz termina en el seg. 9) | −10 dB bajo la voz |
| `06-maqueta/maqueta-mapa-sonoro-episodio.mp3` | 2:23 | −18 | Referencia: todo el mapa sonoro en orden, sin voz | Solo escucha |
| `06-maqueta/maqueta-marcas-audacity.txt` | | | Marcas de dónde entra cada voz (Audacity: Archivo → Importar → Etiquetas) | |

Las **camas en bucle** empalman sin corte (la cola de reverberación está envuelta al inicio): se pueden repetir en el editor tantas veces como dure la lectura.

## Mapa sonoro del episodio

```
[cama-gancho] VOZ gancho 30–40 s ─▶ [audio-logo-completo] ─▶ [cortinilla-apertura] «Soy… esto es Adulto Protector»
 ─▶ [colchón-aviso] VOZ aviso ─▶ VOZ SECA respuesta directa
 ─▶ [stinger-el-dato] VOZ SECA el dato ─▶ [separador-bloque] VOZ SECA qué significa
 ─▶ [stinger-que-hacer] VOZ pasos (cama-cierre muy baja u omitida)
 ─▶ [stinger-pregunta-de-la-semana] VOZ SECA pregunta ─▶ [cortina-cierre-créditos] VOZ cierre ─▶ audio logo
```

**Regla de oro: el cuerpo del episodio va en VOZ SECA.** La música marca la entrada, las transiciones y la salida; nunca compite con un dato. La palabra «violencia» no lleva cama.

## Reglas por tema

- **E08 (salud mental y suicidio):** sin `cama-gancho` ni `stinger-el-dato` (el latido puede leerse como dramatización). Usar `colchon-aviso` en el gancho y el cierre, y `separador-bloque` en las transiciones.
- **E09 (embarazo infantil):** cama del gancho a −28 LUFS como máximo.
- Nada de efectos de suspense, golpes de tensión, llantos, sirenas ni sonidos de niños. La salvaguarda manda sobre la ambientación.

## Arte (carpeta `../arte/`)

| Archivo | Uso |
|---|---|
| `portada-show-3000.jpg` | Portada del show en Spotify, Apple, iVoox y RSS (3000×3000) |
| `portada-show-1400.jpg` | Versión liviana para web y prensa |
| `youtube-imagen-fija-1280x720.jpg` | Imagen fija de los videos que YouTube crea desde el RSS |
| `youtube-banner-lista-1920x1080.jpg` | Portada de la lista de reproducción del podcast |
| `episodios/T01E00…E10-arte-3000.jpg` | Arte por episodio (número + título) |
| `audiograma-plantilla-1080x1920.png` | Fondo para clips verticales; franja libre para la onda entre y = 1510 y 1680 px |
| `audiograma-demo-15s.mp4` | Ejemplo terminado: plantilla + onda animada + cama de promo de 15 s |

Concepto visual **«círculo protector»**: un punto blanco (el niño) y ondas finas que se abren a su alrededor (los adultos que miran, el latido que irradia). Sin rostros ni figuras de menores. **No usar anillos gruesos alternados**: parecen una diana.

### Hacer un audiograma con la voz de un clip

```bash
ffmpeg -loop 1 -i arte/audiograma-plantilla-1080x1920.png -i clip.wav -filter_complex "[1:a]showwaves=s=920x170:mode=cline:colors=0x1EB5C4:rate=30[w];[0:v][w]overlay=80:1510,format=yuv420p[v]" -map "[v]" -map 1:a -c:v libx264 -crf 23 -c:a aac -b:a 160k -shortest -movflags +faststart clip-9x16.mp4
```

Antes, editar el texto de la frase y del episodio en la plantilla (función `vertical()` en `herramientas/generar-arte.py`) y añadir subtítulos quemados.

## Regenerar

```bash
python3 docs/podcast/herramientas/generar-identidad-sonora.py docs/podcast/audio
```

```bash
python3 docs/podcast/herramientas/generar-maqueta.py docs/podcast/audio
```

```bash
python3 docs/podcast/herramientas/generar-arte.py . docs/podcast/arte
```

Necesitan Python 3 con numpy y Pillow, ffmpeg, y la tipografía Inter para el arte. El resultado es determinista: la semilla está fijada.

## Validación técnica hecha

- Volumen integrado y pico real medidos con EBU R128 en cada archivo: dentro de ±0,4 LU del objetivo; picos entre −1,5 y −14 dBTP.
- Bucles: salto entre la última y la primera muestra < 0,002 (sin clic audible).
- Contenido tonal verificado por análisis espectral: picos en Re, La y Fa#, sin ruido de banda ancha.
- **Pendiente: escucha humana** en auriculares, en el altavoz del teléfono y en el auto antes de cerrar la identidad. El análisis numérico no reemplaza el oído.
