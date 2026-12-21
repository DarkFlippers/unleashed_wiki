---
title: "[ESP8266] Deauther"
description: "Interfaz para el módulo DSTIKE Deauther, basado en ESP8266."
pack: base
category: "GPIO"
appid: "esp8266_deauther"
lastUpdated: false
original: ["https://github.com/SequoiaSan/FlipperZero-Wifi-ESP8266-Deauther-Module", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/esp8266_deauth"]
---
# [ESP8266] Deauther

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esp8266_deauther.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">GPIO / ESP8266</span>
</div>

Interfaz para el módulo DSTIKE Deauther, basado en ESP8266.

![Captura de pantalla de [ESP8266] Deauther en Flipper Zero](/pack/screens/esp8266_deauther.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | GPIO |
| **Subcarpeta** | `ESP8266` |
| **Ruta en SD** | `/ext/apps/GPIO/ESP8266/esp8266_deauther.fap` |
| **Autor** | @SequoiaSan & @xMasterX |
| **Versión** | `1.1` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/SequoiaSan/FlipperZero-Wifi-ESP8266-Deauther-Module" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta una placa DSTIKE Deauther o Wemos D1 Mini (flasheada con el `.bin` ESP8266 complementario) al UART del Flipper (`TX` 13 / `RX` 14) y `5V` (pin 1).
- Abre `Apps → GPIO → ESP8266 → [ESP8266] Deauther` para escanear redes Wi-Fi y ejecutar acciones de deauth.
- Controles: `Up`/`Down` navegan listas (mantén para desplazamiento continuo), `OK` selecciona, `Back` sube un nivel de menú y mantener `Back` sale de la app.

## Guía detallada

- [Leer la guía completa en la wiki para esta aplicación](/es/gpio/esp32)

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/SequoiaSan/FlipperZero-Wifi-ESP8266-Deauther-Module)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/esp8266_deauth)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
