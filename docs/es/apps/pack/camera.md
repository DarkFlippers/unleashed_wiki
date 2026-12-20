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

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `ESP32` |
| **Ruta en SD** | `/ext/apps/GPIO/ESP32/camera.fap` |
| **Autor** | Z4urce |
| **Catálogo oficial** | [Publicado por UFW](https://lab.flipper.net/apps/bt_trigger) |

## Cómo usarla

- Conecta un módulo ESP32-CAM al UART del Flipper (`TX` 13 / `RX` 14).
- Abre `Apps → GPIO → ESP32 → Camera` para ver la imagen en directo y tomar fotos.
- Las imágenes `.bmp` capturadas se guardan en `/ext/DCIM`.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/Z4urce/flipper-camera)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero-camera)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/bt_trigger)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
