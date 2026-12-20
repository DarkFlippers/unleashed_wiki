---
title: "YRM100X_PRO"
description: "Lector, grabador, clonador y kit de herramientas para etiquetas UHF RFID."
pack: extra
category: "GPIO"
appid: "yrm100x_pro"
lastUpdated: false
original: ["https://github.com/AlexeySmirnov74/YRM100X_PRO", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/yrm100x_pro"]
---
# YRM100X_PRO

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/yrm100x_pro.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

Lector, grabador, clonador y kit de herramientas para etiquetas UHF RFID.

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `UHF` |
| **Ruta en SD** | `/ext/apps/GPIO/UHF/yrm100x_pro.fap` |
| **Autor** | @AlexeySmirnov74 |
| **Versión** | `1.7` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/yrm100x_pro) |

## Cómo usarla

- Conecta un módulo RFID UHF YRM100X al UART del Flipper (`TX` 13 / `RX` 14) y 5V (pin 1).
- Abre `Apps → GPIO → UHF → YRM100X_PRO`, ajusta `Configure` y ejecuta `Read (Single)`, `Read (Multi)`, `Read Full` o `Read Forever`.
- Usa `Get Info Bank on Tag`, `Check TAG Rewritable` y `Saved Dumps` para escribir, clonar, bloquear o inutilizar etiquetas; los datos se guardan en `/ext/apps_data/yrm100x_pro/`.

## Notas del paquete

Kit de lectura, escritura, clonación, bloqueo y desactivación UHF RFID para el módulo YRM100X.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/AlexeySmirnov74/YRM100X_PRO)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/yrm100x_pro)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/yrm100x_pro)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
