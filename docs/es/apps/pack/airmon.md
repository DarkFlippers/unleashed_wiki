---
title: "[PMSx003] Airmon"
description: "Lector de sensores Plantower PMSx003."
pack: extra
category: "GPIO"
appid: "airmon"
lastUpdated: false
original: ["https://github.com/3cky/flipperzero-airmon", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/airmon"]
---
# [PMSx003] Airmon

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/airmon.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Lector de sensores Plantower PMSx003.

![Captura de pantalla de [PMSx003] Airmon en Flipper Zero](/pack/screens/airmon.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `Sensors` |
| **Ruta en SD** | `/ext/apps/GPIO/Sensors/airmon.fap` |
| **Autor** | 3cky |
| **Versión** | `1.4` |
| **Catálogo oficial** | [Publicado por UFW](https://lab.flipper.net/apps/airmon) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/3cky/flipperzero-airmon" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta un sensor Plantower `PMS5003`/`PMS7003`/`PMS9003`: pin 1 del Flipper (`5V`) → pin 1 del sensor (`5V`), pin 11 (`GND`) → pin 2 (`GND`), pin 13 (`TX`) → pin 4 (`RX`), pin 14 (`RX`) → pin 5 (`TX`).
- Abre `Apps → GPIO → Sensors → [PMSx003] Airmon` para activar la alimentación GPIO de 5V y supervisar en tiempo real PM1.0/PM2.5/PM10 y el AQI calculado.
- Pulsa `Left`/`Right` para alternar entre los modos de visualización PM y AQI; el LED del Flipper parpadea en cada lectura con un color acorde al AQI actual.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/3cky/flipperzero-airmon)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/airmon)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/airmon)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
