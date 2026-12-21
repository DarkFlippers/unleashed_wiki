---
title: "ServoTester"
description: "Usa el pin A7 para salida PWM de servos. Incluye distintos modos: Manual, Centro y Automático."
pack: extra
category: "GPIO"
appid: "servotester"
lastUpdated: false
original: ["https://github.com/spin7ion/flipper-servotester", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/servotester"]
---
# ServoTester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/servotester.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Usa el pin A7 para salida PWM de servos. Incluye distintos modos: Manual, Centro y Automático.

![Captura de pantalla de ServoTester en Flipper Zero](/pack/screens/servotester.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `Testers` |
| **Ruta en SD** | `/ext/apps/GPIO/Testers/servotester.fap` |
| **Autor** | Alexander Semion |
| **Versión** | `1.2` |
| **Catálogo oficial** | [Publicado por UFW](https://lab.flipper.net/apps/servotester) |

## Cómo usarla

- Conecta el cable de señal PWM del servo al pin `A7` del Flipper (y 5V en el pin 1 / GND si alimentas un servo de bajo consumo desde el Flipper).
- Abre `Apps → GPIO → Testers → ServoTester` y alterna entre los modos `Manual`, `Center` y `Auto` para probar el servo.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/spin7ion/flipper-servotester)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/servotester)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/servotester)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
