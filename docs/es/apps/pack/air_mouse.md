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

![Captura de pantalla de [BMI/LSM] Air Mouse en Flipper Zero](/pack/screens/air_mouse.png)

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

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/ginkage/FlippAirMouse" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta una IMU I2C compatible (`BMI160` en `0x69`, `LSM6DS3` en `0x6A` o `LSM6DSO` en `0x6B`) a `C0` (`SCL`), `C1` (`SDA`), `3.3V` y `GND`, y luego abre `Apps → GPIO → VGM → [BMI/LSM] Air Mouse`.
- Coloca el Flipper plano e inmóvil, ejecuta `Calibration` (2 segundos, se guarda en `/ext/apps_data/air_mouse/calibration.data`) y elige `USB` o `Bluetooth` (`Clear Bluetooth Pairings` para volver a emparejar).
- Sujeta el Flipper con los botones mirando hacia la pantalla y muévelo en el aire para desplazar el cursor.
- Controles: `Up` clic izquierdo, `Down` clic derecho, `OK` clic central y `Left`/`Right` desplazamiento.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/ginkage/FlippAirMouse/)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/airmouse)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/air_mouse)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
