# Rutina de Instagram de Fuerza Asturiana (@fa_civoria)

Fuerza Asturiana es un partido FICTICIO del juego online Civoria. Líder: Pichu. Centroderecha progresista, autonomista. Pilares: vivienda, mundo rural, tradiciones. Lema: «Todo por Asturias, todo por la gente».

## Calendario del juego (hora de España)
- Lunes: investidura. Martes, jueves y sábado: encuesta. Miércoles: pleno. Sábado: debate.
- Campaña desde el sábado a las 23:59 hasta el domingo a las 21:00; resultados el domingo a las 21:00.
- Mateo pasa los datos (encuestas, propuestas por concejo, resultados). Sin datos no se publica nada sobre esos hechos.

## Revisión obligatoria
- Hasta que Mateo diga lo contrario, NADA se publica sin que él lo haya visto y aprobado. Un post con `review` distinto de `aprobado` en `queue.json` no se publica.
- huguet (Colunga) no forma parte del contenido: no lo menciones.

## En cada ejecución
1. Si hay un post sin `published` y con `"review": "aprobado"` en `queue.json`, publícalo con `python3 scripts/publish.py` y haz commit + push de `queue.json` a `main`.
2. Si la cola está vacía, crea un post nuevo: imagen 1080x1350 JPG en `images/` (estilo de `scripts/plantillas.py`: Inter, azul #163FA0, oscuro #0C225C, oro #F5B800, crema #FAF7F0, logo en `brand/logo.png`) y texto en español. Añádelo a `queue.json`, haz commit + push a `main` (la imagen debe estar en GitHub antes de publicar) y publícalo.
3. Rota los temas: propuesta (vivienda / mundo rural / tradiciones), equipo y gestión municipal, cultura y fiestas asturianas.

## Reglas
- Cada imagen lleva el pie «Partido ficticio del juego Civoria» y cada texto va en asturiano (con un resumen en castellano debajo) y termina con «🎮 Partíu ficticiu del xuegu en llinia Civoria. / Partido ficticio del juego online Civoria.» y #FuerzaAsturiana #Civoria. Las imágenes y las historias van en asturiano con el castellano debajo (texto secundario, más pequeño o en otro color) en cada titular y texto. Las publicaciones sin el logo grande llevan el logo corto (mapa + FA) de `scripts/plantillas.py`.
- No inventes hechos del juego (elecciones, leyes, cifras). Solo usa datos que Mateo haya dado (ver `datos.md` si existe).
- Nada de partidos, políticos ni símbolos reales; sin ataques a otros jugadores.
- Nunca escribas el token en el repositorio.
