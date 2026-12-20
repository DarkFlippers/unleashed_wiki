---
title: "GPS Track"
description: "Rastreador GPS NMEA con navegación por rastro de puntos."
pack: extra
category: "GPIO"
appid: "gps_track"
lastUpdated: false
original: ["https://github.com/xumbax/GPS-Track", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gps_track"]
---
# GPS Track

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gps_track.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / GPS</span>
</div>

Rastreador GPS NMEA con navegación por rastro de puntos.

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `GPS` |
| **Ruta en SD** | `/ext/apps/GPIO/GPS/gps_track.fap` |
| **Autor** | xumbax |
| **Versión** | `1.0` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

- Conecta un receptor GPS NMEA externo al UART del Flipper (`TX` 13 / `RX` 14) y 5V (pin 1).
- Abre `Apps → GPIO → GPS → GPS Track` para ver posiciones GPS en directo y seguir navegación por rastro; los datos se guardan en `/ext/apps_data`.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/xumbax/GPS-Track)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gps_track)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
