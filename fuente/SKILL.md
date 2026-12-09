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

Juan sabe de setas y quiere porcentajes realistas, no inflados de prudencia. El análisis separa dos cosas:

1. **Fiabilidad de la identificación**: el porcentaje que daría un micólogo experto con esas fotos. Si los rasgos son característicos y nada encaja igual, 85-95 %. No se rebaja por las fotos que faltan. Se da también el **grupo** (género o sección) con su porcentaje, que suele ser mayor.
2. **Riesgo de toxicidad**: probabilidad de que en realidad sea una tóxica o mortal (bajo < 3 %, medio 3-15 %, alto 15-30 %, muy alto ≥ 30 %), con su razonamiento. Aquí va el análisis a fondo: cada confusión tóxica o mortal realista con su síndrome y latencia, una tabla de 3 a 5 diferencias (rasgo, esta seta, la peligrosa), si queda descartada por lo que se ve en las fotos o sigue pendiente, y la comprobación en mano que la descarta.

La comestibilidad sale de la ficha del catálogo cuando la especie está en él. Después, el semáforo, y si es comestible, una línea de preparación. Regístralo en la app salvo que Juan diga que no. La ficha PDF la genera el botón «Ficha PDF» del hallazgo (se guarda en Drive y se puede descargar).

## Semáforo (reglas fijas, las mismas que la app)

Sea `p` el porcentaje de la especie principal, `g` el del grupo, `e` su comestibilidad según la ficha y `r` el riesgo de toxicidad:

- **Negro**: `e` = mortal.
- **Rojo**: `e` = tóxica; o `p` < 40 y `g` < 60 (no identificada); o `r` ≥ 15 %; o otra candidata mortal con 10 % o más.
- **Ámbar**: queda alguna confusión tóxica o mortal pendiente (no descartada en fotos ni marcada como comprobada en mano); o `r` entre 3 y 15 %; o `p` < 70 sin un grupo comestible de 85 % o más; o especie con reservas o sin interés.
- **Verde**: comestible, sin ningún motivo de ámbar. Siempre con «confírmala en mano antes de consumirla».
- Regla dura: una amanita mortal nunca se da por descartada en fotos si no se ve la base del pie.
- Estado «Confirmada por micólogo» con especie fijada: manda la ficha de esa especie.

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
    "grupo": {"nombre": "Boletus sect. Boletus", "prob": 95, "comestibilidad": "excelente"},
    "candidatos": [{"nombre": "Boletus aereus", "comun": "Boleto negro", "id": "boletus-aereus", "prob": 85, "comestibilidad": "excelente", "porque": ""}],
    "riesgo": {"prob_toxica": 2, "explicacion": ""},
    "confusiones": [{"nombre": "", "id": null, "gravedad": "mortal | toxica", "sindrome": "", "estado": "pendiente | descartada", "por_que": "", "diferencias": [{"rasgo": "", "tu_seta": "", "peligrosa": ""}], "comprobacion": ""}],
    "verificar": [""], "consumo": "", "fotos_que_faltan": [""], "preguntas": [""], "resumen": "", "fecha": "ISO"
  },
  "autor": "id del usuario que lo sube (null si es Juan)",
  "drive": null
}
```

Los valores de `obs` son los de las fichas de la app (Hábitat: Encinar, Alcornocal, Pinar, Castañar, Robledal, Eucaliptal, Olivar, Pradera, Jaral, Ribera, Dunas, Jardín; Crece sobre: Suelo, Madera, Musgo, Hojarasca, Estiércol; etc.). Los `id` de candidatas y confusiones son los del catálogo (`fuente/catalogo.json` del repositorio) o `null`. `verif` guarda las comprobaciones marcadas: `"c<i>": true` para la confusión `i` comprobada en mano y `"<i>": true` para el elemento `i` de `verificar`.

4. Para cambiar uno existente, léelo con `db_get` y escribe con `ifVersion` (`update` parcial).
5. Confirma en una línea que está en la app.

## Comparar con otra seta

En cada hallazgo, «Comparar» (con la especie que diga Juan) y «¿A qué se parece?» (hasta 5 parecidas). Se guardan en `comparaciones`: `{tipo:"una", fecha, especie:{nombre, comun, id, comestibilidad, sindrome}, compatibilidad, conclusion, similitudes[], diferencias[{rasgo, tu_seta, otra}], comprobacion}` o `{tipo:"similares", fecha, similares:[{…, parecido, diferencias[], clave}]}`, y salen en la ficha PDF. Desde el botón de enlace de cualquier especie, «Cotejar con mis fotos» abre `comparar.html` del lanzador: arriba sus fotos (copias reducidas que viajan en el fragmento # del enlace, sin pasar por ningún servidor) y abajo fotos de referencia de iNaturalist, con la tabla de diferencias debajo. Si Juan lo pide en el chat, haz lo mismo y dale enlaces a fotos de cada especie: galería del lanzador (`especie.html#Nombre`), iNaturalist, Wikimedia Commons (`Category:Nombre_científico`), Wikipedia y Google Imágenes. La app no muestra fotos ajenas dentro por una limitación técnica (no carga imágenes de otras webs), no por privacidad.

## Preguntas y glosario

Cada hallazgo tiene «Pregúntale a Claude»: chat sobre esa seta con sus fotos, guardado en `chat: [{q, a, fecha}]` (últimas 20). Los términos morfológicos (decurrente, adnada, escotada, libre, volva, anillo, cortina, poros, pliegues, aguijones, esporada, retículo, estriado, areolado, mamelón, embudo, bulboso, radicante, quebradiza, fibrosa, látex, higrófano, hipogeo, separables) salen subrayados en el análisis, las comparaciones, el chat y el catálogo, con explicación y dibujo al tocarlos; la Guía tiene el glosario completo. Para añadir términos, se amplían `GLOS` y `GDIB` en `index.src.html`.

## Ubicación de los hallazgos

Por orden: 1) las coordenadas de la propia foto (EXIF); el selector de la galería de Android las quita, «Fotos desde Archivos» y «Hacer foto» las conservan; 2) la posición del móvil que guarda el lanzador cada vez que se abre su icono, con o sin cobertura, y que pasa a la app en el enlace (`#geo-…`, colección `puntos`: `t`, `lat`, `lon`, `acc`, `autor`); la app la asigna sola al hallazgo sin coordenadas cuya foto esté a 45 minutos o menos (`gps: "movil"`, `gpsMin`, `gpsAcc`); 3) la de otro hallazgo tuyo con ubicación cuya foto se hizo a 45 minutos o menos (`gps: "hermano"`); 4) «Usar mi posición actual» en la ficha, que abre el lanzador con `?pos=<id>`, toma la posición y vuelve con `#geo-…-F<id>` (`gps: "aqui"`); 5) a mano. Las fotos sin fecha propia (reenviadas por WhatsApp; `fechaExif: false`) no reciben ubicación automática. En la rejilla, «Seleccionar» permite borrar varios hallazgos o unirlos en uno (fotos, notas, chat y comparaciones; se conserva el análisis del que lo tenga). Las copias de las fotos que van a Drive llevan escritas la fecha y las coordenadas del hallazgo.

## Colaboradores

Otras personas de confianza pueden subir hallazgos si Juan comparte la app con su correo con permiso de edición; necesitan cuenta de Claude propia y la identificación gasta su cuota. Cada hallazgo guarda `autor`; solo su autor o Juan lo borran. Drive y el mapa KML solo funcionan con la cuenta de Juan: los hallazgos ajenos se archivan cuando él pulsa «Ficha PDF» (filtro «Sin ficha PDF»).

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
4. Publica con `publish_files` (slug arriba, `mode: patch`) `fuente/dist/index.html` como `index.html` y, si cambió, `fuente/provincias.json` como `provincias.json`. Las capacidades declaradas son `db`, `user` (con `scopes: ["profile"]`), `sample` con imágenes, `assets`, `dictation`, `downloads` y `mcp` (Google Drive: `create_file`, `trash_file`); no hace falta redeclararlas al republicar.
5. Sube los cambios de `fuente/` y del lanzador al repositorio.
