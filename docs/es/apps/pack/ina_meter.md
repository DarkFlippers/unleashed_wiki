---
title: "[INA2xx] INA Meter"
description: "Aplicación para leer sensores TI INAxxx."
pack: extra
category: "GPIO"
appid: "ina_meter"
lastUpdated: false
original: ["https://github.com/cepetr/flipper-tina", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper-tina"]
---
# [INA2xx] INA Meter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ina_meter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Aplicación para leer sensores TI INAxxx.

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `Sensors` |
| **Ruta en SD** | `/ext/apps/GPIO/Sensors/ina_meter.fap` |
| **Autor** | cepetr |
| **Versión** | `0.8` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/ina_meter) |

## Cómo usarla

- Abre `Apps → GPIO → Sensors → [INA2xx] INA Meter` y consulta `Wiring info` para conectar tu sensor TI INA2xx por I2C (`C0` SCL / `C1` SDA).
- Configura `Sensor Type`, `I2C Address`, `Shunt Resistor`, `V Precision`, `I Precision` y `Averaging` (guardado en `/ext/apps_data/ina_meter/config.ini`).
- Supervisa mediciones de voltaje, corriente y potencia en tiempo real en pantalla.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/cepetr/flipper-tina)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper-tina)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/ina_meter)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
