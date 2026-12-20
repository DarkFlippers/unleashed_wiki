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

- Abre `Apps → Sub-GHz → Sensors → wM-Buster`, configura `Mode` (T1/C1/T+C/S1), `Filter`, `Sort by` y `Module` en `Settings` y ejecuta `Scan` (solo RX).
- Añade claves AES-128 modo 5 en `Keys` y activa `Log to SD` para guardar capturas en `/ext/apps_data/wmbuster`.
- Opcionalmente conecta una radio externa por `SPI (A7 MOSI / A6 MISO / B3 SCK / A4 CS)` con `5V GPIO (pin 1)`.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/i12bp8/wmbuster)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wmbuster)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
