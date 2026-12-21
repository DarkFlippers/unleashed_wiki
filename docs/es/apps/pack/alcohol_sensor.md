---
title: "MQ-3 Alcometer"
description: "Alcoholímetro con sensor MQ-3, calibración dinámica a cero y escala de nivel de intoxicación."
pack: extra
category: "GPIO"
appid: "alcohol_sensor"
lastUpdated: false
original: ["https://github.com/serjantlk/MQ-3-Alcometer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mq3_alcometer"]
---
# MQ-3 Alcometer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/alcohol_sensor.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Alcoholímetro con sensor MQ-3, calibración dinámica a cero y escala de nivel de intoxicación.

![Captura de pantalla de MQ-3 Alcometer en Flipper Zero](/pack/screens/alcohol_sensor.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `Sensors` |
| **Ruta en SD** | `/ext/apps/GPIO/Sensors/alcohol_sensor.fap` |
| **Autor** | Serjantlk |
| **Versión** | `1.0.0` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/serjantlk/MQ-3-Alcometer" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta un módulo MQ-3: `VCC` → pin 1 (`5V`), `GND` → pin 8 (`GND`), `HEATER` → `A7` (pin 2), `AOUT` → `C3` (pin 7, ADC; usa un divisor de tensión para que `AOUT` nunca supere `2.048V`).
- Abre `Apps → GPIO → Sensors → MQ-3 Alcometer`, pulsa `OK` para el calentamiento de 30 segundos con calibración a cero automática, pulsa `OK` de nuevo y sopla durante los 10 segundos de medición.
- El resultado muestra la concentración pico, escala de intoxicación de 5 niveles (`Sober` a `Critical`) y tiempo estimado de sobriedad; el calentador se apaga automáticamente tras 60 s inactivo.
- Controles: `OK` inicia una nueva prueba, `Back` vuelve/sale, `Left` abre el historial de mediciones (`Up`/`Down` desplazan, `OK` borra con confirmación).
- Las mediciones se añaden a `/ext/apps_data/alcohol_sensor/measuring.log` con formato `DD.MM.YY HH:MM - X.XXX mg/l`.

## Notas del paquete

Alcoholímetro compatible con un módulo externo sensor de alcohol MQ-3.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/serjantlk/MQ-3-Alcometer)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mq3_alcometer)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
