---
title: "[TEA5767] FM Radio"
description: "Sintoniza y controla un módulo receptor de radio FM I2C TEA5767 externo desde Flipper Zero."
pack: extra
category: "GPIO"
appid: "fmradio_controller"
lastUpdated: false
original: ["https://coolshrimp/flipperzero-firmware-wPlugins/", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fm_radio_controller"]
---
# [TEA5767] FM Radio

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fmradio_controller.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Sintoniza y controla un módulo receptor de radio FM I2C TEA5767 externo desde Flipper Zero.

![Captura de pantalla de [TEA5767] FM Radio en Flipper Zero](/pack/screens/fmradio_controller.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Ruta en SD** | `/ext/apps/GPIO/fmradio_controller.fap` |
| **Autor** | coolshrimp |
| **Versión** | `0.8` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/hangman) |

## Cómo usarla

- Conecta un módulo externo de radio FM TEA5767 a los pines I2C del Flipper (`C0` SCL / `C1` SDA).
- Abre `Apps → GPIO → [TEA5767] FM Radio`, ajusta `Freq (MHz)` y `Volume` en `Config` y luego selecciona `Listen Now`.
- Usa `Left`/`Right` para buscar hacia abajo/arriba, `Up`/`Down` para cambiar preajustes y `OK` para silenciar o reactivar el audio.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://coolshrimp/flipperzero-firmware-wPlugins/)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fm_radio_controller)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/hangman)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
