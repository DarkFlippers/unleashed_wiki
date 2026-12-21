---
title: "Nearby Files"
description: "Explorador de archivos con GPS que muestra los archivos ordenados por distancia respecto a tu ubicación actual."
pack: base
category: "GPIO"
appid: "nearby_files"
lastUpdated: false
original: ["https://github.com/Stichoza/flipper-nearby-files", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nearby_files"]
---
# Nearby Files

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nearby_files.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">GPIO / GPS</span>
</div>

Explorador de archivos con GPS que muestra los archivos ordenados por distancia respecto a tu ubicación actual.

![Captura de pantalla de Nearby Files en Flipper Zero](/pack/screens/nearby_files.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | GPIO |
| **Subcarpeta** | `GPS` |
| **Ruta en SD** | `/ext/apps/GPIO/GPS/nearby_files.fap` |
| **Autor** | Stichoza |
| **Versión** | `1.8` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/nearby_files) |

## Cómo usarla

- Abre `Apps → GPIO → GPS → Nearby Files` y elige `UART module (NMEA)` o `Companion app (RPC)` junto con la velocidad en baudios correspondiente.
- Para GPS por UART, conecta `3.3V` (pin 9), `GND` (pin 11), `TX 13` al RX del GPS y `RX 14` al TX del GPS (pon `Listen UART` en `None` si es inestable).
- Explora archivos `.sub`, `.nfc`, `.rfid` e `.ibtn` geoetiquetados ordenados por distancia y pulsa en cualquiera para abrir su aplicación nativa.

## Notas del paquete

Con opción para añadir a archivo y ajustes de velocidad en baudios del GPS.

## Guía detallada

- [Leer la guía completa en la wiki para esta aplicación](/es/apps/nearby-files)

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/Stichoza/flipper-nearby-files)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nearby_files)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/nearby_files)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
