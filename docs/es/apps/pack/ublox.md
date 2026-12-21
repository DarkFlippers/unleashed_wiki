---
title: "u-blox GPS"
description: "Aplicación para mostrar y registrar datos de módulos GPS u-blox por I2C."
pack: extra
category: "GPIO"
appid: "ublox"
lastUpdated: false
original: ["https://github.com/liamhays/ublox", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ublox"]
---
# u-blox GPS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ublox.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / GPS</span>
</div>

Aplicación para mostrar y registrar datos de módulos GPS u-blox por I2C.

![Captura de pantalla de u-blox GPS en Flipper Zero](/pack/screens/ublox.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `GPS` |
| **Ruta en SD** | `/ext/apps/GPIO/GPS/ublox.fap` |
| **Autor** | liamur |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/ublox) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/liamhays/ublox" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta un GPS u-blox UBX v15+ (p. ej., SAM-M8Q, NEO-M9N, MAX-M10S) por I2C: `3V3` (rojo), `GND` (negro), `C1` `SDA` (azul) y `C0` `SCL` (amarillo).
- Abre `Apps → GPIO → GPS → u-blox GPS` y selecciona `Data Display` para telemetría en vivo (lectura completa `Handheld` o vista `Car` de fuente grande, con las unidades métricas/imperiales del Flipper).
- Pulsa `Right` en la pantalla de datos para alternar el registro de rutas `.kml`, o usa `Sync Time to GPS` en el menú para sincronizar el reloj del Flipper.
- Ajusta `Refresh Rate`, `Display Mode`, `Platform Model` y `Odo Mode` en la app (consulta `Wiring` en cualquier momento para ver el pinout).

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/liamhays/ublox)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ublox)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/ublox)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
