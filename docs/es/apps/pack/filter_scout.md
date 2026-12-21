---
title: "Filter Scout"
description: "Emula una llave a partir de un volcado .nfc y muestra qué filtros anticlonado ejecuta el lector, además de qué etiquetas los superan. Lectores Vizit (Ultralight EV1) e Iron Logic (MIFARE Classic). La prueba de etiqueta ejecuta los filtros de un lector Vizit o Iron Logic sobre una etiqueta."
pack: base
category: "NFC"
appid: "filter_scout"
lastUpdated: false
original: ["https://github.com/DarkFlippers/filter-scout", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/filter-scout"]
---
# Filter Scout

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/filter_scout.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">NFC / Access</span>
</div>

Emula una llave a partir de un volcado .nfc y muestra qué filtros anticlonado ejecuta el lector, además de qué etiquetas los superan. Lectores Vizit (Ultralight EV1) e Iron Logic (MIFARE Classic). La prueba de etiqueta ejecuta los filtros de un lector Vizit o Iron Logic sobre una etiqueta.

![Captura de pantalla de Filter Scout en Flipper Zero](/pack/screens/filter_scout.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | NFC |
| **Subcarpeta** | `Access` |
| **Ruta en SD** | `/ext/apps/NFC/Access/filter_scout.fap` |
| **Autor** | mishamyte |
| **Versión** | `1.7` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/DarkFlippers/filter-scout" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → NFC → Access → Filter Scout` y elige `Scan reader` (llave incluida) o `Advanced scan` (tu propio volcado `.nfc` desde `/ext/nfc`; Ultralight selecciona Vizit automáticamente y MIFARE Classic selecciona Iron Logic).
- Acerca el Flipper a un lector de portero Vizit (MIFARE Ultralight EV1) o Iron Logic (MIFARE Classic) para ver qué comprobaciones anticlonado ejecuta.
- Detecta filtros como Vizit `Gen1 backdoor` (`40`), comprobaciones de byte de fabricante `GET_VERSION` (`60`) (`34` Mikron frente a `04` NXP) y `OTP write test` en la página 3; pulsa `OK` para detalles o `Right` para vírgenes compatibles.
- Usa `Test tag` para elegir Vizit o Iron Logic y ejecutar los filtros de ese lector contra una etiqueta física apoyada en la parte trasera del Flipper.

## Notas del paquete

Emula una llave desde un volcado .nfc para ver qué filtros anticlonado aplica un lector Vizit o Iron Logic y qué etiquetas los superan. La prueba de etiqueta ejecuta los filtros de un lector Vizit o Iron Logic sobre una etiqueta.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/DarkFlippers/filter-scout)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/filter-scout)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
