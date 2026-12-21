---
title: "[ESP32] WiFi Marauder"
description: "Requiere una placa de desarrollo conectada con el firmware Marauder. Consulta las instrucciones de instalación de UberGuidoZ aquí."
pack: base
category: "GPIO"
appid: "esp32_wifi_marauder"
lastUpdated: false
original: ["https://github.com/0xchocolate/flipperzero-wifi-marauder", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_marauder_companion"]
---
# [ESP32] WiFi Marauder

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esp32_wifi_marauder.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Requiere una placa de desarrollo conectada con el firmware Marauder. Consulta las instrucciones de instalación de UberGuidoZ aquí.

![Captura de pantalla de [ESP32] WiFi Marauder en Flipper Zero](/pack/screens/esp32_wifi_marauder.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | GPIO |
| **Subcarpeta** | `ESP32` |
| **Ruta en SD** | `/ext/apps/GPIO/ESP32/esp32_wifi_marauder.fap` |
| **Autor** | 0xchocolate |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/esp32_wifi_marauder) |

## Cómo usarla

- Conecta una placa ESP32 con firmware Marauder por UART (`TX 13` / `RX 14`) y GPIO `5V` (pin 1).
- Abre `Apps → GPIO → ESP32 → [ESP32] WiFi Marauder`, ejecuta `Scan` y `Select`, y después inicia tareas de `Sniff`, `Deauth`, `Probe` o `Beacon`.
- Guarda registros de consola o capturas `.pcap` directamente en la tarjeta SD al usar una compilación de Marauder compilada con `WRITE_PACKETS_SERIAL`.

## Notas del paquete

Guardado de .pcap en la microSD del Flipper por tcpassos -> Solo con compilación personalizada de Marauder (es necesario descomentar "#define WRITE_PACKETS_SERIAL" en configs.h del firmware Marauder y compilarlo para la placa WiFi). O descarga la compilación precompilada -> Descargar esp32_marauder_ver_flipper_sd_serial.bin.

## Guía detallada

- [Leer la guía completa en la wiki para esta aplicación](/es/gpio/esp32)

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/0xchocolate/flipperzero-wifi-marauder)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_marauder_companion)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/esp32_wifi_marauder)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
