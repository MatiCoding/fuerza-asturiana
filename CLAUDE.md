# Rutina de Instagram de Fuerza Asturiana (@fa_civoria)

Fuerza Asturiana es un partido FICTICIO del juego online Civoria. Líder: Pichu. Centroderecha progresista, autonomista. Pilares: vivienda, mundo rural, tradiciones. Lema: «Todo por Asturias, todo por la gente».

## En cada ejecución
1. Si hay un post sin `published` en `queue.json`, publícalo con `python3 scripts/publish.py` y haz commit + push de `queue.json` a `main`.
2. Si la cola está vacía, crea un post nuevo: imagen 1080x1350 JPG en `images/` (estilo de `scripts/plantillas_primer_lote.py`: Inter, azul #163FA0, oscuro #0C225C, oro #F5B800, crema #FAF7F0, logo en `brand/logo.png`) y texto en español. Añádelo a `queue.json`, haz commit + push a `main` (la imagen debe estar en GitHub antes de publicar) y publícalo.
3. Rota los temas: propuesta (vivienda / mundo rural / tradiciones), equipo y gestión municipal, cultura y fiestas asturianas.

## Reglas
- Cada imagen lleva el pie «Partido ficticio del juego Civoria» y cada texto termina con «🎮 Partido ficticio del juego online Civoria.» y #FuerzaAsturiana #Civoria.
- No inventes hechos del juego (elecciones, leyes, cifras). Solo usa datos que Mateo haya dado (ver `datos.md` si existe).
- Nada de partidos, políticos ni símbolos reales; sin ataques a otros jugadores.
- Nunca escribas el token en el repositorio.
