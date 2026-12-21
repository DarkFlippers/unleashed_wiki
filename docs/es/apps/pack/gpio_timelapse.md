---
title: "[GPIO] Timelapse"
description: "Intervalómetro y controlador de disparo para cámaras conectadas al GPIO de Flipper Zero."
pack: extra
category: "GPIO"
appid: "gpio_timelapse"
lastUpdated: false
original: ["https://github.com/theageoflove/flipperzero-zeitraffer", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/timelapse"]
---
# [GPIO] Timelapse

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gpio_timelapse.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Intervalómetro y controlador de disparo para cámaras conectadas al GPIO de Flipper Zero.

![Captura de pantalla de [GPIO] Timelapse en Flipper Zero](/pack/screens/gpio_timelapse.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Ruta en SD** | `/ext/apps/GPIO/gpio_timelapse.fap` |
| **Autor** | Aurelius Rosenbaum |
| **Versión** | `1.2` |
| **Catálogo oficial** | [Publicado por UFW](https://lab.flipper.net/apps/gpio_timelapse) |

## Cómo usarla

- Conecta un disparador de cámara de 3 pines (mediante optoacopladores como EL817C) al GPIO del Flipper y abre `Apps → GPIO → [GPIO] Timelapse`.
- Ajusta el intervalo con `Up`/`Down` y el número de fotogramas con `Left`/`Right` (`0` infinito, `-1` `BULB`; mantén las flechas para pasos de ±10).
- Pulsa `OK` para iniciar/pausar (retardo de 3 segundos), mantén `OK` para la retroiluminación, `Back` para reiniciar y mantén `Back` para salir.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/theageoflove/flipperzero-zeitraffer)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/timelapse)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/gpio_timelapse)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
