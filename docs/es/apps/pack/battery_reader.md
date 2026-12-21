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

![Captura de pantalla de I2C BMS Reader en Flipper Zero](/pack/screens/battery_reader.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Ruta en SD** | `/ext/apps/GPIO/battery_reader.fap` |
| **Autor** | gazirov |
| **Versión** | `0.4.0` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/gazirov/battery_reader" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta la interfaz SMBus/I2C de una batería inteligente (solo lógica 3.3V) al Flipper en `C0` (pin 16, `SCL`), `C1` (pin 15, `SDA`) y `GND`; alimenta la batería desde su propio pack, nunca desde el GPIO del Flipper.
- Abre `Apps → GPIO → I2C BMS Reader` para escanear el bus, leer métricas SBS (voltaje, corriente, carga, capacidad, ciclos, voltajes por celda) y exportar informes fechados a la tarjeta SD.
- Detecta automáticamente perfiles DJI `BQ40z307`/`BQ9003` y `BQ30z55`/`BQ30z554` con preajustes DJI/TI de `Unseal` y `Full Access`, `Clear PF` manteniendo pulsado para confirmar y `Seal / Reset Access`.
- Seguridad: repara fallos físicos antes de limpiar PF, vuelve a sellar siempre tras el mantenimiento y evita packs dañados; las escrituras BQ30 se bloquean si alguna celda está `< 3600 mV`, `> 4400 mV` o con diferencia `> 200 mV`.

## Notas del paquete

Lector de baterías SBS y herramienta de servicio para controladores TI BQ30/BQ40 (por I2C).

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/gazirov/battery_reader)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/battery_reader)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
