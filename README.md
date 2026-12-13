# Fuerza Asturiana · Instagram

Partido ficticio del juego online Civoria. Este repositorio es público porque
Instagram descarga las imágenes desde aquí (`images/`).

- `queue.json`: cola de publicaciones (la rutina de Claude publica la primera sin `published`).
- `scripts/publish.py`: publica en Instagram con la API (`INSTAGRAM_TOKEN`, `INSTAGRAM_USER_ID` como variables de entorno).
- No guardar nunca tokens en este repositorio.
