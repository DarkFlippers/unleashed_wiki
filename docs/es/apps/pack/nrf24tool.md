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

![Captura de pantalla de NRF24 Tool en Flipper Zero](/pack/screens/nrf24tool.png)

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

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/OuinOuin74/nrf24tool" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta un módulo nRF24L01+ al SPI del Flipper (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) y `B2` (pin 6), y abre `Apps → GPIO → NRF24 → NRF24 Tool`.
- Usa `Emission` (TX) para enviar paquetes personalizados en hex, ASCII o por lotes desde un archivo de texto con registro, y `Reception` (RX) para capturar paquetes (`OK` alterna vista hex/ASCII).
- Usa `Sniffer` para detectar y guardar pasivamente direcciones de receptores Unifying y luego ejecuta `Bad Mouse` para inyectar scripts de teclado.
- Las listas de direcciones, ajustes y registros RX/TX se guardan en `/ext/apps_data/nrf24tool/`; `Bad Mouse` usa scripts `.txt` y distribuciones `.kl` de `/ext/badusb`.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/OuinOuin74/nrf24tool)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24tool)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
