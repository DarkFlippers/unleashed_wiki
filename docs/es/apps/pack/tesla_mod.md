---
title: "Tesla Mod"
description: "Kit de herramientas CAN bus para Tesla: omisión de restricción regional FSD, eliminación de avisos de volante, panel BMS y más. Requiere módulo CAN."
pack: extra
category: "GPIO"
appid: "tesla_mod"
lastUpdated: false
original: ["https://github.com/hypery11/flipper-tesla-fsd", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_tesla_mod"]
---
# Tesla Mod

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tesla_mod.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Kit de herramientas CAN bus para Tesla: omisión de restricción regional FSD, eliminación de avisos de volante, panel BMS y más. Requiere módulo CAN.

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Ruta en SD** | `/ext/apps/GPIO/tesla_mod.fap` |
| **Autor** | hypery11 |
| **Versión** | `2.16.1` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

- Conecta una placa adicional CAN al GPIO del Flipper (`A4`, `A6`, `A7`, `B3`) y conéctala al bus CAN del vehículo.
- Abre `Apps → GPIO → Tesla Mod`, elige `HW3` o `HW4 (FSD V14)` y usa el panel BMS o los controles del vehículo (`Hazard Lights`, `Auto Wipers Off`, etc.).
- Las capturas (`.bin`, `.json`) se guardan en `/ext/apps_data/tesla_mod/captures`.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/hypery11/flipper-tesla-fsd)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_tesla_mod)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
