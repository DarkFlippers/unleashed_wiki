---
title: "I2C BMS Reader"
description: "Lector de baterías SBS y herramienta de servicio para controladores TI BQ30/BQ40."
pack: extra
category: "GPIO"
appid: "battery_reader"
lastUpdated: false
original: ["https://github.com/gazirov/battery_reader", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/battery_reader"]
---
# I2C BMS Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/battery_reader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Lector de baterías SBS y herramienta de servicio para controladores TI BQ30/BQ40.

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Ruta en SD** | `/ext/apps/GPIO/battery_reader.fap` |
| **Autor** | gazirov |
| **Versión** | `0.4.0` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

- Conecta la interfaz SMBus/I2C de una batería inteligente TI BQ30/BQ40 a `C0` (pin 16, SCL), `C1` (pin 15, SDA) y GND del Flipper.
- Abre `Apps → GPIO → I2C BMS Reader` para leer métricas SBS de la batería y ejecutar operaciones de servicio.

## Notas del paquete

Lector de baterías SBS y herramienta de servicio para controladores TI BQ30/BQ40 (por I2C).

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/gazirov/battery_reader)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/battery_reader)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
