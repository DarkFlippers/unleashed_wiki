---
title: "wM-Buster"
description: "Receptor europeo wM-Bus: T1/C1/T+C/S1, AES-128 modo 5, OMS DIF/VIF y controladores de fabricantes. Solo recepción (RX)."
pack: extra
category: "Sub-GHz"
appid: "wmbuster"
lastUpdated: false
original: ["https://github.com/i12bp8/wmbuster", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wmbuster"]
---
# wM-Buster

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wmbuster.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Sensors</span>
</div>

Receptor europeo wM-Bus: T1/C1/T+C/S1, AES-128 modo 5, OMS DIF/VIF y controladores de fabricantes. Solo recepción (RX).

![Captura de pantalla de wM-Buster en Flipper Zero](/pack/screens/wmbuster.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Sub-GHz |
| **Subcarpeta** | `Sensors` |
| **Ruta en SD** | `/ext/apps/Sub-GHz/Sensors/wmbuster.fap` |
| **Autor** | wm-buster |
| **Versión** | `1.0` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/i12bp8/wmbuster" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Sub-GHz → Sensors → wM-Buster` para escuchar pasivamente contadores europeos wireless M-Bus de 868 MHz (estrictamente solo recepción; úsalo solo en contadores propios).
- Configura `Mode` (`T+C` por defecto decodifica T1 y C1, o `T1`/`C1`/`S1`), `Filter`, `Sort by` y `Module` en `Settings`, y ejecuta `Scan`.
- Selecciona cualquier contador en la lista RSSI/paquetes para inspeccionar valores EN 13757-3 analizados, hex sin procesar y estadísticas de trama.
- Añade claves AES-128 modo 5 en `Keys` (o coloca `keys.csv` en la SD) y activa `Log to SD` para guardar telegramas en `/ext/apps_data/wmbuster/` para `wmbusmeters`/`rtl_433`.
- Un CC1101 externo opcional se conecta por `SPI` (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) y `5V` (`pin 1`).

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/i12bp8/wmbuster)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wmbuster)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
