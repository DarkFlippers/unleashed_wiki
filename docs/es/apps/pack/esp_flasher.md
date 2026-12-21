---
title: "ESP Flasher"
description: "Modo QuickFlash y otros cambios por @WillyJL, código del firmware Marauder y código del firmware BlackMagic."
pack: extra
category: "GPIO"
appid: "esp_flasher"
lastUpdated: false
original: ["https://github.com/0xchocolate/flipperzero-esp-flasher", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/esp_flasher"]
---
# ESP Flasher

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esp_flasher.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Modo QuickFlash y otros cambios por @WillyJL, código del firmware Marauder y código del firmware BlackMagic.

![Captura de pantalla de ESP Flasher en Flipper Zero](/pack/screens/esp_flasher.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `ESP32` |
| **Ruta en SD** | `/ext/apps/GPIO/ESP32/esp_flasher.fap` |
| **Autor** | 0xchocolate |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/esp_flasher) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/0xchocolate/flipperzero-esp-flasher" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta un objetivo ESP (`ESP32`, `ESP8266`, `ESP32-S2`/`S3`, `ESP32-C2`/`C3`, `ESP32-H2` o Wi-Fi Devboard) al UART del Flipper (`TX` 13 / `RX` 14), `5V` (pin 1) y pines opcionales de boot/reset.
- Abre `Apps → GPIO → ESP32 → ESP Flasher` para flashear firmware directamente desde la tarjeta SD sin PC usando el modo estándar o `QuickFlash`.
- Para Marauder en la Wi-Fi Devboard, copia los 3 binarios (bootloader `0x1000`, particiones `0x8000`, firmware `0x10000`; `Boot App` no es necesario, mientras que otras placas ESP suelen usar los 4 archivos).
- Úsalo con precaución: los offsets de memoria flash están fijados en código por familia de chip ESP.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/0xchocolate/flipperzero-esp-flasher)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/esp_flasher)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/esp_flasher)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
