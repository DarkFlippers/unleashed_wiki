---
title: "[NRF24] Sniffer"
description: "Captura direcciones para usarlas con la aplicación NRF24 Mouse Jacker en ataques MouseJack."
pack: base
category: "GPIO"
appid: "nrf24_sniffer"
lastUpdated: false
original: ["https://github.com/mothball187/flipperzero-nrf24/tree/main/mousejacker", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nrfsniff"]
---
# [NRF24] Sniffer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_sniffer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Captura direcciones para usarlas con la aplicación NRF24 Mouse Jacker en ataques MouseJack.

![Captura de pantalla de [NRF24] Sniffer en Flipper Zero](/pack/screens/nrf24_sniffer.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | GPIO |
| **Subcarpeta** | `NRF24` |
| **Ruta en SD** | `/ext/apps/GPIO/NRF24/nrf24_sniffer.fap` |
| **Autor** | @mothball187 & @xMasterX |
| **Versión** | `1.1` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

- Conecta un módulo NRF24 por SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) más `B2` (pin 6) y alimentación.
- Abre `Apps → GPIO → NRF24 → [NRF24] Sniffer` para capturar direcciones de periféricos inalámbricos cercanos para `[NRF24] Mouse Jacker`.
- Consulta `/ext/nrfsniff` en la tarjeta SD para ver los datos capturados por la aplicación.

## Guía detallada

- [Leer la guía completa en la wiki para esta aplicación](/es/gpio/nrf24)

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/mothball187/flipperzero-nrf24/tree/main/mousejacker)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nrfsniff)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
