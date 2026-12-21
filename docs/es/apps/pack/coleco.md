---
title: "RC2014 ColecoVision"
description: "Interactúa con un ordenador retro RC2014 ColecoVision a través del conector GPIO de Flipper Zero."
pack: extra
category: "GPIO"
appid: "coleco"
lastUpdated: false
original: ["https://github.com/ezod/flipperzero-rc2014-coleco", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/rc2014_coleco"]
---
# RC2014 ColecoVision

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/coleco.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Interactúa con un ordenador retro RC2014 ColecoVision a través del conector GPIO de Flipper Zero.

![Captura de pantalla de RC2014 ColecoVision en Flipper Zero](/pack/screens/coleco.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Ruta en SD** | `/ext/apps/GPIO/coleco.fap` |
| **Autor** | ezod |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/ezod/flipperzero-rc2014-coleco" target="_blank" rel="noopener">documentación original</a>.</p>

- Requiere un RC2014 equipado con tarjeta de vídeo `TMS9918A`, tarjeta de sonido `SN76489`, un módulo RC2014 de puerto de mando ColecoVision (8 líneas de datos + selector de modo) y una placa multiplexora GPIO para Flipper.
- Conecta la interfaz multiplexora GPIO al cabezal GPIO del Flipper Zero (usa pines GPIO configurables y `5V` en el pin 1); los módulos ROM paginables de serie deben modificarse para las direcciones de puerto de ColecoVision.
- Abre `Apps → GPIO → RC2014 ColecoVision` para usar el Flipper Zero como mando de ColecoVision en el RC2014.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/ezod/flipperzero-rc2014-coleco)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/rc2014_coleco)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
