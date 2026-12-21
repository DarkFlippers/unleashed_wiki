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

![Captura de pantalla de [INA2xx] INA Meter en Flipper Zero](/pack/screens/ina_meter.png)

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

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/cepetr/flipper-tina" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta un sensor I2C TI `INA219`, `INA226` o `INA228` a `C0` (`SCL`, pin 16) y `C1` (`SDA`, pin 15) (consulta `Wiring info` en la app).
- Abre `Apps → GPIO → Sensors → [INA2xx] INA Meter`; pulsa `Left` para configurar (`Sensor Type`, `I2C Address`, `Shunt`, `V/I Precision`, `Averaging` en `/ext/apps_data/ina_meter/config.ini`) y `Back` para el medidor.
- Mantén pulsado `Down` en la pantalla del medidor para alternar rápido entre dos valores de resistencia shunt sin volver a entrar en ajustes.
- Elige preajustes de precisión `Low`/`Medium`/`High`/`Max` (`Averaging` `256`/`1024` en INA226/INA228) y graba registros CSV fechados en `/ext/apps_data/ina_meter/logs/`.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/cepetr/flipper-tina)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper-tina)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/ina_meter)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
