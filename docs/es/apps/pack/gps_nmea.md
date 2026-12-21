---
title: "[NMEA] GPS"
description: "Funciona con módulos GPS por UART usando el protocolo NMEA."
pack: base
category: "GPIO"
appid: "gps_nmea"
lastUpdated: false
original: ["https://github.com/ezod/flipperzero-gps", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/gps_nmea_uart"]
---
# [NMEA] GPS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gps_nmea.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">GPIO / GPS</span>
</div>

Funciona con módulos GPS por UART usando el protocolo NMEA.

![Captura de pantalla de [NMEA] GPS en Flipper Zero](/pack/screens/gps_nmea.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | GPIO |
| **Subcarpeta** | `GPS` |
| **Ruta en SD** | `/ext/apps/GPIO/GPS/gps_nmea.fap` |
| **Autor** | @ezod & @xMasterX |
| **Versión** | `1.5` |
| **Catálogo oficial** | [Publicado por UFW](https://lab.flipper.net/apps/gps_nmea) |

## Cómo usarla

- Conecta un módulo GPS NMEA 0183 a `3.3V` (pin 9), `GND` (pin 11), `TX` (pin 13) y `RX` (pin 14), y abre `Apps → GPIO → GPS → [NMEA] GPS`.
- Mantén pulsado `Up` para cambiar la velocidad en baudios (`4800`–`115200`, por defecto `9600`) y mantén pulsado `Right` para alternar la velocidad entre nudos y km/h.
- Pulsa `OK` para alternar la retroiluminación siempre encendida y mantén pulsado `Back` para salir.

## Notas del paquete

Funciona con el módulo `NMEA 0183` por UART (pines 13TX, 14RX, GND en el Flipper).

## Guía detallada

- [Leer la guía completa en la wiki para esta aplicación](/es/gpio/gps)

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/ezod/flipperzero-gps)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/gps_nmea_uart)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/gps_nmea)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
