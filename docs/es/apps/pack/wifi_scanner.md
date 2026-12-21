---
title: "[WiFi] Scanner"
description: "Interfaz para el módulo escáner WiFi basado en ESP8266."
pack: base
category: "GPIO"
appid: "wifi_scanner"
lastUpdated: false
original: ["https://github.com/SequoiaSan/FlipperZero-WiFi-Scanner_Module", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_scanner"]
---
# [WiFi] Scanner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wifi_scanner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Interfaz para el módulo escáner WiFi basado en ESP8266.

![Captura de pantalla de [WiFi] Scanner en Flipper Zero](/pack/screens/wifi_scanner.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | GPIO |
| **Subcarpeta** | `ESP32` |
| **Ruta en SD** | `/ext/apps/GPIO/ESP32/wifi_scanner.fap` |
| **Autor** | @SequoiaSan & @xMasterX |
| **Versión** | `1.1` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/SequoiaSan/FlipperZero-WiFi-Scanner_Module" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta un ESP8266 (p. ej., Wemos D1 Mini, recomendado) o ESP32 flasheado con firmware WiFi Scanner por UART (`TX` pin 13 / `RX` pin 14) y `5V` (`pin 1`).
- Abre `Apps → GPIO → ESP32 → [WiFi] Scanner` y usa `Up`/`Down` en la lista de escaneo para explorar puntos de acceso cercanos.
- Pulsa brevemente `OK` para entrar en modo monitor y localizar un AP concreto, mantén `OK` para volver a escanear o pulsa `Back` para salir.
- En modo monitor, mantén `OK` para reescanear, pulsa brevemente `Back` para volver a la lista o mantén `Back` para salir.

## Guía detallada

- [Leer la guía completa en la wiki para esta aplicación](/es/gpio/esp32)

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/SequoiaSan/FlipperZero-WiFi-Scanner_Module)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_scanner)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
