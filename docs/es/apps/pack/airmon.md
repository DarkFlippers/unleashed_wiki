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

- Conecta un sensor Plantower PMS5003/PMS7003/PMS9003: pin 1 del Flipper (5V) → 5V, pin 11 → GND, pin 13 (TX) → RX del sensor, pin 14 (RX) → TX del sensor.
- Abre `Apps → GPIO → Sensors → [PMSx003] Airmon` para activar la alimentación GPIO de 5V y supervisar lecturas de calidad del aire en directo por UART.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/3cky/flipperzero-airmon)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/airmon)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/airmon)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
