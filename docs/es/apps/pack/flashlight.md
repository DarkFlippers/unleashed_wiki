---
title: "Flashlight"
description: "Activa 3.3 V en el pin 7/C3 al pulsar Ok y lo mantiene encendido al salir de la aplicación."
pack: extra
category: "GPIO"
appid: "flashlight"
lastUpdated: false
original: ["https://github.com/xMasterX/flipper-flashlight", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-flashlight"]
---
# Flashlight

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flashlight.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Activa 3.3 V en el pin 7/C3 al pulsar Ok y lo mantiene encendido al salir de la aplicación.

![Captura de pantalla de Flashlight en Flipper Zero](/pack/screens/flashlight.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Ruta en SD** | `/ext/apps/GPIO/flashlight.fap` |
| **Autor** | @xMasterX |
| **Versión** | `1.3` |
| **Catálogo oficial** | [Publicado por UFW](https://lab.flipper.net/apps/flashlight) |

## Cómo usarla

- Conecta un LED externo entre el pin 7 del Flipper (`C3`) para `+` y un pin `GND`.
- Abre `Apps → GPIO → Flashlight` y pulsa `OK` para emitir 3.3V en el pin 7 (`C3`); la alimentación permanece activa tras salir de la app.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/xMasterX/flipper-flashlight)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-flashlight)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/flashlight)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
