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

![Captura de pantalla de GPS Track en Flipper Zero](/pack/screens/gps_track.png)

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

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/xumbax/GPS-Track" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta un módulo GPS NMEA 0183 al GPIO del Flipper: `VCC` → pin `9` (`3.3V`), `GND` → pin `11`, `TX` del GPS → pin `14` (`RX`) y `RX` del GPS opcional → pin `13` (`TX`).
- Abre `Apps → GPIO → GPS → GPS Track` para ver coordenadas, velocidad, rumbo, altitud, satélites y hora local; el LED parpadea en rojo (sin señal), azul (señal sin fijación) o verde (fijación).
- Usa `Breadcrumbs (CRUMBS)` para registrar puntos automáticamente (1 min tras fijar, luego cada 10 min / ≥50 m) y volver sobre tus pasos con flecha + LED (verde <15°, amarillo/cian 15–45°, magenta/azul 45–90°, rojo >90°).
- Admite medición de área (hasta 30 vértices adaptativos en v2.0) o diagnósticos de volcado NMEA (v1.0); los datos se guardan en `/ext/apps_data`.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/xumbax/GPS-Track)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gps_track)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
