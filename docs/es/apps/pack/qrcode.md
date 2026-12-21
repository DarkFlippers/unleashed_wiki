---
title: "QR Code"
description: "Genera y muestra códigos QR en la pantalla del Flipper Zero a partir de archivos de texto guardados en la tarjeta SD."
pack: extra
category: "Tools"
appid: "qrcode"
lastUpdated: false
original: ["https://github.com/bmatcuk/flipperzero-qrcode", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero-qrcode"]
---
# QR Code

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/qrcode.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Herramientas</span>
</div>

Genera y muestra códigos QR en la pantalla del Flipper Zero a partir de archivos de texto guardados en la tarjeta SD.

![Captura de pantalla de QR Code en Flipper Zero](/pack/screens/qrcode.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Herramientas |
| **Ruta en SD** | `/ext/apps/Tools/qrcode.fap` |
| **Autor** | Bob Matcuk |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/qrcode) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/bmatcuk/flipperzero-qrcode" target="_blank" rel="noopener">documentación original</a>.</p>

- Crea archivos de texto `.qrcode` en `/ext/qrcodes` con `Filetype: QRCode`, `Version: 0` (más rápido) y `Message: <text>`.
- Para texto multilínea o codificación manual, usa `Version: 1` con varias líneas `Message:` y los campos opcionales `QRMode` (`N` numérico, etc.), `QRVersion` y `QRECC` en ese orden (se eligen solos si se omiten).
- Abre `Apps → Tools → QR Code` y selecciona un archivo `.qrcode` para mostrarlo en pantalla.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/bmatcuk/flipperzero-qrcode)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero-qrcode)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/qrcode)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
