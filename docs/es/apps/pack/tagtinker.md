---
title: "TagTinker"
description: "Herramienta educativa de estudio de etiquetas electrónicas (ESL) para hardware propio."
pack: extra
category: "Infrared"
appid: "tagtinker"
lastUpdated: false
original: ["https://github.com/i12bp8/TagTinker", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/TagTinker"]
---
# TagTinker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tagtinker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Infrarrojos</span>
</div>

Herramienta educativa de estudio de etiquetas electrónicas (ESL) para hardware propio.

![Captura de pantalla de TagTinker en Flipper Zero](/pack/screens/tagtinker.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Infrarrojos |
| **Ruta en SD** | `/ext/apps/Infrared/tagtinker.fap` |
| **Autor** | i12bp8 |
| **Versión** | `2.1` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/i12bp8/TagTinker" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Infrared → TagTinker` para enviar comandos IR (`Change Page`, `Diagnostic Page`) o imágenes `.bmp` tramadas (mediante el preparador web) a etiquetas electrónicas IR propias.
- Fija `Page`, `Duration`/`Forever` y `Repeats`, y elige `>> Transmit <<`; configura `Width`, `Height` y `Color` (`>> Save <<`, guardado en `/ext/apps_data/tagtinker`).
- Solo funcionan etiquetas ESL infrarrojas que coincidan con los dígitos 13–16 del código de barras de 17 caracteres (las RF de 2.4 GHz como VUSION/Hanshow no son compatibles; `+ Scan NFC` no distingue IR de RF).
- Advertencia: muchas ESL infrarrojas guardan firmware y dirección en RAM volátil; retirar o agotar la pila puede borrar permanentemente la etiqueta.
- Opcionalmente conecta un módulo complementario UART en `TX` (`pin 13`) / `RX` (`pin 14`).

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/i12bp8/TagTinker)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/TagTinker)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
