// Pódcast #TienesQueCreerme — versión escrita de cada episodio.
// Redacción SOS Infante. Voz del episodio en audio: Vinicius.
// Las «voces» NO son citas textuales de víctimas identificables: son
// reconstrucciones a partir de testimonios documentados en los informes
// citados en cada episodio, y así se declaran en la página.

const META = {
  titulo: 'Pódcast #TienesQueCreerme',
  eyebrow: 'Una iniciativa de SOS Infante',
  h1: '#TienesQueCreerme',
  lead: 'Cada semana tomamos una cifra que casi nadie mira y la convertimos en algo que un adulto puede hacer el lunes. Esta es la versión escrita, con todas las fuentes abiertas.',
  description: 'Pódcast de SOS Infante sobre prevención de la violencia contra la niñez en Ecuador, Venezuela y Estados Unidos. Versión escrita de cada episodio, con fuentes verificables.',
  title: 'Pódcast #TienesQueCreerme · SOS Infante',
  redaccion: 'Redacción SOS Infante',
  voz: 'Voz: Vinicius',
  escuchar: 'Escuchar el episodio',
  youtube: 'Ver en YouTube',
  spotify: 'Escuchar en Spotify',
  leer: 'Leer el episodio',
  episodio: 'Episodio',
  duracion: 'Duración',
  enEsteEpisodio: 'En este episodio',
  lasCifras: 'Las cifras',
  lasVoces: 'Las voces',
  queHago: 'Qué hago el lunes',
  fuentes: 'Fuentes',
  aclaratoria: 'Aclaratoria',
  ayuda: 'Si necesitas ayuda ahora',
  todosLos: 'Todos los episodios',
  volver: 'Volver al pódcast',

  // Aclaratoria obligatoria en TODOS los episodios.
  aclaratoriaTexto: [
    'Esta campaña es una iniciativa de SOS Infante para la comunidad escucha de Latinoamérica y Estados Unidos.',
    'Las opiniones, los resultados de estudios y la información que aquí se comparten son versiones e interpretaciones de una realidad y de un gigante contra el cual inspiramos y buscamos inspirar: luchar para que ya no sea una normalidad, para dejar de estandarizar el abuso físico y mental de los infantes en los hogares hispanos.',
    'Los casos y hechos vertidos en este espacio protegen y cambian los nombres y los lugares, con el propósito de proteger la identidad de nuestros infantes.',
    'Pedimos a la comunidad digital que tome esta información con mucha responsabilidad.'
  ],

  // Protocolo editorial que acompaña a la aclaratoria en cada episodio.
  protocolo: [
    'No describimos los hechos en detalle y no usamos la voz de ninguna persona menor de edad.',
    'Ninguna cifra aparece sin su fuente. Si un dato no se pudo verificar, no se publica.',
    'Las voces que aparecen entre comillas son reconstrucciones a partir de testimonios documentados en los informes citados, no declaraciones de una persona identificable.'
  ],

  avisoContenido: 'Este episodio habla de violencia contra la niñez. No describimos hechos en detalle, pero si estás atravesando algo parecido, puede ser difícil de leer.',

  lineas: [
    ['Ecuador', 'ECU 911 · Fiscalía General del Estado · Dinapen'],
    ['Venezuela', '911 · Ministerio Público · Consejo de Protección de tu localidad'],
    ['Estados Unidos', '911 · Childhelp 1-800-422-4453 · CyberTipline del NCMEC, en español'],
    ['Riesgo suicida', '988 (EE. UU.) · servicios locales de salud mental']
  ],

  // Enlaces del canal. Se reemplazan cuando exista la URL del show.
  canalYoutube: 'https://www.youtube.com/@sosinfante',
  canalSpotify: 'https://open.spotify.com/episode/2JHpE3X8ECUab0CNxzURZv'
};

const episodios = [
  {
    numero: 1,
    slug: 'el-peligro-no-toca-el-timbre',
    fecha: '2027-01-14',
    duracion: '24 min',
    foto: 'retrato-nino',
    titulo: 'El peligro no toca el timbre',
    bajada: 'Entre el 85 % y el 90 % de los agresores ya está dentro de la casa o del círculo conocido. Eso cambia por completo dónde hay que poner la prevención.',
    youtube: 'https://www.youtube.com/watch?v=lZEqxV7_GbM',
    spotify: 'https://open.spotify.com/episode/2JHpE3X8ECUab0CNxzURZv',
    frase: 'Aquí no te vamos a pedir que seas experto. Te vamos a pedir que no dudes.',
    entrada:
      'Cuando le preguntas a una madre de qué tiene miedo, casi siempre describe lo mismo: un hombre que no conoce, una camioneta, la salida del colegio. Es la imagen que organiza el miedo de casi todas las familias de este continente. Y es la que menos corresponde a los datos.',
    cuerpo: [
      ['', [
        'La Fiscalía General del Estado de Ecuador ha señalado que entre el ochenta y cinco y el noventa por ciento de los agresores forman parte del núcleo familiar o del círculo de personas conocidas por la víctima. El peligro no toca el timbre. Ya está adentro.',
        'Esa sola proporción desarma la estrategia de protección que casi todos tenemos en la cabeza. Vigilar la puerta sirve contra un riesgo que viene de afuera. Cuando el riesgo duerme en la casa, paga las cuentas o lleva al niño al colegio, la puerta no protege de nada.'
      ]],
      ['Una denuncia cada noventa minutos', [
        'Entre 2015 y 2025 la Fiscalía de Ecuador registró 86.962 denuncias por delitos contra la integridad sexual de personas menores de edad. Repartido en el tiempo, equivale a una denuncia cada noventa minutos.',
        'Hay una trampa en esa cifra y conviene nombrarla temprano: cuenta denuncias, no hechos. En delitos contra la niñez, la distancia entre lo que ocurre y lo que se denuncia es enorme, precisamente porque el agresor suele vivir en la misma casa o tener autoridad sobre la familia. Cada número de esa serie representa a alguien que logró atravesar esa barrera. Los que no la atraviesan no aparecen en ninguna tabla.'
      ]],
      ['Por qué una familia tarda años', [
        'La proporción del agresor cercano explica tres cosas que, por separado, parecen inexplicables.',
        'Primero, por qué la denuncia tarda años: denunciar no significa señalar a un extraño, significa romper la casa. Segundo, por qué tantos casos se retiran: la familia depende económicamente de la persona denunciada. Tercero, por qué la violencia se repite: el agresor conserva el acceso.',
        'Y hay un cuarto factor que casi nunca se nombra, que es el costo del camino. De 52.051 casos reportados entre enero de 2018 y junio de 2023 en Ecuador, apenas 2.161 habían llegado a sentencia. El 4,15 %. De cada cien familias que denuncian, noventa y cinco siguen esperando.',
        'Con ese costo sobre la mesa, el 95,85 % restante deja de parecer una estadística de ineficiencia judicial y se convierte en un incentivo: el sistema le está diciendo a la próxima familia que el camino casi nunca llega a ninguna parte.'
      ]],
      ['Los minutos que deciden todo lo demás', [
        'Un niño que decide contar suele hacerlo una vez, en una frase corta, en un momento inesperado: en el auto, antes de dormir, mientras pasa otra cosa. Rara vez vuelve a intentarlo si la primera reacción le enseña que no debía hacerlo.',
        'Lo que ayuda en esos primeros minutos cabe en cuatro líneas. Escuchar sin interrumpir y sin completar sus frases. Creerle, y decírselo en voz alta. Dejar claro que no tiene culpa. Y mantener la calma visible: un adulto que se derrumba le enseña que lo que dijo es insoportable, y que la próxima vez más vale callar.',
        'Lo que daña, aunque la intención sea buena, también cabe en cuatro. Interrogar con preguntas cerradas o sugeridas, que contaminan el testimonio y pueden invalidarlo como prueba. Prometer guardar el secreto, una promesa que habrá que romper. Confrontar al presunto agresor, que avisa y permite destruir evidencia o presionar al niño. Y hacerle repetir el relato ante varias personas: cada repetición desgasta y suele introducir contradicciones que después se usan en su contra.'
      ]],
      ['Paola cambió la regla', [
        'Paola Guzmán Albarracín tenía catorce años cuando empezó el abuso por parte del vicerrector de su colegio en Guayaquil. Tenía dieciséis cuando murió, en diciembre de 2002. Su madre, Petita Albarracín, litigó durante dieciocho años.',
        'En junio de 2020 la Corte Interamericana de Derechos Humanos dictó sentencia contra el Estado ecuatoriano. Fue la primera sentencia de un tribunal internacional sobre violencia sexual en instituciones educativas, y reconoció la educación integral en sexualidad como componente del derecho a la educación, no como materia opcional.',
        'Seis años después el cumplimiento sigue incompleto y los casos no bajaron. Aun así, sería un error leerlo solo como un fracaso: una sentencia de la Corte IDH no caduca, fija un estándar exigible y le da un argumento jurídico a cada madre que hoy reclama en una dirección distrital.',
        'Petita Albarracín no consiguió que su hija volviera. Consiguió que la próxima tenga con qué pelear.'
      ]],
      ['Lo que esto nos deja', [
        'Si el riesgo estuviera afuera, bastaría con vigilar la puerta. Como está adentro, la única barrera posible es un adulto del entorno —una abuela, una tía, una vecina, una profesora— que sepa reconocer la señal y sepa qué hacer con ella.',
        'Ese es el supuesto de todo lo que hacemos: no se trata de enseñarle a un niño a defenderse, que es pedirle a la parte más débil que resuelva el problema. Se trata de que el adulto que ya está cerca deje de dudar.'
      ]]
    ],
    cifras: [
      { dato: '86.962', texto: 'denuncias por delitos sexuales contra menores en Ecuador entre 2015 y 2025: una cada 90 minutos.', fuente: 'Fiscalía General del Estado' },
      { dato: '85-90 %', texto: 'de los agresores pertenece al núcleo familiar o al círculo conocido de la víctima.', fuente: 'Fiscalía General del Estado' },
      { dato: '4,15 %', texto: 'de los 52.051 casos reportados entre 2018 y 2023 llegó a sentencia.', fuente: 'Defensoría del Pueblo' }
    ],
    voces: [
      { texto: 'Lo dije una vez. Nadie me preguntó nada más, así que entendí que no había que volver a decirlo.', nota: 'Reconstrucción a partir de testimonios recogidos por Cecodap' },
      { texto: 'Mi mamá no me creyó porque era su hermano. No porque no me quisiera.', nota: 'Reconstrucción a partir de casos documentados por Human Rights Watch' }
    ],
    acciones: [
      'Aprende las señales de la edad que te toca. Lo que en un niño de cuatro años es una señal, en uno de doce puede ser normal. Lo que activa la atención no es un comportamiento: es un cambio.',
      'Prepara las primeras veinticuatro horas antes de necesitarlas. Escuchar sin interrogar. Creerle y decírselo. No prometer secreto. No confrontar al presunto agresor. Anotar por escrito lo que el niño dijo con sus propias palabras, con fecha y hora.',
      'Decide hoy quién es el adulto protector de tu casa. No el que vigila la puerta: el que no va a dudar.'
    ],
    fuentes: [
      { nombre: 'Asamblea Nacional del Ecuador — Fiscalía registra 86.962 denuncias (2015-2025)', url: 'https://www.asambleanacional.gob.ec/es/noticia/108168-fiscalia-registra-86962-denuncias-por-delitos-contra-la' },
      { nombre: 'Fiscalía General del Estado — El abuso sexual infantil en la mira de la Fiscalía', url: 'https://www.fiscalia.gob.ec/el-abuso-sexual-infantil-en-la-mira-de-la-fiscalia/' },
      { nombre: 'Defensoría del Pueblo del Ecuador — 52.051 casos, 4,15 % con sentencia', url: 'https://www.dpe.gob.ec/mas-de-52-mil-casos-de-violencia-sexual-en-contra-de-ninos-ninas-y-adolescentes-nna-entre-enero-de-2018-y-junio-de-2023-y-solo-un-415-han-recibido-sentencia/' },
      { nombre: 'DPLF — Paola Guzmán Albarracín vs. Ecuador, primera sentencia de la Corte IDH', url: 'https://dplf.org/paola-guzman-albarracin-vs-ecuador-primera-sentencia-de-la-corte-interamericana-de-derechos-humanos-sobre-violencia-sexual-en-instituciones-educativas/' },
      { nombre: 'Cecodap — Educar para proteger', url: 'https://cecodap.org/educarparaproteger-vamos-todos-contra-el-abuso-y-la-explotacion-sexual-infantil/' }
    ],
    casos: ['ecuador-agresor-de-casa', 'ecuador-denuncia-cada-90-minutos', 'primeras-24-horas']
  },

  {
    numero: 2,
    slug: 'tres-frases-que-lo-cambian-todo',
    fecha: '2027-01-21',
    duracion: '24 min',
    foto: 'retrato-nina',
    titulo: 'Tres frases que lo cambian todo',
    bajada: 'La sextorsión funciona porque el primer impulso del adolescente es exactamente lo contrario de lo que resuelve. Y porque calcula, con razón, qué le costará contarlo en casa.',
    youtube: 'https://www.youtube.com/@sosinfante',
    spotify: 'https://open.spotify.com/episode/2JHpE3X8ECUab0CNxzURZv',
    frase: 'Lo que protege a un adolescente no es lo que sabe de internet. Es lo que sabe de ti.',
    entrada:
      '«Si no me mandas otra, se la envío a tu mamá.» Esa frase llega, casi siempre, entre las semanas dos y cuatro de una conversación que empezó bien. Alguien nuevo, atento, que preguntaba cómo le había ido en el día. El chantaje no es el principio: es el momento en que quien estuvo construyendo confianza deja de necesitarla.',
    cuerpo: [
      ['', [
        'Y lo que el adolescente hace en los diez minutos siguientes decide cómo termina esto.',
        'El primer impulso suele ser pagar o ceder. Es exactamente lo contrario de lo que funciona: ceder confirma que la amenaza da resultado y la escalada continúa, casi siempre con exigencias mayores.'
      ]],
      ['De 22 a 124 denuncias en diez años', [
        'Según ChildFund, las denuncias por grooming en Ecuador —la captación de un menor en línea por parte de un adulto que finge ser otra persona o gana su confianza con fines sexuales— pasaron de 22 en 2014 a 124 en 2024. Se quintuplicaron. En ese periodo se acumularon 1.584 denuncias, y el 52 % de los casos de violencia sexual digital registrados por la Fiscalía están vinculados a esta modalidad.',
        'Hay un dato de la misma organización que resulta más incómodo que el anterior: el 62,4 % de los adolescentes ecuatorianos encuestados reconoce la sextorsión como un riesgo, y el 59,3 % identifica el grooming. Es decir, ya saben que existe.',
        'Lo que falta no es información. Es la certeza de que, si cuentan lo que pasó, en casa no van a quitarles el teléfono y culparlos.'
      ]],
      ['Uno de cada cinco', [
        'En septiembre de 2026 UNICEF publicó un estudio realizado en veintiún países que estimó en cerca de veinte millones los niños y adolescentes de doce a diecisiete años afectados por explotación sexual en línea durante doce meses. Aproximadamente uno de cada cinco.',
        'Conviene entender qué mide esa categoría, porque es más amplia de lo que la palabra sugiere: incluye solicitudes sexuales no deseadas de adultos, presión para enviar imágenes, difusión no consentida de material íntimo y chantaje con contenido ya obtenido.',
        'Uno de cada cinco significa que no estamos ante un perfil de niño vulnerable identificable por adelantado. Está en colegios privados y públicos, en familias presentes y ausentes, en dispositivos con control parental y sin él. El factor común no es la carencia: es el acceso.'
      ]],
      ['Ocho de cada diez son niñas', [
        'El informe de 2025 del Instituto Interamericano del Niño, la Niña y Adolescentes, de la OEA, encontró que las niñas resultaron más propensas que los niños a sufrir captación en línea, en una proporción de 81 % frente a 19 %.',
        'Esa asimetría tiene una consecuencia práctica que se suele pasar por alto: una campaña dirigida a «los niños» en abstracto reparte el mensaje por igual entre quienes corren ocho veces más riesgo y quienes corren uno.',
        'La brecha tampoco significa que los niños varones estén a salvo. Significa algo distinto y más incómodo: que denuncian menos. Un adolescente que cuenta lo que le pasó teme que se cuestione su masculinidad antes que se persiga al agresor.'
      ]],
      ['Lo que revela una operación internacional', [
        'En octubre de 2026 la Interpol cerró una operación coordinada contra la explotación sexual infantil en línea con 95 personas detenidas en dieciséis países de América Latina y en España. En Ecuador, la investigación sobre una sola persona permitió localizar más de 4.000 archivos.',
        'Lo relevante del operativo no es el número de arrestos, que frente a la escala del fenómeno es pequeño. Es lo que revela sobre la estructura: no se trata de agresores aislados conectados por casualidad, sino de grupos organizados donde cada participante aporta contenido para seguir perteneciendo. Esa dinámica convierte la demanda en motor de producción.',
        'Cada uno de esos 4.000 archivos corresponde a un hecho ocurrido contra un niño real, en algún lugar, probablemente sin denuncia.'
      ]],
      ['Lo que una familia sí controla', [
        'La investigación penal llega al final de una cadena larga, cuando el daño ya está documentado y circulando. Por eso la prevención en este terreno es casi toda anterior.',
        'Y la variable que una familia controla de verdad no es el software. Es haber dicho tres frases antes de que ocurra nada.'
      ]]
    ],
    cifras: [
      { dato: '124', texto: 'denuncias por grooming en Ecuador en 2024, frente a 22 en 2014.', fuente: 'ChildFund Ecuador' },
      { dato: '20 millones', texto: 'de adolescentes de 12 a 17 años afectados por explotación sexual en línea en un solo año.', fuente: 'UNICEF, 21 países, 2026' },
      { dato: '81 %', texto: 'de la captación en línea tiene como objetivo a niñas, frente a un 19 % a niños.', fuente: 'OEA / IIN, 2025' }
    ],
    voces: [
      { texto: 'Pagué dos veces. Pensé que con eso se acababa. Lo que se acabó fue el dinero.', nota: 'Reconstrucción a partir de casos de sextorsión documentados por ChildFund' },
      { texto: 'No lo dije en casa porque sabía exactamente qué iba a pasar: me quitaban el teléfono y el problema iba a ser yo.', nota: 'Reconstrucción a partir de encuestas a adolescentes, ChildFund Ecuador' }
    ],
    acciones: [
      'Las tres frases, que se dicen antes y no después. «Un adulto que te pide secreto está haciendo algo mal, siempre.» «Una imagen enviada no se recupera, pero no es tu culpa ni el fin del mundo.» «En esta casa contar no cuesta el teléfono.»',
      'El protocolo de reporte, en orden. No descargar, no reenviar, no guardar. Capturar solo la URL o el nombre de usuario y la fecha, sin el contenido. Reportar dentro de la plataforma y ante la autoridad al mismo tiempo. Anotar el número de reporte: sin ese número no hay seguimiento.',
      'Lo que no se hace. No escribir al sospechoso para confrontarlo: avisa, borra y desaparece. No publicar capturas: contamina la prueba y expone a la víctima. No esperar a estar seguro.'
    ],
    fuentes: [
      { nombre: 'Vistazo — Casos de grooming en Ecuador se quintuplicaron entre 2014 y 2024 (ChildFund)', url: 'https://www.vistazo.com/actualidad/nacional/casos-de-grooming-en-ecuador-se-quintuplicaron-entre-2014-y-2024-KD8291707' },
      { nombre: 'ChildFund Ecuador — Investigación sobre uso de internet y violencias digitales', url: 'https://www.childfund.ec/wp-content/uploads/2025/06/Investigacion-USI-OSEAC.pdf' },
      { nombre: 'OEA / IIN — Explotación sexual de niñas, niños y adolescentes en el entorno digital (2025)', url: 'https://scm.oas.org/pdfs/2025/ReportIINS.pdf' },
      { nombre: 'Infobae — Operación de Interpol: 95 detenidos en América Latina y España', url: 'https://www.infobae.com/america/agencias/2026/10/15/detenidas-95-personas-en-operacion-contra-abuso-sexual-infantil-en-america-latina-y-espana/' },
      { nombre: 'El Espectador — Del juego al grooming: niños y niñas en Venezuela acosados en la red', url: 'https://www.elespectador.com/mundo/america/del-juego-al-grooming-ninos-y-ninas-en-venezuela-acosados-en-la-red/' }
    ],
    casos: ['grooming-ecuador', 'sextorsion-adolescentes', 'veintemillones-reportes']
  },

  {
    numero: 3,
    slug: 'nunca-a-solas',
    fecha: '2027-01-28',
    duracion: '24 min',
    foto: 'aula-andina',
    titulo: 'Nunca a solas',
    bajada: 'El agresor institucional no se oculta: se traslada. Y la medida de protección con mejor relación entre costo y efecto no cuesta absolutamente nada.',
    youtube: 'https://www.youtube.com/@sosinfante',
    spotify: 'https://open.spotify.com/episode/2JHpE3X8ECUab0CNxzURZv',
    frase: 'Donde la regla no está escrita, no se aplica. Pide el papel, no la respuesta.',
    entrada:
      'Hay una frase que aparece en casi todos los expedientes y que casi nunca llega al titular: «ya no trabaja aquí». No fue despedido. No fue denunciado. Se fue. Y empezó el lunes siguiente en otro colegio, en otro club, en otra parroquia, a treinta kilómetros, con el expediente limpio.',
    cuerpo: [
      ['', [
        'El agresor institucional no se oculta. Se traslada. Y mientras la institución pueda resolver el problema haciéndolo salir por la puerta de atrás, va a seguir resolviéndolo así.'
      ]],
      ['Siete cada día', [
        'El Observatorio Paola Guzmán Albarracín registró 30.980 víctimas de violencia sexual en el sistema educativo ecuatoriano entre enero de 2014 y junio de 2025. Dividido entre los días de ese período, el promedio supera las siete niñas, niños o adolescentes cada veinticuatro horas.',
        'Siete al día tiene una consecuencia práctica que suele perderse en el debate: significa que en cualquier semana lectiva del país hay cerca de cincuenta casos nuevos. No es un fenómeno excepcional que estalla cada tanto en los titulares. Es una corriente constante que solo se vuelve visible cuando un caso logra atención mediática.'
      ]],
      ['Diecisiete de seiscientas cuarenta y siete', [
        'Human Rights Watch documentó que, de las 647 denuncias de violencia sexual en el sistema educativo recibidas entre 2020 y 2022, solo 17 llegaron a juicio. El 2,6 por ciento. En ese período se registró una condena.',
        'Hay un segundo dato del mismo informe que cierra el círculo. Desde 2021, en 23 de 49 casos en que docentes apelaron su destitución administrativa por violencia sexual, los tribunales anularon la decisión del Ministerio. Casi la mitad. Es decir que incluso la vía administrativa, la que no requiere prueba penal, se revierte la mitad de las veces.',
        'El efecto práctico es un profesional que regresa a ejercer, a veces en otro distrito, con el expediente anulado y por lo tanto sin registro visible.'
      ]],
      ['El mismo patrón en tres lugares distintos', [
        'Esto no es un problema de la escuela. Es un problema de cómo se comportan las instituciones cuando el acusado es de los suyos.',
        'En 2014 el Comité de los Derechos del Niño de Naciones Unidas habló de decenas de miles de casos de abuso sexual cometidos dentro de la Iglesia católica a nivel mundial, y la Red Internacional de los Derechos del Niño documentó la situación en dieciocho países de habla hispana y Brasil.',
        'En el deporte, la investigación sobre la federación estadounidense de gimnasia encontró que la organización no logró vigilar a entrenadores depredadores, y que estos pudieron moverse entre gimnasios certificados sin que se les revocara la membresía.',
        'Iglesia, club, colegio: la misma secuencia. Denuncia interna, traslado, silencio, expediente que se diluye.'
      ]],
      ['La figura que casi siempre falta', [
        'Casi todos los protocolos fallan en el mismo punto: la persona que recibe la denuncia depende de quien podría ser denunciado.',
        'En el marco chileno de protección en el deporte aparece una figura que merece atención: el defensor del deportista menor de edad. Para que funcione hacen falta cuatro condiciones. Que sea identificable: el menor debe saber su nombre y su cara, no un buzón. Que sea accesible sin pedir permiso a un adulto intermedio. Que tenga independencia real respecto de la dirección. Y que esté obligada a informar a la autoridad externa en un plazo fijo, sin margen para decidir si el caso «amerita».'
      ]],
      ['La medida que no cuesta nada', [
        'Los protocolos de prevención que usan las diócesis ecuatorianas coinciden en una regla que parece trivial y no lo es: toda actividad con menores requiere la presencia de al menos dos adultos.',
        'Esa regla de dos adultos es probablemente la medida de protección más eficiente que existe, y se aplica en más sitios de los que parece: la sacristía, el aula de catequesis, el vestuario del club, la camioneta que lleva al grupo al retiro, la sala de ensayo del coro, la oficina del orientador y la videollamada de refuerzo escolar.',
        'Cualquier espacio donde un adulto y un menor puedan quedar sin testigos es un espacio donde la regla debe aplicar. Incluido el canal digital, que hoy es el más desatendido de todos.'
      ]]
    ],
    cifras: [
      { dato: '30.980', texto: 'víctimas de violencia sexual en escuelas de Ecuador entre 2014 y 2025: más de siete al día.', fuente: 'Observatorio Paola Guzmán Albarracín' },
      { dato: '17 de 647', texto: 'denuncias escolares llegaron a juicio entre 2020 y 2022. Una terminó en condena.', fuente: 'Human Rights Watch' },
      { dato: '23 de 49', texto: 'destituciones de docentes por violencia sexual fueron anuladas por tribunales tras apelación.', fuente: 'Human Rights Watch' }
    ],
    voces: [
      { texto: 'Nos dijeron que ya no trabajaba ahí. Nadie nos dijo a dónde se fue.', nota: 'Reconstrucción a partir de casos escolares documentados por Human Rights Watch' },
      { texto: 'La persona a la que tenía que contarle era amiga de él desde hacía veinte años.', nota: 'Reconstrucción a partir de casos institucionales documentados por CRIN' }
    ],
    acciones: [
      'Haz las cuatro preguntas en recepción, sin tono de sospecha. ¿Verifican antecedentes de todo adulto con acceso a menores, incluidos voluntarios y transporte? ¿Existe una regla escrita que impida que un adulto quede a solas con un niño? ¿Quién recibe una denuncia y de quién depende esa persona? ¿En qué plazo informan a la autoridad externa?',
      'Exige la regla de dos adultos donde de verdad aplica: vestuario, camioneta, oficina del orientador, sala de ensayo y videollamada de refuerzo escolar.',
      'Pide el documento, no la respuesta. Si no pueden enseñarte el protocolo en papel, no existe.'
    ],
    fuentes: [
      { nombre: 'Center for Reproductive Rights — Cinco años después de la sentencia de Paola Guzmán', url: 'https://reproductiverights.org/caso-paola-guzman-albarracin-despues-de-la-sentencia/' },
      { nombre: 'Human Rights Watch — «Como poniendo parches»: Ecuador progresa lentamente', url: 'https://www.hrw.org/es/report/2024/07/24/como-poniendo-parches/ecuador-progresa-lentamente-al-combatir-y-prevenir-la' },
      { nombre: 'CRIN — Justicia para sobrevivientes de abuso sexual infantil en la Iglesia católica de América Latina', url: 'https://archive.crin.org/en/library/publications/latin-america-justice-survivors-child-sexual-abuse-catholic-church.html' },
      { nombre: 'ESPN — Reporte sobre el alcance del abuso en USA Gymnastics', url: 'https://www.espn.com/olympics/story/_/id/22214566/usa-gymnastics-failed-police-predatory-coaches' },
      { nombre: 'Biblioteca del Congreso Nacional de Chile — Medidas de protección en el deporte', url: 'https://www.bcn.cl/leychile/navegar?idNorma=1157082' }
    ],
    casos: ['treinta-mil-novecientas-ochenta', 'dos-coma-seis-por-ciento', 'dos-adultos-siempre']
  }
];

module.exports = { META, episodios };
