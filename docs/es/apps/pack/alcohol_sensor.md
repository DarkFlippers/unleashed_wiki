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

- Conecta un módulo sensor de alcohol MQ-3 externo a 5V (pin 1), GND y GPIO (`A7` pin 2 / `C3` pin 7) del Flipper.
- Abre `Apps → GPIO → Sensors → MQ-3 Alcometer`, deja que se estabilice la calibración dinámica a cero y realiza pruebas de aliento frente a la escala.
- Las lecturas se registran en `/ext/apps_data/alcohol_sensor/measuring.log`.

## Notas del paquete

Alcoholímetro compatible con un módulo externo sensor de alcohol MQ-3.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/serjantlk/MQ-3-Alcometer)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mq3_alcometer)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
