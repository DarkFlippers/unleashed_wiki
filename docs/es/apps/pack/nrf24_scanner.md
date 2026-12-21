---
title: "NRF24 Scanner"
description: "Escanea canales de 2.4 GHz con nRF24L01+ para descubrir dispositivos inalámbricos activos y registrar sus direcciones."
pack: extra
category: "GPIO"
appid: "nrf24_scanner"
lastUpdated: false
original: ["https://github.com/vad7/nrf24scan", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24scan"]
---
# NRF24 Scanner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_scanner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Escanea canales de 2.4 GHz con nRF24L01+ para descubrir dispositivos inalámbricos activos y registrar sus direcciones.

![Captura de pantalla de NRF24 Scanner en Flipper Zero](/pack/screens/nrf24_scanner.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `NRF24` |
| **Ruta en SD** | `/ext/apps/GPIO/NRF24/nrf24_scanner.fap` |
| **Autor** | vad7 |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/vad7/nrf24scan" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta un módulo nRF24L01+ al GPIO del Flipper: `2/A7`→MOSI, `3/A6`→MISO, `4/A4`→CSN, `5/B3`→SCK, `6/B2`→CE, `8/GND`→GND, `9/3V3`→VCC (deja IRQ sin conectar; añade un condensador de 3.3–10 µF entre VCC/GND si es inestable).
- Abre `Apps → GPIO → NRF24 → NRF24 Scanner`; arranca en modo `sniff` buscando paquetes Enhanced ShockBurst válidos o crudos (payload RAW máx. de 23 bytes).
- Usa `Up`/`Down` para navegar menús, `Left`/`Right` para ajustar opciones (CRC de 1/2 bytes, ESB, payload mínimo) o vista de lista, toque en `OK` para elegir modo y pulsación larga en `OK` para acciones secundarias.
- Las direcciones detectadas y registros se guardan como `.txt` en `/ext/nrf24scan` y pueden reenviarse.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/vad7/nrf24scan)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24scan)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
