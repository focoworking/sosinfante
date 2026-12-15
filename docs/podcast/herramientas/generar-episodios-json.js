const fs=require('fs'),path=require('path');
const dir=process.argv[2];const out=process.argv[3];
const meses={enero:'01',febrero:'02',marzo:'03'};
const eps=fs.readdirSync(path.join(dir,'episodios')).filter(f=>f.endsWith('.md')).sort().map(f=>{
  const t=fs.readFileSync(path.join(dir,'episodios',f),'utf8');
  const row=k=>{const m=t.match(new RegExp('^\\| '+k+' \\| (.+?) \\|$','m'));return m?m[1].trim():null};
  const n=parseInt(f.match(/E(\d+)/)[1],10);
  const fecha=row('Publicación');const fm=fecha.match(/(\d+) de (\w+) de (\d{4})/);
  const iso=`${fm[3]}-${meses[fm[2]]}-${fm[1].padStart(2,'0')}`;
  const desc=(t.match(/\*\*Descripción Spotify(?: \(≤ 3 frases\))?:\*\*\n(.+)/)||[])[1];
  const list=k=>((t.match(new RegExp('\\*\\*'+k+':\\*\\* (.+)'))||[])[1]||'').split(/,\s*|\s+(?=#)/).map(s=>s.trim()).filter(Boolean);
  const caps=((t.match(/\*\*Capítulos:\*\*\n```\n([\s\S]*?)```/)||[])[1]||'').trim().split('\n').filter(Boolean).map(l=>({t:l.slice(0,5),titulo:l.slice(6)}));
  const urls=s=>(s||'').match(/https:\/\/[^\s·|]+/g)||[];
  const preg=(t.match(/\*\*Pregunta (?:de la semana|de comunidad)[^*]*:\*\* (.+)/)||[])[1];
  return {temporada:1,episodio:n,tipo:n===0?'trailer':'full',archivo:'episodios/'+f,
    titulo:row('Título \\(Spotify / Apple\\)'),titulo_youtube:row('Título YouTube'),fecha:iso,hora:'06:00 America/Guayaquil',
    duracion_objetivo:row('Duración objetivo'),descripcion:desc,palabras_clave:list('Palabras clave'),hashtags:list('Hashtags'),
    capitulos:caps,casos_fuente:urls(row('Casos fuente')||row('Página de destino')),cta:urls(row('CTA')||row('Página de destino')),
    pregunta_comunidad:preg,
    utm:`utm_source={spotify|youtube|apple}&utm_medium=podcast&utm_campaign=t01&utm_content=e${String(n).padStart(2,'0')}`,
    produccion:'Focow',publicador:'SOS Infante'};
});
const show={nombre:'Adulto Protector · Prevención de la violencia infantil',publicador:'SOS Infante',productora:'Focow',idioma:'es',temporada:{numero:1,nombre:'#TienesQueCreerme'},web:'https://www.sosinfante.org/podcast/',episodios:eps};
fs.writeFileSync(path.join(out,'episodios.json'),JSON.stringify(show,null,2)+'\n');
const B='https://www.sosinfante.org';
const ld={'@context':'https://schema.org','@graph':[
 {'@type':'PodcastSeries','@id':B+'/podcast/#serie',name:show.nombre,url:show.web,inLanguage:'es',
  description:'Podcast de SOS Infante sobre prevención de la violencia física, psicológica y sexual contra la niñez: señales de alerta, qué hacer ante una revelación, grooming, crianza sin golpes, salud mental, niñez migrante y embarazo infantil. Producido por Focow.',
  publisher:{'@type':'NGO','@id':B+'/#org',name:'SOS Infante',url:B},
  productionCompany:{'@type':'Organization',name:'Focow'},
  author:{'@id':B+'/#org'},
  sameAs:['[URL del show en Spotify]','[URL de la lista en YouTube]','[URL del show en Apple Podcasts]'],
  webFeed:'[URL del RSS de Spotify for Creators]',
  keywords:'adulto protector, prevención del abuso infantil, violencia infantil, crianza sin violencia, grooming, sextorsión, salud mental adolescente, Ecuador, Venezuela, Miami'},
 {'@type':'CreativeWorkSeason','@id':B+'/podcast/#t01',name:'Temporada 1: #TienesQueCreerme',seasonNumber:1,numberOfEpisodes:eps.length,partOfSeries:{'@id':B+'/podcast/#serie'},productionCompany:{'@type':'Organization',name:'Focow'}},
 ...eps.map(e=>({'@type':'PodcastEpisode',name:e.titulo,episodeNumber:e.episodio,datePublished:e.fecha,description:e.descripcion,
   url:`${B}/podcast/t01e${String(e.episodio).padStart(2,'0')}/`,inLanguage:'es',
   partOfSeries:{'@id':B+'/podcast/#serie'},partOfSeason:{'@id':B+'/podcast/#t01'},
   associatedMedia:{'@type':'MediaObject',contentUrl:'[URL del MP3]',encodingFormat:'audio/mpeg'},
   keywords:e.palabras_clave.join(', '),
   citation:e.casos_fuente,productionCompany:{'@type':'Organization',name:'Focow'}}))]};
fs.writeFileSync(path.join(out,'schema-podcast.jsonld'),JSON.stringify(ld,null,2)+'\n');
for(const e of eps){const miss=Object.entries(e).filter(([k,v])=>v==null||(Array.isArray(v)&&!v.length)).map(([k])=>k);console.log(e.episodio,e.fecha,e.titulo&&e.titulo.slice(0,50),miss.length?'MISSING '+miss:'ok',e.capitulos.length,'caps',e.palabras_clave.length,'kw')}
