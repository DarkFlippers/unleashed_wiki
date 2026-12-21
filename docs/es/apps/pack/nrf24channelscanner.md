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

![Captura de pantalla de Channel Scanner en Flipper Zero](/pack/screens/nrf24channelscanner.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `NRF24` |
| **Ruta en SD** | `/ext/apps/GPIO/NRF24/nrf24channelscanner.fap` |
| **Autor** | htotoo |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/nrf24channelscanner) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/htotoo/NRF24ChannelScanner" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta un módulo nRF24L01+: `2/A7`→MOSI, `3/A6`→MISO, `4/A4`→CSN, `5/B3`→SCK, `6/B2`→CE, `8/GND`→GND, `9/3V3`→VCC (IRQ sin conectar; añade un condensador de 3.3–10 µF entre VCC/GND si falla).
- Abre `Apps → GPIO → NRF24 → Channel Scanner`, pulsa brevemente `OK` para iniciar/detener un barrido o mantén `OK` para escaneo infinito hasta detenerlo.
- Al detenerlo, pulsa `Left`/`Right` para inspeccionar frecuencias de canal (toque avanza 1, mantener avanza 10); usa `Up`/`Down` para cambiar el tiempo de permanencia por canal (recomendado `150 us`).
- Mantén pulsado `Back` para salir.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/htotoo/NRF24ChannelScanner)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24channelscanner)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/nrf24channelscanner)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
