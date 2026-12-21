---
title: "Camera"
description: "Vista en directo y captura de fotos con ESP32-CAM."
pack: extra
category: "GPIO"
appid: "camera"
lastUpdated: false
original: ["https://github.com/Z4urce/flipper-camera", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero-camera"]
---
# Camera

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/camera.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Vista en directo y captura de fotos con ESP32-CAM.

![Captura de pantalla de Camera en Flipper Zero](/pack/screens/camera.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `ESP32` |
| **Ruta en SD** | `/ext/apps/GPIO/ESP32/camera.fap` |
| **Autor** | Z4urce |
| **Catálogo oficial** | [Publicado por UFW](https://lab.flipper.net/apps/bt_trigger) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/Z4urce/flipper-camera" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta un módulo `ESP32-CAM` al UART del Flipper (`TX` 13 / `RX` 14) y abre `Apps → GPIO → ESP32 → Camera` para ver la vista previa en directo.
- Controles: `Up`/`Down` ajustan el contraste, `Left` invierte colores, `Right` alterna el tramado, `OK` captura una foto y `Back` cierra la app.
- Las fotos `.bmp` capturadas se guardan en `/ext/DCIM`.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/Z4urce/flipper-camera)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero-camera)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/bt_trigger)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
