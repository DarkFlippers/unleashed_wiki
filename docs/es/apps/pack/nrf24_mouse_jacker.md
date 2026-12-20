---
title: "[NRF24] Mouse Jacker"
description: "Funciona junto con la aplicación NRF24 Sniffer para realizar ataques MouseJack."
pack: base
category: "GPIO"
appid: "nrf24_mouse_jacker"
lastUpdated: false
original: ["https://github.com/mothball187/flipperzero-nrf24/tree/main/mousejacker", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/mousejacker"]
---
# [NRF24] Mouse Jacker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_mouse_jacker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Funciona junto con la aplicación NRF24 Sniffer para realizar ataques MouseJack.

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | GPIO |
| **Subcarpeta** | `NRF24` |
| **Ruta en SD** | `/ext/apps/GPIO/NRF24/nrf24_mouse_jacker.fap` |
| **Autor** | @mothball187 & @xMasterX |
| **Versión** | `1.2` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

- Conecta un módulo NRF24 por SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) más `B2` (pin 6) y alimentación.
- Captura primero las direcciones objetivo con `[NRF24] Sniffer` en `/ext/apps_data/nrf24_sniffer/addresses.txt`.
- Abre `Apps → GPIO → NRF24 → [NRF24] Mouse Jacker`, elige una dirección objetivo y selecciona un payload `.txt` desde `/ext/badusb`.

## Cómo conseguirla

Preinstalada en la compilación estándar de Unleashed y en la compilación e. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/mothball187/flipperzero-nrf24/tree/main/mousejacker)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/mousejacker)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
