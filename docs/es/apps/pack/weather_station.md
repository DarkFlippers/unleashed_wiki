---
title: "Weather Station"
description: "Recibe datos meteorológicos de una amplia gama de sensores remotos Sub-1GHz compatibles."
pack: base
category: "Sub-GHz"
appid: "weather_station"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/weather_station"]
---
# Weather Station

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/weather_station.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Sensors</span>
</div>

Recibe datos meteorológicos de una amplia gama de sensores remotos Sub-1GHz compatibles.

![Captura de pantalla de Weather Station en Flipper Zero](/pack/screens/weather_station.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | Sub-GHz |
| **Subcarpeta** | `Sensors` |
| **Ruta en SD** | `/ext/apps/Sub-GHz/Sensors/weather_station.fap` |
| **Versión** | `2.2` |
| **Catálogo oficial** | [Oficial (OFW)](https://lab.flipper.net/apps/weather_station) |

## Cómo usarla

- Abre `Apps → Sub-GHz → Sensors → Weather Station` y elige `Read Weather Station` para recibir sensores meteorológicos Sub-GHz cercanos.
- Ajusta `Frequency`, `Hopping` y `Modulation` (CC1101 interno o externo), o usa `Lock Keyboard` durante escuchas desatendidas.
- Elige `Read RAW File` para decodificar paquetes meteorológicos desde una captura RAW `.sub` guardada en `/ext/subghz`.

## Notas del paquete

Compatibilidad con radio externa añadida + lectura de archivos RAW (decodifica sensores desde una grabación Sub-GHz RAW guardada) por @Lechnio.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/weather_station)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/weather_station)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
