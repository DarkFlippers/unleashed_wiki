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

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `GPS` |
| **Ruta en SD** | `/ext/apps/GPIO/GPS/ublox.fap` |
| **Autor** | liamur |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/ublox) |

## Cómo usarla

- Abre `Apps → GPIO → GPS → u-blox GPS` y consulta `Wiring` para conectar un módulo GPS u-blox a I2C (`C0` SCL / `C1` SDA).
- Selecciona `Data Display` para telemetría en directo, `Sync Time to GPS` para sincronizar el reloj del Flipper o ajusta `Refresh Rate`, `Display Mode`, `Platform Model` y `Odo Mode`.
- Las rutas GPS registradas se guardan en formato `.kml`.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/liamhays/ublox)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ublox)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/ublox)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
