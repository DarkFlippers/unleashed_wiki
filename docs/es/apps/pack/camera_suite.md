---
title: "[ESP32] Camera Suite"
description: "Aplicación completa de cámara para el módulo ESP32-CAM de Flipper Zero."
pack: base
category: "GPIO"
appid: "camera_suite"
lastUpdated: false
original: ["https://github.com/CodyTolene/Flipper-Zero-Cam", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/camera_suite"]
---
# [ESP32] Camera Suite

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/camera_suite.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Aplicación completa de cámara para el módulo ESP32-CAM de Flipper Zero.

![Captura de pantalla de [ESP32] Camera Suite en Flipper Zero](/pack/screens/camera_suite.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | GPIO |
| **Subcarpeta** | `ESP32` |
| **Ruta en SD** | `/ext/apps/GPIO/ESP32/camera_suite.fap` |
| **Autor** | @CodyTolene @Z4urce @leedave @rnadyrshin |
| **Versión** | `1.9` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/camera_suite) |

## Cómo usarla

- Conecta un módulo ESP32-CAM por UART (`TX 13` / `RX 14`) y luego abre `Apps → GPIO → ESP32 → [ESP32] Camera Suite`.
- Elige `Stream Camera to Screen` para ver en directo, o abre `Camera Settings` para ajustar `Orientation`, `Dithering Type` y `Flash`.
- Configura las alertas en `Application Settings` o consulta `Camera Suite Guide`; las fotos `.bmp` capturadas se guardan en `/ext/DCIM`.

## Guía detallada

- [Leer la guía completa en la wiki para esta aplicación](/es/gpio/esp32)

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/CodyTolene/Flipper-Zero-Cam)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/camera_suite)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/camera_suite)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
