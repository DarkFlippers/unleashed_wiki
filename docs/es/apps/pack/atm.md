---
title: "ATM player"
description: "Reproductor de música ATM extraído de Arduventure."
pack: extra
category: "Media"
appid: "atm"
lastUpdated: false
original: ["https://github.com/apfxtech/FlipperATM", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/FlipperATM"]
---
# ATM player

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/atm.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Multimedia / Players</span>
</div>

Reproductor de música ATM extraído de Arduventure.

![Captura de pantalla de ATM player en Flipper Zero](/pack/screens/atm.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Multimedia |
| **Subcarpeta** | `Players` |
| **Ruta en SD** | `/ext/apps/Media/Players/atm.fap` |
| **Autor** | @apfxtech |
| **Versión** | `1.0` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/apfxtech/FlipperATM" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Media → Players → ATM player` para reproducir pistas chiptune ATMsynth de 4 canales.
- Coloca archivos de pista DSL en texto `.atm` en `/ext/apps_assets/ATM/`; el reproductor los compila a bytecode ATM al cargarlos.
- La sintaxis usa `ATM1`, `NAME` opcional, `ENTRY a b c d`, `TRACK ... ENDTRACK` y `END` (con comentarios `#`, `NOTE 0..63`, `DELAY`, bucles, tempo/volumen/vibrato y bytes sin procesar `DB`).
- Usa la cruceta y `OK` para controlar la reproducción y pulsa `Back` para salir.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/apfxtech/FlipperATM)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/FlipperATM)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
