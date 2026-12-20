---
title: "NRF24 Batch"
description: "Ejecuta por lotes comandos de escaneo, captura e inyección con nRF24L01+ desde scripts guardados en la tarjeta SD."
pack: extra
category: "GPIO"
appid: "nrf24_batch"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24-batch"]
---
# NRF24 Batch

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_batch.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Ejecuta por lotes comandos de escaneo, captura e inyección con nRF24L01+ desde scripts guardados en la tarjeta SD.

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `NRF24` |
| **Ruta en SD** | `/ext/apps/GPIO/NRF24/nrf24_batch.fap` |
| **Autor** | bolknote |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/hangman) |

## Cómo usarla

- Conecta un módulo nRF24L01+ al SPI del Flipper (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS), `B2` (pin 6) y 5V (pin 1) si es necesario.
- Coloca scripts `.txt` de comandos por lotes en `/ext/nrf24batch`.
- Abre `Apps → GPIO → NRF24 → NRF24 Batch` y selecciona un script para ejecutar pasos automatizados de escaneo, captura o inyección.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24-batch)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/hangman)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
