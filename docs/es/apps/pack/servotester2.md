---
title: "Servo Tester 2"
description: "Usa el pin A7 para salida PWM de servos."
pack: extra
category: "GPIO"
appid: "servotester2"
lastUpdated: false
original: ["https://github.com/mhasbini/ServoTesterApp/tree/master", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ServoTesterApp"]
---
# Servo Tester 2

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/servotester2.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Usa el pin A7 para salida PWM de servos.

![Captura de pantalla de Servo Tester 2 en Flipper Zero](/pack/screens/servotester2.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `Testers` |
| **Ruta en SD** | `/ext/apps/GPIO/Testers/servotester2.fap` |
| **Autor** | @mhasbini |
| **Versión** | `1.0` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/mhasbini/ServoTesterApp/tree/master" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta el pin de señal PWM del servo a `A7` del Flipper y une la alimentación del servo compartiendo `GND` con el Flipper.
- Abre `Apps → GPIO → Testers → Servo Tester 2` y pulsa `Up`/`Down` para cambiar entre los modos `Manual`, `Center` y `Sweep`.
- En modo `Manual` (0°–180°), pulsa `Left` para aumentar el ángulo en 10° y `Right` para reducirlo en 10°.
- `Center` lleva el servo a 90°; `Sweep` alterna entre 0° y 180° cada 1 segundo.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/mhasbini/ServoTesterApp/tree/master)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ServoTesterApp)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
