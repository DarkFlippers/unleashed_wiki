---
title: "Channel Scanner"
description: "Escanea la banda de 2.4 GHz para analizar el uso de canales."
pack: extra
category: "GPIO"
appid: "nrf24channelscanner"
lastUpdated: false
original: ["https://github.com/htotoo/NRF24ChannelScanner", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24channelscanner"]
---
# Channel Scanner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24channelscanner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Escanea la banda de 2.4 GHz para analizar el uso de canales.

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `NRF24` |
| **Ruta en SD** | `/ext/apps/GPIO/NRF24/nrf24channelscanner.fap` |
| **Autor** | htotoo |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/nrf24channelscanner) |

## Cómo usarla

- Conecta un módulo nRF24L01+ al SPI del Flipper (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS), `B2` (pin 6) y 5V (pin 1) si es necesario.
- Abre `Apps → GPIO → NRF24 → Channel Scanner` para ver en directo la ocupación de canales de 2.4 GHz en todo el espectro.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/htotoo/NRF24ChannelScanner)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24channelscanner)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/nrf24channelscanner)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
