---
title: "Mouse Jacker MS"
description: "Aplicación Mouse Jacker MS para Flipper Zero (GPIO)."
pack: extra
category: "GPIO"
appid: "nrf24_mouse_jacker_ms"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mousejacker_ms"]
---
# Mouse Jacker MS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_mouse_jacker_ms.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Aplicación Mouse Jacker MS para Flipper Zero (GPIO).

![Captura de pantalla de Mouse Jacker MS en Flipper Zero](/pack/screens/nrf24_mouse_jacker_ms.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `NRF24` |
| **Ruta en SD** | `/ext/apps/GPIO/NRF24/nrf24_mouse_jacker_ms.fap` |
| **Autor** | bolknote |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/hangman) |

## Cómo usarla

- Conecta un módulo nRF24L01+ al SPI del Flipper (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) y `B2` (pin 6).
- Coloca scripts `.txt` o archivos de objetivo en `/ext/mousejacker` (o registros de captura en `/ext/apps_data/nrf24_sniffer_ms`).
- Abre `Apps → GPIO → NRF24 → Mouse Jacker MS` para elegir un objetivo y ejecutar payloads.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mousejacker_ms)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/hangman)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
