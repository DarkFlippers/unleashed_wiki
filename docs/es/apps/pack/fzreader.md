---
title: "FZReader"
description: "Lector de libros electrónicos para archivos EPUB."
pack: extra
category: "Tools"
appid: "fzreader"
lastUpdated: false
original: ["https://github.com/Leptopt1los/fzreader", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fzreader"]
---
# FZReader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fzreader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Herramientas</span>
</div>

Lector de libros electrónicos para archivos EPUB.

![Captura de pantalla de FZReader en Flipper Zero](/pack/screens/fzreader.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Herramientas |
| **Ruta en SD** | `/ext/apps/Tools/fzreader.fap` |
| **Autor** | @leptopt1los |
| **Versión** | `1.0` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/fzreader) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/Leptopt1los/fzreader" target="_blank" rel="noopener">documentación original</a>.</p>

- Coloca libros `.epub` sin cifrar en tu tarjeta SD, abre `Apps → Tools → FZReader` y elige un libro (admite alfabetos latino y cirílico; sin ZIP64, imágenes ni tablas).
- Controles de lectura: `Left`/`Right` pasan páginas, mantener `Up`/`Down` cambia el tamaño de fuente, `OK` abre información del libro y salto de página, `Back` elige otro libro y mantener `Back` guarda posición y sale.
- En la pantalla de información/salto, toca `Left`/`Right` para avanzar 1 página o mantén para acelerar (`1`→`2`→`4`→...→`64` páginas), pulsa `OK` para saltar, `Back` para cancelar o mantén `Back` para guardar y salir.
- La posición de lectura y tamaño de fuente se guardan en `/ext/apps_data/fzreader/state.txt` y reabren el último libro automáticamente si su ruta y tamaño siguen coincidiendo.

## Notas del paquete

Lector de libros EPUB: alfabetos cirílico y latino, tamaño de fuente ajustable, salto de capítulo/página y guardado/restauración del punto de lectura.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/Leptopt1los/fzreader)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fzreader)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/fzreader)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
