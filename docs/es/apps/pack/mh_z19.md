---
title: "[MH-Z19] CO2 sensor"
description: "Lee la concentración de CO2 en tiempo real en ppm desde un sensor infrarrojo de gas MH-Z19 / MH-Z19B por UART."
pack: extra
category: "GPIO"
appid: "mh_z19"
lastUpdated: false
original: ["https://github.com/meshchaninov/flipper-zero-mh-z19", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mh_z19"]
---
# [MH-Z19] CO2 sensor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mh_z19.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Lee la concentración de CO2 en tiempo real en ppm desde un sensor infrarrojo de gas MH-Z19 / MH-Z19B por UART.

![Captura de pantalla de [MH-Z19] CO2 sensor en Flipper Zero](/pack/screens/mh_z19.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `Sensors` |
| **Ruta en SD** | `/ext/apps/GPIO/Sensors/mh_z19.fap` |
| **Autor** | meshchaninov |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/mh_z19) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/meshchaninov/flipper-zero-mh-z19" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta un sensor de CO2 MH-Z19 o MH-Z19B al GPIO del Flipper: `5V` (pin 1) → `5V`, `GND` (pin 8) → `GND` y `A6` (pin 3) → `PWM`.
- Abre `Apps → GPIO → Sensors → [MH-Z19] CO2 sensor` para leer la concentración de CO2 en ppm en tiempo real en pantalla.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/meshchaninov/flipper-zero-mh-z19)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mh_z19)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/mh_z19)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
