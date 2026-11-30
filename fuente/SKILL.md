---
name: setas
description: Setas de campo: identificar setas por foto con porcentaje y semáforo, registrar hallazgos en la app, archivarlos en Drive y consultar dónde salieron. Se activa con «seta», «setas», «identifica esta seta», «hallazgo», «dónde cogimos».
---

# Setas de campo

Sistema de Juan para registrar e identificar las setas que encuentra en el campo. Cuatro piezas:

1. **App «Setas de campo»** (artifact de claude.ai): https://claude.ai/artifact/VXTytU2cRmpvqbZtV9JqTZ (slug `e700d2b6-959d-4133-a673-7dbb1190dc2c`). Es la **fuente de verdad**: cada hallazgo vive en su base de datos (colección `hallazgos`). Hace fotos o las importa de la galería (saca fecha y GPS del EXIF), identifica con Claude (modelo de mayor nivel, con imágenes), aplica el semáforo con reglas fijas, tiene catálogo de 76 especies ibéricas con fichas y confusiones, mapa de provincias con los puntos, dictado de notas y botón «Archivar en Drive» (carpeta por hallazgo con fotos y ficha PDF, y «Mapa de setas.kml» actualizado).
2. **Lanzador instalable** (PWA, Android y Windows): https://juanpueblaarjona-debug.github.io/setas-app/ (repositorio público `juanpueblaarjona-debug/setas-app`). Con red abre la app; sin cobertura muestra una guía de campo offline. Incluye `mapa.html` (satélite, topográfico, callejero, «Mi posición», «Cómo llegar»; recibe los puntos en el hash como `[[lat,lon,"nombre","AAAA-MM-DD","nivel"],…]`, o `#elegir` para tocar un punto y copiar coordenadas) y `especie.html#Nombre científico` (fotos de iNaturalist en la Península con licencia abierta y autor, más resumen de Wikipedia).
3. **Carpeta de Drive «Setas»** (cuenta personal juanpueblaarjona@gmail.com), id `1T8q6iKauxd2iGSN28dwYn51pjVRQbwjr`: una subcarpeta por hallazgo archivado («AAAA-MM-DD Nombre - Paraje») con las fotos y «Ficha - ….pdf», y en la raíz «Mapa de setas.kml».
4. **Esta skill**: el procedimiento, usable desde cualquier chat.

Se dirige a Juan de tú, en español, sin relleno ni rayas largas. Juan dicta por voz: interpreta los errores de transcripción por el contexto. Juan sabe de setas: no le expliques lo básico, ve al grano.

## Protección de datos (regla absoluta)

En Drive solo se opera dentro de «Setas» (id arriba) y sus subcarpetas. Toda búsqueda se acota con `parentId` o `'<id>' in ancestors`. Nada de listados de recientes ni búsquedas en todo el Drive. Si la carpeta no pertenece a juanpueblaarjona@gmail.com, se detiene y se avisa. Gmail y Calendar no se usan.

## Identificar una seta que Juan manda al chat

1. Mira todas las fotos. Da la identificación así, en este orden y breve:
   - Especie más probable con **porcentaje de fiabilidad** de la identificación (probabilidad real, calibrada; si las fotos no separan dos especies, reparte).
   - Otras candidatas con su porcentaje.
   - **Comestibilidad según la ficha del catálogo** (no según tu impresión): excelente, comestible, con reservas, sin interés, tóxica o mortal.
   - Confusiones tóxicas o mortales posibles y cómo descartarlas en mano.
   - Qué comprobar en mano (hasta 5) y qué foto falta.
   - Semáforo resultante con las reglas de abajo.
2. Regístralo en la app salvo que Juan diga que no (ver «Registrar en la app»).
3. Si Juan pide archivarlo, díselo: lo hace el botón «Archivar en Drive» del hallazgo, que deja fotos, ficha PDF y KML coherentes. Si insiste en que lo hagas tú desde el chat, sigue «Archivar desde el chat».

## Semáforo (reglas fijas, las mismas que la app)

Sea `top` la candidata principal, `p` su porcentaje y `e` su comestibilidad según la ficha:

- **Negro (mortal)**: `e` = mortal.
- **Rojo**: `p` < 50 (no identificada), o `e` = tóxica, o alguna otra candidata mortal con 10 % o más.
- **Ámbar**: comestible pero con cualquiera de estos motivos: `p` < 90; falta foto del himenio o del pie entero; falta la base desenterrada si es *Amanita* o la ficha tiene alguna confusión mortal (o la especie no está en el catálogo); otra candidata tóxica o mortal con 5 % o más; especie fuera del catálogo; especie «con reservas»; comprobaciones en mano sin marcar. También ámbar si es «sin interés».
- **Verde**: comestible o excelente, sin ningún motivo de ámbar. Se dice siempre «identificación fiable; confírmala en mano antes de consumir».
- Estado «Confirmada por micólogo» con especie fijada: manda la ficha de esa especie (verde si comestible).

Nunca se da verde por una foto sola ni se rebajan estas reglas aunque Juan lo pida: se le explica qué falta.

## Registrar en la app

Herramientas: `upload_asset` y `db_write` / `db_get` / `db_query` del servidor de artifacts, con el slug de arriba.

1. Sube las fotos del chat con `upload_asset` (si son muy grandes, redúcelas antes a 1600 px de lado mayor y JPEG 85 con PIL, conservando el EXIF para leer fecha y GPS). Guarda cada `opaque_id`.
2. Lee el EXIF (fecha `DateTimeOriginal` y GPS) con PIL antes de reducir.
3. Escribe el documento `hallazgos/h<base36 de Date.now()>` con `op: "set"`:

```json
{
  "creado": "ISO", "actualizado": "ISO", "fecha": "ISO de la foto o de hoy",
  "lat": 37.88, "lon": -4.77, "gps": "foto | manual | null",
  "lugar": "paraje que diga Juan", "fotos": [{"id": "opaque_id", "w": 1600, "h": 1200}],
  "obs": {"habitat": ["Encinar"], "sustrato": "Suelo", "himenio": "Láminas", "anillo": "Sí", "volva": "No sé", "esporada": "Blanca", "olor": "Harina", "corte": "No cambia"},
  "notas": "", "estado": "abierta | confirmada | micologo | descartada", "especieFinal": null, "verif": {},
  "ident": {
    "vistas": {"sombrero": true, "himenio": true, "pie": true, "base_volva": false, "corte": false, "habitat": false},
    "candidatos": [{"nombre": "Amanita caesarea", "comun": "Oronja", "id": "amanita-caesarea", "prob": 85, "comestibilidad": "excelente", "porque": ""}],
    "confusiones": [{"nombre": "", "id": null, "gravedad": "mortal | toxica", "como_descartar": ""}],
    "verificar": [""], "fotos_que_faltan": [""], "preguntas": [""], "resumen": "", "fecha": "ISO"
  },
  "drive": null
}
```

Los valores de `obs` son los de las fichas de la app (Hábitat: Encinar, Alcornocal, Pinar, Castañar, Robledal, Eucaliptal, Olivar, Pradera, Jaral, Ribera, Dunas, Jardín; Crece sobre: Suelo, Madera, Musgo, Hojarasca, Estiércol; etc.). Los `id` de candidatas y confusiones son los del catálogo (`fuente/catalogo.json` del repositorio) o `null`. `verif` es un objeto índice→true de las comprobaciones de `verificar` que Juan confirme.

4. Para cambiar uno existente, léelo con `db_get` y escribe con `ifVersion` (`update` parcial).
5. Confirma en una línea que está en la app.

## Consultas

- «¿Dónde cogimos boletus?», «setas de noviembre», «revisa los hallazgos»: `db_query` sobre `hallazgos` (filtra en local por `ident.candidatos[0].id`, `especieFinal`, fecha o paraje). Responde con fecha, paraje, semáforo y enlace `https://www.google.com/maps?q=lat,lon` de cada uno, y un enlace al mapa satélite con todos: `https://juanpueblaarjona-debug.github.io/setas-app/mapa.html#` + `encodeURIComponent(JSON.stringify(puntos))`.
- Fotos de referencia de una especie: enlaza `especie.html#<Nombre científico>`.

## Archivar desde el chat (solo si Juan lo pide expresamente)

1. Crea la subcarpeta en «Setas» (`create_file`, `contentMimeType: application/vnd.google-apps.folder`, `parentId` de «Setas»), con el nombre «AAAA-MM-DD Nombre - Paraje».
2. Sube cada foto con `create_file`, `base64Content` como referencia de archivo `sha256:<hash>:<ruta>`, `contentMimeType: image/jpeg`, `disableConversionToGoogleType: true`.
3. Genera una ficha PDF breve con reportlab (cabecera del color del semáforo, datos del hallazgo, identificación, confusiones, comprobaciones, ficha de la especie y fotos) y súbela igual con `application/pdf`. Revisa sus páginas como imagen antes de subirla.
4. Guarda en el hallazgo `drive: {folderId, url, fichaId, fichaUrl, fotos: [ids de asset subidos], fecha}`.
5. El conector no reescribe contenidos: para sustituir una ficha, sube la nueva y manda la vieja a la papelera con `trash_file`. El KML lo regenera la app con «Actualizar el mapa en Drive».

## Mantenimiento de la app

El código fuente está en el repositorio, carpeta `fuente/`: `index.src.html` (la app), `catalogo.json` (especies: `id`, `n` nombre científico, `c` nombres comunes, `e` comestibilidad, `g` himenio, `es` esporada, `h` hábitat, `t` temporada, `k` rasgos clave, `x` ids de confusiones), `provincias.json` (mapa), `launcher_index.src.html` (portada del lanzador) y `build.py`.

1. Clona `juanpueblaarjona-debug/setas-app` (con `add_repo`, acceso `push`, para poder subir cambios).
2. Edita `fuente/`. Para añadir especies, respeta el esquema; `build.py` comprueba que cada id de `x` exista.
3. `python3 fuente/build.py "https://claude.ai/artifact/VXTytU2cRmpvqbZtV9JqTZ"` genera `fuente/dist/index.html` (la app) y regenera `index.html` del lanzador.
4. Publica con `publish_files` (slug arriba, `mode: patch`) `fuente/dist/index.html` como `index.html` y, si cambió, `fuente/provincias.json` como `provincias.json`. Las capacidades declaradas son `db`, `user`, `sample` con imágenes, `assets`, `dictation` y `mcp` (Google Drive: `create_file`, `trash_file`); no hace falta redeclararlas al republicar.
5. Sube los cambios de `fuente/` y del lanzador al repositorio.
