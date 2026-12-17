/* Sección «Podcast» (Adulto Protector · T01 #TienesQueCreerme), solo en español.
 *
 * Lee los guiones de docs/podcast/ y genera /podcast/ y una página por entrega
 * con reproductor, capítulos, transcripción completa, preguntas frecuentes,
 * fuentes y enlaces a los casos reales que usa.
 *
 * Publicación:
 *  - Apagado por defecto. Con PODCAST=on en el despliegue, cada entrega se
 *    publica desde su fecha (06:00 Quito/Miami) en la siguiente compilación.
 *  - PODCAST=preview genera todo, sin esperar fechas, para revisarlo en local.
 *    No usar en el despliegue.
 *  - Los enlaces de Spotify, YouTube y Apple se rellenan en
 *    docs/podcast/plataformas.json cuando existan; sin ellos no se muestran
 *    botones rotos.
 */
const fs = require('fs');
const path = require('path');

const DIR = path.join(__dirname, '..', 'docs', 'podcast');
const PREVIEW = process.env.PODCAST === 'preview';

const AVISO =
  'En este episodio hablamos de violencia contra la niñez. No hay detalles explícitos, pero si el tema te toca de cerca, puedes pausar cuando quieras. Si hay un niño en riesgo ahora mismo, llama al 911 en Estados Unidos o Venezuela, o al ECU 911 en Ecuador.';

const MESES = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre'];
const MES3 = ['ene', 'feb', 'mar', 'abr', 'may', 'jun', 'jul', 'ago', 'sep', 'oct', 'nov', 'dic'];
const fechaCorta = (iso) => {
  const [a, m, d] = iso.split('-').map(Number);
  return `${d} ${MES3[m - 1]} ${a}`;
};
const fechaLarga = (iso) => {
  const [a, m, d] = iso.split('-').map(Number);
  return `${d} de ${MESES[m - 1]} de ${a}`;
};

// Hora de publicación: 06:00 en Quito/Miami (UTC-5) = 11:00 UTC.
// Interruptor general: hasta que el despliegue no lleve PODCAST=on no se
// publica nada, aunque haya llegado la fecha.
const ENCENDIDO = process.env.PODCAST === 'on';
const publicado = (iso) => PREVIEW || (ENCENDIDO && Date.now() >= Date.parse(`${iso}T11:00:00Z`));

function leerJSON(nombre, defecto) {
  try {
    return JSON.parse(fs.readFileSync(path.join(DIR, nombre), 'utf8'));
  } catch (e) {
    return defecto;
  }
}

/* ---------- markdown de los guiones -> HTML de lectura ---------- */

function enLinea(s, esc) {
  return esc(s)
    .replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>')
    .replace(/(^|[^*])\*([^*]+?)\*/g, '$1<em>$2</em>')
    .replace(/\[(nombre|Nombre del presentador)\]/g, '<span class="pod-hueco">[$1]</span>');
}

// Convierte el guion en transcripción: quita indicaciones de cabina y
// conserva todo lo que se dice al aire.
function transcripcion(md, esc) {
  const out = [];
  let lista = null;
  const cerrar = () => {
    if (lista) out.push(`</${lista}>`);
    lista = null;
  };
  for (const crudo of md.split('\n')) {
    const l = crudo.trim();
    if (!l || l === '**VOZ:**' || l.startsWith('>')) {
      cerrar();
      continue;
    }
    if (/^\*\*\[AVISO DE CONTENIDO\]\*\*$/.test(l)) {
      cerrar();
      out.push(`<p class="pod-aviso-linea">${esc(AVISO)}</p>`);
      continue;
    }
    const cue = l.match(/^\*\*\[[^\]]*\]\*\*\s*(.*)$/);
    if (cue) {
      cerrar();
      if (cue[1]) out.push(`<p>${enLinea(cue[1], esc)}</p>`);
      continue;
    }
    const h = l.match(/^#{2,4}\s+(.+)$/);
    if (h) {
      cerrar();
      out.push(`<h3>${enLinea(h[1], esc)}</h3>`);
      continue;
    }
    const ol = l.match(/^\d+\.\s+(.+)$/);
    const ul = l.match(/^[-•]\s+(.+)$/);
    if (ol || ul) {
      const tipo = ol ? 'ol' : 'ul';
      if (lista !== tipo) {
        cerrar();
        out.push(`<${tipo}>`);
        lista = tipo;
      }
      out.push(`<li>${enLinea((ol || ul)[1], esc)}</li>`);
      continue;
    }
    cerrar();
    out.push(`<p>${enLinea(l, esc)}</p>`);
  }
  cerrar();
  return out.join('\n');
}

function leerEntrega(archivo) {
  const md = fs.readFileSync(path.join(DIR, archivo), 'utf8');
  const h1 = (md.match(/^# (.+)$/m) || [, ''])[1];
  const corto = (h1.split('·')[1] || h1).replace(/^\s*Tráiler — /, '').trim();
  const guion = (md.split(/^## Guion\s*$/m)[1] || '').split(/^---\s*$/m)[0];
  const fuentes = ((md.match(/^\*\*Fuentes:\*\*\s*(.+)$/m) || [, ''])[1] || '')
    .split(' · ')
    .map((s) => s.trim())
    .filter(Boolean);
  const faq = [];
  const bloqueFaq = (md.split('**FAQ para la web:**')[1] || '').split(/\n\n/)[0];
  for (const l of bloqueFaq.split('\n')) {
    const m = l.match(/^- \*(.+?)\*\s+(.+)$/);
    if (m) faq.push({ q: m[1], a: m[2] });
  }
  const encuesta = (md.match(/^\*\*Encuesta:\*\*\s*(.+)$/m) || [, ''])[1];
  return { corto, guion, fuentes, faq, encuesta };
}

/* ---------- datos de la temporada ---------- */

function cargar() {
  const datos = leerJSON('episodios.json', null);
  if (!datos) return null;
  const plataformas = leerJSON('plataformas.json', {});
  const previa = {
    episodio: null,
    clave: 'previa',
    tipo: 'bonus',
    archivo: 'previa/T01-previa-presentacion.md',
    titulo: 'Presentación · Adulto Protector, el podcast para proteger a los niños de tu entorno',
    fecha: '2027-01-05',
    duracion_objetivo: '4:45',
    descripcion:
      'Adulto Protector es el nuevo podcast semanal de SOS Infante, producido por Focow: una herramienta concreta cada martes para proteger a un niño de tu entorno. Quién lo presenta, para qué existe y qué trae la primera serie, #TienesQueCreerme.',
    capitulos: [],
    casos_fuente: ['https://www.sosinfante.org/casos-reales/ecuador-agresor-de-casa/'],
    pregunta_comunidad: '¿Qué tema te gustaría que tratáramos primero?'
  };
  const lista = [previa, ...datos.episodios].map((e) => {
    const extra = leerEntrega(e.archivo);
    const slug =
      e.clave === 'previa'
        ? 'presentacion'
        : e.episodio === 0
          ? 'trailer'
          : path.basename(e.archivo, '.md').replace(/^T01E\d+-/, '');
    return {
      ...e,
      ...extra,
      corto: e.clave === 'previa' ? 'Presentación del podcast' : extra.corto,
      slug,
      codigo: e.clave === 'previa' ? 'Previa' : e.episodio === 0 ? 'Tráiler' : `Episodio ${String(e.episodio).padStart(2, '0')}`,
      arte: `/assets/podcast-${e.clave === 'previa' ? 'previa' : 't01e' + String(e.episodio).padStart(2, '0')}.jpg`,
      enlaces: plataformas[slug] || {},
      casos: (e.casos_fuente || []).map((u) => u.replace(/\/$/, '').split('/').pop())
    };
  });
  return { show: datos, plataformas, lista };
}

/* ---------- generación ---------- */

function generarPodcast({ C, T, CASOS, pagina, R, esc, DOMINIO, migas, bloqueBoletin }) {
  const d = cargar();
  if (!d) return { activo: false, porCaso: {} };
  const visibles = d.lista.filter((e) => publicado(e.fecha));
  if (!visibles.length) return { activo: false, porCaso: {} };

  const show = d.plataformas.show || {};
  const casoPorId = Object.fromEntries(((CASOS && CASOS.casos) || []).map((c) => [c.id, c]));
  const URL_SHOW = R('podcast');
  const urlDe = (e) => R('episodio', e.slug);
  const titulo = 'Adulto Protector · el podcast de SOS Infante';
  const descShow =
    'Podcast semanal sobre prevención de la violencia contra la niñez: cada martes, en unos doce minutos, un caso documentado con fuente oficial convertido en una herramienta para el adulto que está cerca. Temporada 1: #TienesQueCreerme. Producción: Focow.';

  const botones = (enl, grande) => {
    const b = [
      ['spotify', 'Escuchar en Spotify'],
      ['youtube', 'Ver en YouTube'],
      ['apple', 'Apple Podcasts']
    ]
      .filter(([k]) => enl[k])
      .map(([k, t], i) => `<a class="btn ${i ? 'btn-ghost' : 'btn-primary'}${grande ? ' btn-lg' : ''}" href="${esc(enl[k])}" rel="noopener">${t}</a>`);
    return b.length ? `<p class="cta-row">${b.join(' ')}</p>` : '';
  };

  const reproductor = (e) => {
    if (e.enlaces.spotify_embed) {
      return `<div class="pod-player"><iframe title="${esc(e.corto)} en Spotify" src="${esc(e.enlaces.spotify_embed)}" width="100%" height="152" loading="lazy" allow="encrypted-media; clipboard-write; fullscreen; picture-in-picture" style="border:0;border-radius:12px"></iframe></div>`;
    }
    return `<div class="pod-player pod-player-vacio"><img src="${e.arte}" alt="" width="96" height="96" loading="lazy"><div><p class="tag">${esc(e.codigo)} · ${esc(e.duracion_objetivo)}</p><p><strong>Se estrena el martes ${fechaLarga(e.fecha)}</strong>, a las 06:00 de Quito y Miami, en Spotify, YouTube y Apple Podcasts.</p></div></div>`;
  };

  const tarjeta = (e) => `<article class="card pod-card"><a class="pod-card-arte" href="${urlDe(e)}" tabindex="-1" aria-hidden="true"><img src="${e.arte}" alt="" width="112" height="112" loading="lazy"></a><div>
<p class="tag">${esc(e.codigo.replace('Episodio', 'Ep.'))} · <time datetime="${e.fecha}">${fechaCorta(e.fecha)}</time> · ${esc(e.duracion_objetivo)}</p>
<h3><a href="${urlDe(e)}">${esc(e.corto)}</a></h3>
<p>${esc(e.titulo)}</p></div></article>`;

  /* --- portada del podcast --- */
  const lista = visibles.filter((e) => e.tipo !== 'bonus' || true);
  pagina({
    clave: 'podcast',
    title: `${titulo} · Temporada 1 #TienesQueCreerme`,
    description: descShow,
    jsonld: [
      migas([[T.inicio, R('home')], ['Podcast', URL_SHOW]]),
      {
        '@context': 'https://schema.org',
        '@type': 'PodcastSeries',
        '@id': DOMINIO + URL_SHOW + '#serie',
        name: 'Adulto Protector',
        alternateName: 'Adulto Protector · Prevención de la violencia infantil',
        description: descShow,
        url: DOMINIO + URL_SHOW,
        inLanguage: 'es',
        image: DOMINIO + '/assets/podcast-portada.jpg',
        genre: ['Educación', 'Crianza', 'Prevención de la violencia infantil'],
        publisher: { '@id': DOMINIO + '/#organization' },
        productionCompany: { '@type': 'Organization', name: 'Focow' },
        webFeed: show.rss || undefined,
        sameAs: [show.spotify, show.youtube, show.apple].filter(Boolean),
        hasPart: {
          '@type': 'CreativeWorkSeason',
          name: 'Temporada 1: #TienesQueCreerme',
          seasonNumber: 1,
          numberOfEpisodes: d.lista.filter((e) => e.tipo === 'full').length
        }
      }
    ],
    hero: `<section class="hero hero-big pod-hero"><div class="pod-hero-txt"><p class="eyebrow">Podcast · Temporada 1 · #TienesQueCreerme</p><h1>Adulto Protector</h1>
<p class="lead">Cada martes, en unos doce minutos, un caso documentado convertido en algo que puedes hacer esa misma tarde para proteger a un niño de tu entorno.</p>
${botones(show, true) || `<p class="cta-row"><a class="btn btn-primary btn-lg" href="${urlDe(visibles[visibles.length - 1])}">Escuchar el último</a></p>`}
<p class="mini">El podcast de SOS Infante. Producción: Focow.</p></div>
<img class="pod-hero-arte" src="/assets/podcast-portada.jpg" alt="Portada del podcast Adulto Protector" width="420" height="420"></section>`,
    body: `
<section class="band aviso"><p>${esc(AVISO.replace('En este episodio', 'En este podcast'))}</p></section>
<section class="band pod-concepto"><div class="grid-2">
<div><h2>«Tienes que creerme»</h2>
<p>Es lo que dice un niño cuando por fin se atreve a contar. O lo que no se atreve a decir. La primera temporada recorre los lugares donde esa frase choca con un adulto, una escuela o un sistema que duda, y qué hacer para que la respuesta sea otra: <strong>te creo</strong>.</p></div>
<div><h2>Cómo es cada episodio</h2><ol class="steps">
<li><strong>Un dato</strong> con organismo y año, tomado de <a href="${R('casos')}">Casos reales</a>.</li>
<li><strong>Qué significa</strong>, sin detalles innecesarios ni voces de niños.</li>
<li><strong>Qué hacer</strong>: una herramienta concreta para usar ese mismo día.</li>
<li><strong>La pregunta de la semana</strong>, para responder en comentarios.</li></ol></div>
</div></section>
<section class="band"><h2>Episodios</h2><div class="grid-2 pod-lista">
${lista.map(tarjeta).join('\n')}
</div></section>
<section class="band faq"><h2>Preguntas frecuentes</h2>
<details><summary><h2>¿Qué es Adulto Protector?</h2></summary><p>Es el podcast de SOS Infante sobre prevención de la violencia contra la niñez. Cada martes toma un caso documentado con fuente oficial y lo convierte en una herramienta práctica para madres, padres, docentes, entrenadores y cuidadores. Lo produce la agencia Focow.</p></details>
<details><summary><h2>¿Dónde puedo escucharlo?</h2></summary><p>En Spotify, YouTube, YouTube Music y Apple Podcasts. Los episodios nuevos salen los martes a las 06:00, hora de Quito y Miami.</p></details>
<details><summary><h2>¿Es apto para escuchar con niños?</h2></summary><p>Está pensado para adultos. No tiene detalles explícitos ni voces de niños, pero trata violencia contra la niñez. Cada episodio empieza con un aviso de contenido y termina con los números de emergencia.</p></details>
<details><summary><h2>¿De dónde salen los datos?</h2></summary><p>De la sección Casos reales de sosinfante.org: Fiscalía, INEC, Defensoría del Pueblo, UNICEF, Cecodap, Human Rights Watch y otras fuentes, siempre con organismo y año.</p></details>
</section>
${bloqueBoletin}`
  });

  /* --- una página por entrega --- */
  visibles.forEach((e, i) => {
    const ant = visibles[i - 1];
    const sig = visibles[i + 1];
    const casos = e.casos.map((id) => casoPorId[id]).filter(Boolean);
    const urlCompleta = DOMINIO + urlDe(e);
    const jsonld = [
      migas([[T.inicio, R('home')], ['Podcast', URL_SHOW], [e.corto, urlDe(e)]]),
      {
        '@context': 'https://schema.org',
        '@type': 'PodcastEpisode',
        '@id': urlCompleta + '#episodio',
        name: e.titulo,
        alternateName: e.corto,
        description: e.descripcion,
        url: urlCompleta,
        datePublished: e.fecha,
        inLanguage: 'es',
        episodeNumber: e.episodio === null ? undefined : e.episodio,
        image: DOMINIO + e.arte,
        partOfSeries: { '@id': DOMINIO + URL_SHOW + '#serie' },
        partOfSeason: { '@type': 'CreativeWorkSeason', seasonNumber: 1, name: 'Temporada 1: #TienesQueCreerme' },
        publisher: { '@id': DOMINIO + '/#organization' },
        productionCompany: { '@type': 'Organization', name: 'Focow' },
        keywords: (e.palabras_clave || []).join(', ') || undefined,
        associatedMedia: e.enlaces.audio ? { '@type': 'MediaObject', contentUrl: e.enlaces.audio } : undefined,
        sameAs: [e.enlaces.spotify, e.enlaces.youtube, e.enlaces.apple].filter(Boolean),
        citation: casos.map((c) => ({ '@type': 'Article', headline: c.titulo, url: DOMINIO + R('caso', c.id) }))
      }
    ];
    if (e.faq.length) {
      jsonld.push({
        '@context': 'https://schema.org',
        '@type': 'FAQPage',
        mainEntity: e.faq.map((f) => ({ '@type': 'Question', name: f.q, acceptedAnswer: { '@type': 'Answer', text: f.a } }))
      });
    }
    pagina({
      clave: 'episodio',
      slug: e.slug,
      title: `${e.corto} · ${e.codigo} · Adulto Protector · ${C.site.name}`,
      description: e.descripcion,
      jsonld,
      hero: `<section class="hero hero-sm pod-hero"><div class="pod-hero-txt"><p class="eyebrow"><a href="${URL_SHOW}">Adulto Protector</a> · T1 #TienesQueCreerme · ${esc(e.codigo)} · <time datetime="${e.fecha}">${fechaLarga(e.fecha)}</time> · ${esc(e.duracion_objetivo)}</p>
<h1>${esc(e.corto)}</h1><p class="lead">${esc(e.descripcion)}</p></div>
<img class="pod-hero-arte pod-hero-arte-sm" src="${e.arte}" alt="" width="260" height="260"></section>`,
      body: `
<section class="band">${reproductor(e)}${botones(e.enlaces)}</section>
<section class="band aviso"><p>${esc(AVISO)}</p></section>
${e.capitulos && e.capitulos.length ? `<section class="band"><h2>En este episodio</h2><ol class="pod-capitulos">${e.capitulos.map((c) => `<li><span class="pod-t">${esc(c.t)}</span> ${esc(c.titulo)}</li>`).join('')}</ol></section>` : ''}
${e.faq.length ? `<section class="band faq"><h2>Respuestas rápidas</h2>${e.faq.map((f) => `<details open><summary><h2>${esc(f.q)}</h2></summary><p>${esc(f.a)}</p></details>`).join('')}</section>` : ''}
<section class="band article pod-transcripcion"><h2>Transcripción completa</h2>
${transcripcion(e.guion, esc)}
</section>
${e.pregunta_comunidad ? `<section class="band accion"><div class="inner"><p class="eyebrow">Pregunta de la semana · #TienesQueCreerme</p><p><strong>${esc(e.pregunta_comunidad)}</strong></p><p class="mini">Respóndela en los comentarios de Spotify o YouTube. Si tu mensaje describe un caso actual, no lo publiques: escríbenos a <a href="mailto:${C.site.email}">${C.site.email}</a>.</p></div></section>` : ''}
${casos.length ? `<section class="band"><h2>Los casos reales de este episodio</h2><div class="grid-2">${casos.map((c) => `<article class="card"><p class="tag">${esc(c.pais)}</p><h3><a href="${R('caso', c.id)}">${esc(c.titulo)}</a></h3><p>${esc(c.resumen)}</p></article>`).join('')}</div></section>` : ''}
${e.fuentes.length ? `<section class="band fuentes"><h2>${T.etiquetas.fuente}</h2><ul class="mini-list big">${e.fuentes.map((f) => `<li>${esc(f)}</li>`).join('')}</ul></section>` : ''}
<section class="band"><nav class="pod-nav" aria-label="Más episodios">${ant ? `<a class="btn btn-ghost" href="${urlDe(ant)}">← ${esc(ant.corto)}</a>` : '<span></span>'}<a class="btn btn-ghost" href="${URL_SHOW}">Todos los episodios</a>${sig ? `<a class="btn btn-ghost" href="${urlDe(sig)}">${esc(sig.corto)} →</a>` : '<span></span>'}</nav>
<p class="mini">Si hay riesgo inmediato: 911 en Estados Unidos y Venezuela, ECU 911 en Ecuador${e.episodio === 10 ? '. Crisis de salud mental en EE. UU.: 988 (llamada o texto, en español)' : ''}. Una producción de Focow para SOS Infante.</p></section>
${bloqueBoletin}`
    });
  });

  // Para enlazar desde cada caso real el episodio que lo cuenta.
  const porCaso = {};
  visibles.forEach((e) => e.casos.forEach((id) => (porCaso[id] = porCaso[id] || []).push({ url: urlDe(e), corto: e.corto, codigo: e.codigo })));

  return {
    activo: true,
    porCaso,
    llms: [
      '',
      '## Podcast',
      `- [Adulto Protector](${DOMINIO + URL_SHOW}): ${descShow}`,
      ...visibles.map((e) => `- [${e.codigo} · ${e.corto}](${DOMINIO + urlDe(e)}): ${e.titulo}`)
    ].join('\n')
  };
}

// ¿Hay al menos una entrega publicada? Decide si «Podcast» entra al menú.
const activo = () => {
  const d = cargar();
  return !!d && d.lista.some((e) => publicado(e.fecha));
};

module.exports = { generarPodcast, activo, PREVIEW };
