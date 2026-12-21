---
title: "Radiation Sensor"
description: "Funciona con el módulo externo RadSens."
pack: extra
category: "GPIO"
appid: "rad_sens"
lastUpdated: false
original: ["https://github.com/sionyx/flipper_radsens", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_radsens"]
---
# Radiation Sensor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/rad_sens.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Funciona con el módulo externo RadSens.

![Captura de pantalla de Radiation Sensor en Flipper Zero](/pack/screens/rad_sens.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `Sensors` |
| **Ruta en SD** | `/ext/apps/GPIO/Sensors/rad_sens.fap` |
| **Autor** | @sionyx |
| **Versión** | `1.0` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/radsens) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/sionyx/flipper_radsens" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta un módulo dosímetro de tubo Geiger RadSens a los pines I2C del Flipper (`C0` SCL / `C1` SDA) y abre `Apps → GPIO → Sensors → Radiation Sensor`.
- Pulsa `Up` para alternar un pulso de vibración en cada partícula detectada, `Right` para cambiar al modo gráfico y `Left` para volver al modo de medición.
- RadSens sigue contando partículas mientras tenga alimentación y la app conserva los conteos acumulados entre sesiones.

## Notas del paquete

funciona con el módulo RadSens.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/sionyx/flipper_radsens)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_radsens)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/radsens)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
