---
title: "Deauther v2"
description: "Funciona con ESP8266 Deauther v2 de @SpacehuhnTech (GitHub)."
pack: extra
category: "GPIO"
appid: "esp8266_wifi_deauther_v2"
lastUpdated: false
original: ["https://github.com/Timmotools/flipperzero_esp8266_deautherv2", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wifi_deauther"]
---
# Deauther v2

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esp8266_wifi_deauther_v2.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / ESP8266</span>
</div>

Funciona con ESP8266 Deauther v2 de @SpacehuhnTech (GitHub).

![Captura de pantalla de Deauther v2 en Flipper Zero](/pack/screens/esp8266_wifi_deauther_v2.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `ESP8266` |
| **Ruta en SD** | `/ext/apps/GPIO/ESP8266/esp8266_wifi_deauther_v2.fap` |
| **Autor** | @Timmotools & @xMasterX |
| **Versión** | `1.0` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/Timmotools/flipperzero_esp8266_deautherv2" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta un NodeMCU/ESP8266 flasheado con el firmware estándar SpacehuhnTech ESP8266 Deauther v2: `G` → `GND`, `VIN` → `5V` (pin 1), `RX` → `U_TX` (pin 13), `TX` → `U_RX` (pin 14).
- Abre `Apps → GPIO → ESP8266 → Deauther v2` para escanear objetivos Wi-Fi y lanzar comandos de deauth directamente desde el Flipper.
- No se requiere ningún fork de firmware ESP personalizado: los binarios oficiales de SpacehuhnTech v2 funcionan directamente.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/Timmotools/flipperzero_esp8266_deautherv2)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wifi_deauther)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
