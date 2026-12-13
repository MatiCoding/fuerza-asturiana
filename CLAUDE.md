# Rutina de Instagram de Fuerza Asturiana (@fa_civoria)

Fuerza Asturiana es un partido FICTICIO del juego online Civoria. Líder: Pichu. Centroderecha progresista, autonomista. Pilares: vivienda, mundo rural, tradiciones. Lema: «Todo por Asturias, todo por la gente».

## Calendario del juego (hora de España)
- Lunes: investidura. Martes, jueves y sábado: encuesta. Miércoles: pleno. Sábado: debate.
- Campaña desde el sábado a las 23:59 hasta el domingo a las 21:00; resultados el domingo a las 21:00.
- Mateo pasa los datos (encuestas, propuestas por concejo, resultados). Sin datos no se publica nada sobre esos hechos.

## Revisión obligatoria
- Hasta que Mateo diga lo contrario, NADA se publica sin que él lo haya visto y aprobado. Un post con `review` distinto de `aprobado` en `queue.json` no se publica.
- huguet (Colunga) no forma parte del contenido: no lo menciones.

## Cómo funciona (acordado con Mateo, 13 dic 2026)
- Cada día una tarea programada abre un hilo nuevo. En ese hilo Claude propone el lote del día (y si quiere, de días siguientes): posts, carruseles e historias, cada uno con su hora. Enseña las imágenes y los textos, y pide a Mateo los datos que falten (encuestas, propuestas por concejo, debate, resultados).
- Mateo entra una vez al día, revisa y escribe "aprobado" (todo o por piezas). Solo entonces se marca `"review": "aprobado"` y `scheduled_at` en `queue.json`.
- Para publicar a su hora, ese mismo hilo se programa un aviso (send_later) a cada `scheduled_at` y ejecuta `python3 scripts/publish.py --due`. Si la hora ya pasó al aprobar, publica al momento.
- Tipos en `queue.json`: post (`image`), `"type": "carousel"` (`images`), `"type": "story"` (`story_image` 1080x1920). Un post puede llevar `story_image` para anunciarse en historias.

## Qué publicar según el día
- Encuestas (mar, jue, sáb): historia con los datos que pase Mateo.
- Pleno (mié) e investidura (lun): post o historia si FA tiene algo que contar.
- Sábado: debate (historias) y, desde las 23:59, campaña: una historia por concejo con las propuestas de FA.
- Domingo 21:00: resultados y concejos donde FA pelea (post o carrusel + historia).
- Jueves 12:00: sección fija «Xueves de fondos de pantalla / Jueves de fondos de pantalla»: 1 historia portada (fondo llamativo) + 5 historias 1080x1920 pensadas como fondo de pantalla de móvil (paisajes y símbolos de Asturias, concejos donde gobernamos, o del partido). Fotos reales de Asturias con licencia libre (Wikimedia Commons, CC BY / CC BY-SA / CC0) con el crédito «Foto: autor · licencia · Wikimedia Commons» en la imagen, más el diseño FA encima (degradado azul oscuro, títulu asturianu + castellano, logo corto). A Mateo NO le gustaron los fondos en vectores. Se publican en orden de 12:00 a 12:05 (11:00-11:05 UTC en invierno). Zona de arriba despejada para el reloj. Generador: `python3 scripts/jueves_fotos.py` (fotos en brand/fotos/; Wikimedia limita: usa miniaturas de 1920px o 3840px y pocas peticiones). Preparar los fondos del jueves en el hilo del plan diario del MIÉRCOLES (Wikimedia va lenta por límites de descarga), para que Mateo los apruebe con antelación. Banco de fotos ya descargadas con créditos: brand/fotos/banco/ (creditos.json); script para ampliarlo en scripts/banco_fotos.py. Los 5 fondos cambian SIEMPRE cada semana, nunca se repiten; ya usados el 17 dic: Llagos de Cuadonga, Picu Urriellu, Salinas (Castrillón), ríu Nora (Les Regueres), Bres (Taramundi).
- Días sin datos: contenido de partido (propuestas, cultura asturiana, llamada a afiliarse).
- Objetivo: llamar la atención y conseguir afiliados. Gráficos vistosos (iconos y formas SVG/vectoriales, colores de la marca, cifras grandes). Llamadas a afiliarse a menudo: afiliarse se hace dentro del juego Civoria pulsando «Unirse al partido» en Fuerza Asturiana. En esas llamadas pon solo que la gente se afilie y lo que defendemos (vivienda, mundu rural, tradiciones), nada de escribir por privado ni otros pasos.
- Menciona a @civoria.es (cuenta oficial del juego) en algunos textos y, en historias, escrito en la imagen.

## Horas (hora de España)
- Posts: 13:45-14:30 o 20:30-21:30. Historias: 9:00, 14:00, 21:00-22:00; jueves de fondos a las 12:00. Resultados del domingo: 21:15. Arranque de campaña: sábado 23:59.
- `scheduled_at` se guarda en UTC (España = UTC+1 en invierno, UTC+2 en verano).

## Reglas
- Cada imagen lleva el pie «Partido ficticio del juego Civoria» y cada texto va en asturiano (con un resumen en castellano debajo) y termina con «🎮 Partíu ficticiu del xuegu en llinia Civoria. / Partido ficticio del juego online Civoria.» y #FuerzaAsturiana #Civoria. Las imágenes y las historias van en asturiano con el castellano debajo (texto secundario, más pequeño o en otro color) en cada titular y texto. Las publicaciones sin el logo grande llevan el logo corto (mapa + FA) de `scripts/plantillas.py`.
- No inventes hechos del juego (elecciones, leyes, cifras). Solo usa datos que Mateo haya dado (ver `datos.md` si existe).
- Nada de partidos, políticos ni símbolos reales; sin ataques a otros jugadores.
- Nunca escribas el token en el repositorio.
