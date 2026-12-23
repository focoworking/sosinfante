# Adulto Protector — el podcast de SOS Infante

**Temporada 1: #TienesQueCreerme** · previa + tráiler + 12 episodios · solo audio · Spotify primero, YouTube y YouTube Music por RSS.
**Producción integral: Focow.** Estrategia, guion, dirección, grabación, edición, mezcla, metadatos, distribución, comunidad y medición.

```
docs/podcast/
├── README.md                    estrategia, formato, distribución, 360, comunidad, KPIs
├── Adulto-Protector-Manual-de-Produccion-T01.pdf   manual para producir los episodios (117 págs., incluye la previa)
├── previa/                      episodio de presentación (5 ene): guion .md + PDF de cabina
├── ganchos-y-promos.md          ganchos alternativos, promos 30/15 s, avances y kit de conexión
├── audio/                       identidad sonora: audio logo, cortinillas, camas, separadores, promos, maqueta
├── arte/                        portada, YouTube, arte por episodio, plantilla y demo de audiograma
├── video/                       piloto de video con avatar (memoria de producción en .md y PDF)
├── herramientas/generar-manual.py                 regenera el PDF desde los .md (python3 generar-manual.py <repo> <salida.pdf>)
├── herramientas/generar-episodios-json.js         regenera episodios.json y schema-podcast.jsonld (node generar-episodios-json.js . .)
├── metadatos-serie.md           ficha del show: títulos, descripciones, categorías, keywords, arte
├── salvaguarda-y-produccion.md  reglas editoriales, ficha técnica de audio, flujo Focow
├── calendario.md                lanzamiento, cadencia, piezas por semana
├── episodios.json               metadatos del tráiler y los 12 episodios en un solo archivo (carga masiva / web / schema)
├── schema-podcast.jsonld        PodcastSeries + PodcastEpisode para la futura página /podcast/
└── episodios/
    ├── T01E00-trailer.md
    ├── T01E01-el-peligro-no-toca-el-timbre.md
    ├── …
    └── T01E12-el-adulto-que-mira.md
```

Cada archivo de episodio trae: metadatos listos para pegar en Spotify for Creators y YouTube Studio, capítulos, palabras clave, hashtags, pregunta de comunidad, encuesta, clips para redes y **guion completo para locución**.

---

## 1. Por qué este podcast y por qué así

**El activo ya existe.** La web tiene 80 casos reales con fuente verificable, 5 programas y una FAQ. Nadie escucha una web; sí escucha a alguien que le explica, en 12 minutos y mientras maneja, qué hacer si su hija le cuenta algo. El podcast convierte la sección Casos reales en voz.

**El hueco en español.** Los podcasts de referencia en crianza en español son institucionales y generalistas: *Hablemos de Crianza* (UNICEF Uruguay), *Cuidar la crianza* (UNICEF Argentina), *Crianza con ternura* (UNICEF Nicaragua). Ninguno se especializa en **prevención de la violencia contra la niñez con herramienta práctica por episodio y foco en Ecuador, Venezuela y la diáspora latina en Miami**. Ese es el territorio.

**Nombre = keyword = programa.** «Adulto Protector» es el nombre del programa insignia de SOS Infante y una búsqueda con intención («qué es un adulto protector»). En Spotify el título y la descripción son las señales principales de búsqueda: un nombre descriptivo gana a uno poético.

**Formato elegido:**

| Decisión | Elección | Razón |
|---|---|---|
| Duración | 11–14 min | Un trayecto, una herramienta. Escucha completa > duración larga |
| Voces | 1 conductora/or + voz experta opcional (psicología SOS Infante) | Producción sostenible; la autoridad viene del dato y la fuente |
| Estructura fija | Gancho → aviso → el dato → qué significa → qué hacer → pregunta de la semana → cierre | El oyente aprende el formato y lo recomienda |
| Testimonios | **No** voces de menores, **no** testimonios sintéticos | Regla de salvaguarda de la estrategia 360 |
| Idioma | Español neutro latinoamericano; versión EN en T2 para Miami | La web ya es trilingüe; el audio empieza donde está la audiencia |
| Cadencia | Tráiler + 3 episodios el día 1, luego semanal (martes) | Permite maratón el día del lanzamiento y señal de constancia |

---

## 2. Arco de la temporada

**Concepto: #TienesQueCreerme.** Es la frase que un niño dice, o no se atreve a decir, cuando cuenta lo que le pasa. Toda la temporada gira alrededor de la respuesta adulta: «te creo» (E03). Cada episodio muestra un lugar donde esa frase choca con un adulto, una institución o un sistema que duda, y qué hacer para que no choque. El hashtag funciona como marca de temporada, pregunta de comunidad («¿a quién no le creyeron?», moderado) y gancho de búsqueda en TikTok, Instagram y YouTube Shorts.

Cada episodio responde **una** pregunta que la gente ya busca, y remite a **una** página de la web.

| # | Título | Pregunta que responde | Página de la web |
|---|---|---|---|
| 00 | Tráiler · ¿Imaginas un mundo con adultos protectores? | ¿De qué va este podcast? | `/proyectos/adulto-protector/` |
| 01 | El peligro no toca el timbre | ¿Quién abusa de los niños? | `/casos-reales/ecuador-agresor-de-casa/` |
| 02 | Señales, edad por edad | ¿Cómo sé si mi hijo sufre abuso? | `/casos-reales/senales-por-edad/` |
| 03 | Las primeras 24 horas | ¿Qué hago si un niño me cuenta? | `/casos-reales/primeras-24-horas/` |
| 04 | «A mí me pegaron y no salí tan mal» | ¿Pegar educa? ¿Qué hago en su lugar? | `/casos-reales/a-mi-me-pegaron/` |
| 05 | El peligro en el bolsillo | ¿Qué es el grooming y la sextorsión? | `/casos-reales/grooming-ecuador/` |
| 06 | Cuatro preguntas en recepción | ¿Es seguro el colegio, el club, la iglesia? | `/casos-reales/cuatro-preguntas-institucion/` |
| 07 | 17 de 647 | ¿Qué pasa si denuncio un abuso en la escuela? | `/casos-reales/dos-coma-seis-por-ciento/` |
| 08 | Los que se van y los que se quedan | ¿Qué riesgos corre la niñez migrante? | `/casos-reales/ninez-en-movimiento/` |
| 09 | El perfil que buscan | ¿Cómo captan a los adolescentes las bandas y la trata? | `/casos-reales/reclutamiento-adolescentes/` |
| 10 | La primera causa | ¿Cómo hablo de suicidio con mi hijo? | `/casos-reales/primera-causa-10-14/` |
| 11 | Cuatro partos al día | ¿Por qué el embarazo infantil es violencia? | `/casos-reales/ecuador-1388-ninas-madres/` |
| 12 | El adulto que mira | ¿Qué puedo hacer yo? | `/casos-reales/adulto-protector-que-es/` |

El arco va de **mirar** (1–2) a **actuar** (3–4), a **entornos** (5–9: pantalla, instituciones, escuela y justicia, migración, reclutamiento), a **lo más duro** (10–11) y cierra en **sumarse** (12). El último episodio es el embudo: voluntariado, cohorte de 6 sesiones, donación.

---

## 3. Distribución

**Spotify for Creators (host principal).** Aloja el audio y genera el RSS. Activar: transcripciones automáticas y capítulos (Spotify los usa para recomendaciones), comentarios, preguntas (Q&A) y encuestas por episodio. Marcar el episodio 01 como **«Mejor lugar para empezar»**.

**YouTube y YouTube Music (por RSS).** En YouTube Studio → Contenido → Podcasts → «Enviar RSS». YouTube crea un video por episodio con el arte del show como imagen fija. Reglas: no insertar publicidad dinámica en el audio; las correcciones de audio publicadas no se reemplazan, se re-suben por episodio; los episodios no se publican solos, hay que confirmarlos. Pegar capítulos con marcas de tiempo en la descripción de YouTube (el RSS no los traslada).

**Apple Podcasts, Amazon Music, Pocket Casts, iVoox.** Mismo RSS. iVoox importa en el mercado hispanohablante y en Ecuador.

**Web (sosinfante.org).** Página `/podcast/` y una por episodio con transcripción completa, reproductor embebido y `PodcastEpisode` en JSON-LD (ver `schema-podcast.jsonld`). Es lo que convierte el audio en texto indexable por Google y citable por modelos.

---

## 4. Estrategia 360

### SEO
- **Título de episodio = consulta real + gancho**: «Señales de abuso infantil, edad por edad». Primero la búsqueda, después la marca.
- Descripción de Spotify: gancho en las primeras 20 palabras, máximo 3 frases, sin «En este episodio». Lugares, cifras y nombres propios dentro del texto.
- Notas largas (YouTube y web): capítulos, fuentes con organismo y año, enlace a la página del caso.
- Transcripción completa en la web por episodio, con H2 por capítulo. Interlinking episodio ↔ caso real ↔ programa.
- Clusters que el podcast refuerza: *señales de abuso infantil*, *qué hacer si un niño te cuenta que lo abusaron*, *grooming qué es*, *sextorsión adolescentes qué hacer*, *crianza sin golpes*, *prevención del suicidio adolescente*, *embarazo infantil Ecuador*, *niñez migrante riesgos*.

### AEO (motores de respuesta)
- Cada episodio abre con una pregunta y la responde en 40–60 palabras en los primeros 60 segundos. Ese bloque se replica literal como `.answer` en la página del episodio: es el que Google y los asistentes extraen.
- Cada guion cierra con una lista de pasos numerados («qué hacer»). Las listas se citan más que los párrafos.
- FAQ por episodio (3 preguntas) en la página web con `FAQPage`.

### GEO (motores generativos)
- Entidad consistente: «Adulto Protector, el podcast de SOS Infante, producido por Focow». Mismo nombre en Spotify, YouTube, Apple, web y `llms.txt`.
- Añadir sección `## Podcast` a `/llms.txt` y transcripciones a `/llms-full.txt`.
- Cada dato del audio repite el formato de la web: cifra + organismo + año. Es el formato que los modelos reproducen sin distorsión.
- `PodcastSeries` con `sameAs` a Spotify, YouTube y Apple; `productionCompany` = Focow.

### LLM (uso interno en Focow)
- Guiones derivados de los casos reales y revisados por humano contra la fuente antes de grabar. Ningún dato entra al guion si no está en la web con fuente.
- Generación asistida de: notas del episodio, 3 FAQs, 5 clips, versión en inglés de metadatos. Revisión humana obligatoria.
- Prohibido: voces clonadas, testimonios sintéticos, voces de menores generadas. Excepción piloto: avatar de librería como presentador en videos promocionales, rotulado como IA (regla 10 de `salvaguarda-y-produccion.md`).

### AI operativa
- Limpieza de voz y nivelado (p. ej. Adobe Podcast Enhance Speech) y transcripción automática.
- Monitoreo mensual de 10 consultas fijas en ChatGPT, Perplexity, Gemini y Copilot («podcast sobre prevención de abuso infantil en español», «qué hacer si un niño me cuenta que lo abusaron») para medir si el podcast o la web aparecen citados.
- Clasificación de comentarios y preguntas de la comunidad: duda frecuente → tema de episodio; **posible caso → derivación inmediata al protocolo humano** (ver salvaguarda).

---

## 5. Comunidad: de oyente a adulto protector

**Promesa al oyente:** «Cada martes, una herramienta para proteger a un niño de tu entorno. Doce minutos.»

**Escalera de participación**

1. **Escucha** → seguir el show en Spotify / suscribirse en YouTube.
2. **Responde** → «La pregunta de la semana» en Spotify Q&A y en el comentario fijado de YouTube. Las mejores respuestas se leen en el episodio siguiente (sin nombres completos, solo inicial y ciudad).
3. **Comparte** → cada episodio tiene una frase-herramienta pensada para mandársela a alguien: «En esta casa no hay secretos con adultos».
4. **Aprende** → cohorte Adulto Protector de 6 sesiones (`/proyectos/adulto-protector/`).
5. **Se suma** → voluntariado (`/voluntariado/`) o aporte mensual (`/dona/`).

**Rituales fijos**
- **La pregunta de la semana** (Q&A de Spotify + comentario fijado en YouTube).
- **Encuesta de Spotify** por episodio: mide percepción antes/después.
- **Buzón de temas** (correo de SOS Infante): la temporada 2 se arma con lo que pregunte la audiencia.
- **Episodio de respuestas** al cierre de la temporada (T01E11 bonus, opcional) con las preguntas más repetidas.

**Audiencias núcleo**
- Madres, padres y cuidadores latinos (25–45) en Ecuador, Venezuela y Florida.
- Docentes, orientadores y personal de clubes, parroquias y escuelas.
- Diáspora venezolana y ecuatoriana en Miami (puente con el centro de acopio y el voluntariado corporativo).

---

## 6. KPIs (90 días desde el lanzamiento)

| Métrica | Fuente | Meta 90 días |
|---|---|---|
| Seguidores en Spotify | Spotify for Creators | 1.000 |
| Tasa de escucha completa | Spotify / YouTube | ≥ 55 % |
| Reproducciones totales (todas las plataformas) | Spotify, YouTube, Apple | 10.000 |
| Respuestas en Q&A + comentarios | Spotify, YouTube | 300 |
| Clics de episodio a sosinfante.org (UTM) | Analytics web | 800 |
| Inscripciones a cohorte / voluntariado con origen podcast | Formulario web (campo «¿cómo nos conociste?») | 60 |
| Aparición en respuestas de IA (10 consultas fijas) | Monitoreo mensual | 2 de 10 |

**UTM fijo:** `?utm_source=spotify|youtube|apple&utm_medium=podcast&utm_campaign=t01&utm_content=e01`

---

## 7. Fuentes de referencia (benchmarks)

- Spotify for Creators — Podcast SEO: https://creators.spotify.com/resources/podcast-seo
- Spotify for Creators — Cómo escribir descripciones de episodio: https://creators.spotify.com/resources/podcast-episode-descriptions
- Spotify for Creators — Transcripciones y capítulos automáticos: https://creators.spotify.com/resources/automated-transcripts-chapters
- Spotify for Creators — Optimization playbook: https://creators.spotify.com/resources/download-the-optimization-playbook
- YouTube — Entregar podcasts mediante RSS: https://support.google.com/youtube/answer/13525207
- YouTube — Publicar o desconectar episodios desde RSS: https://support.google.com/youtube/answer/13973017
- UNICEF Uruguay — Hablemos de Crianza: https://www.unicef.org/uruguay/crianza/hablemos-de-crianza-un-podcast-de-unicef
- UNICEF Argentina — Cuidar la crianza: https://www.unicef.org/argentina/crianza
- UNICEF Nicaragua — Crianza con ternura: https://www.unicef.org/nicaragua/crianza-con-ternura

---

*Producido por Focow para SOS Infante.*
