---
title: "NRF24 Tool"
description: "Aplicación de utilidades para NRF24L01."
pack: extra
category: "GPIO"
appid: "nrf24tool"
lastUpdated: false
original: ["https://github.com/OuinOuin74/nrf24tool", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24tool"]
---
# NRF24 Tool

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24tool.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Aplicación de utilidades para NRF24L01.

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `NRF24` |
| **Ruta en SD** | `/ext/apps/GPIO/NRF24/nrf24tool.fap` |
| **Autor** | S. Terrier |
| **Versión** | `1.0` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

- Conecta un módulo nRF24L01+ al SPI del Flipper (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) y `B2` (pin 6).
- Abre `Apps → GPIO → NRF24 → NRF24 Tool` y elige `Reception`, `Emission`, `Sniffer` o `Bad Mouse`.
- Las listas de direcciones, ajustes y registros RX/TX están en `/ext/apps_data/nrf24tool/`; `Bad Mouse` usa scripts `.txt` y distribuciones `.kl` de `/ext/badusb`.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/OuinOuin74/nrf24tool)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24tool)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
