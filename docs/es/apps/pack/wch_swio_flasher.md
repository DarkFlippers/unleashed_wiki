---
title: "WHC SWIO Flasher"
description: "Herramienta depuradora y flasheo para WCH CH32V003."
pack: extra
category: "GPIO"
appid: "wch_swio_flasher"
lastUpdated: false
original: ["https://github.com/sukvojte/wch_swio_flasher", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wch_swio_flasher"]
---
# WHC SWIO Flasher

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wch_swio_flasher.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Herramienta depuradora y flasheo para WCH CH32V003.

![Captura de pantalla de WHC SWIO Flasher en Flipper Zero](/pack/screens/wch_swio_flasher.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `Programmers` |
| **Ruta en SD** | `/ext/apps/GPIO/Programmers/wch_swio_flasher.fap` |
| **Autor** | Vojtech Suk |
| **Versión** | `1.1` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/wch_swio_flasher) |

## Cómo usarla

- Abre `Apps → GPIO → Programmers → WHC SWIO Flasher` y revisa `Wiring` para conectar un chip WCH CH32V003 a `C0` (pin 16) y `C1` (pin 15).
- Usa `Get chip info`, `Erase chip`, `Write chip`, `Flash CH32Vxx` con archivos de firmware `.bin`, o `Start debugger`.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/sukvojte/wch_swio_flasher)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wch_swio_flasher)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/wch_swio_flasher)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
