---
title: "Barcode App"
description: "Permite mostrar distintos códigos de barras en la pantalla del Flipper."
pack: base
category: "Tools"
appid: "barcode_app"
lastUpdated: false
original: ["https://github.com/Kingal1337/flipper-barcode-generator", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/barcode_gen"]
---
# Barcode App

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/barcode_app.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">Herramientas</span>
</div>

Permite mostrar distintos códigos de barras en la pantalla del Flipper.

![Captura de pantalla de Barcode App en Flipper Zero](/pack/screens/barcode_app.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | Herramientas |
| **Ruta en SD** | `/ext/apps/Tools/barcode_app.fap` |
| **Autor** | @Kingal1337, AzureSky |
| **Versión** | `2.1` |
| **Catálogo oficial** | [Publicado por UFW](https://lab.flipper.net/apps/barcode_app) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/Kingal1337/flipper-barcode-generator" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Tools → Barcode App` y elige `Create Barcode` (`Left`/`Right` selecciona formato), `Load Barcode` o `Edit Barcode` (desplázate al final del formulario de edición para eliminar).
- Admite `UPC-A` (11/12 dígitos), `EAN-8` (7/8), `EAN-13` (12/13), `Code 39`, `Codabar`, `Code 128` (Set B), `Code 128C` y `QR Code` versión 1 (hasta 41 dígitos, 25 alfanuméricos o 17 caracteres ASCII).
- Los teclados de datos limitan las teclas a caracteres válidos del formato; UPC/EAN calculan automáticamente el dígito de control con la longitud corta, Code 128C rellena conteos impares y se ignoran espacios/guiones.
- Las entradas `.txt` guardadas se almacenan en `/ext/apps_data/barcodes`; consulta `Error Codes Info` si falla la validación.

## Guía detallada

- [Leer la guía completa en la wiki para esta aplicación](/es/apps/barcode)

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/Kingal1337/flipper-barcode-generator)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/barcode_gen)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/barcode_app)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
