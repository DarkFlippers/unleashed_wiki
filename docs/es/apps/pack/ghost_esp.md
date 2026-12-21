---
title: "Ghost ESP"
description: "Aplicación complementaria para el firmware Ghost ESP en una placa ESP32 externa: escaneo Wi-Fi y BLE, ataques y herramientas de paquetes."
pack: extra
category: "GPIO"
appid: "ghost_esp"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ghost_esp_app"]
---
# Ghost ESP

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ghost_esp.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Aplicación complementaria para el firmware Ghost ESP en una placa ESP32 externa: escaneo Wi-Fi y BLE, ataques y herramientas de paquetes.

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `ESP32` |
| **Ruta en SD** | `/ext/apps/GPIO/ESP32/ghost_esp.fap` |
| **Autor** | bolknote |
| **Versión** | `1.8.1` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/hangman) |

## Cómo usarla

- Conecta una placa ESP32 con firmware Ghost ESP por UART (`TX` 13 / `RX` 14) o LPUART (`C0`/`C1`), con 5V (pin 1) si es necesario.
- Abre `Apps → GPIO → ESP32 → Ghost ESP` para usar `Network Scan`, `Evil Portal`, `WiFi Connection`, `AirTag`, `Flipper & Skimmer` e `IoT Control`.
- Guarda el HTML del portal en `/ext/apps_data/ghost/html`; los registros, capturas y `settings.ini` se almacenan en `/ext/apps_data/ghost_esp/`.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ghost_esp_app)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/hangman)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
