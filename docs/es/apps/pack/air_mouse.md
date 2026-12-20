---
title: "[BMI/LSM] Air Mouse"
description: "Controla el cursor del ratón del ordenador inclinando el Flipper Zero con un sensor IMU externo BMI160 o LSM6DS3 por GPIO."
pack: extra
category: "GPIO"
appid: "air_mouse"
lastUpdated: false
original: ["https://github.com/ginkage/FlippAirMouse/", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/airmouse"]
---
# [BMI/LSM] Air Mouse

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/air_mouse.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / VGM</span>
</div>

Controla el cursor del ratón del ordenador inclinando el Flipper Zero con un sensor IMU externo BMI160 o LSM6DS3 por GPIO.

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `VGM` |
| **Ruta en SD** | `/ext/apps/GPIO/VGM/air_mouse.fap` |
| **Autor** | ginkage |
| **Versión** | `1.4` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/air_mouse) |

## Cómo usarla

- Conecta un sensor IMU externo BMI160 o LSM6DS3 a I2C (`C0` SCL, `C1` SDA, `3.3V`, `GND`) y luego abre `Apps → GPIO → VGM → [BMI/LSM] Air Mouse`.
- Ejecuta primero `Calibration` (se guarda en `/ext/apps_data/air_mouse/calibration.data`), luego elige `Bluetooth` o `USB` para mover el cursor inclinando el Flipper.
- Usa `Clear Bluetooth Pairings` cuando emparejes con un nuevo equipo.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/ginkage/FlippAirMouse/)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/airmouse)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/air_mouse)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
