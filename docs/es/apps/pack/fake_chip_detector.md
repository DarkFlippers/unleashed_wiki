---
title: "Fake Chip Detector"
description: "Comprueba si un sensor I2C es realmente el chip que te vendieron antes de soldarlo."
pack: extra
category: "GPIO"
appid: "fake_chip_detector"
lastUpdated: false
original: ["https://github.com/hleserg/flipper-fake-chip-detector", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fake_chip_detector"]
---
# Fake Chip Detector

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fake_chip_detector.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Comprueba si un sensor I2C es realmente el chip que te vendieron antes de soldarlo.

![Captura de pantalla de Fake Chip Detector en Flipper Zero](/pack/screens/fake_chip_detector.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `Programmers` |
| **Ruta en SD** | `/ext/apps/GPIO/Programmers/fake_chip_detector.fap` |
| **Autor** | hleserg |
| **Versión** | `0.13` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/hleserg/flipper-fake-chip-detector" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta tu sensor I2C (solo `3.3V`, tierra primero): pin 8 → `GND`, pin 9 → `3V3`, pin 15 → `SDA`, pin 16 → `SCL`; `How to wire` muestra líneas de conexión en vivo y detecta pull-ups `SDA` mal cableados en otros pines.
- Abre `Apps → GPIO → Programmers → Fake Chip Detector` y ejecuta `Scan I2C bus` o `Scan 1-Wire` para identificar 82 componentes compatibles por ID de registro y función en texto claro (p. ej., BMP280 frente a BME280, MPU6500 frente a MPU9250).
- Ejecuta `Live tests` (incluidas pruebas personalizadas desde la SD) para comprobar que el sensor funciona realmente y generar un informe de verificación en pantalla.
- Usa `UART self-test` y `Settings` para configurar velocidad de sondeo, notificaciones y guardado automático de registros.

## Notas del paquete

Lee el registro de ID de fábrica de un sensor I2C para determinar si realmente es el chip que te vendieron.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/hleserg/flipper-fake-chip-detector)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fake_chip_detector)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
