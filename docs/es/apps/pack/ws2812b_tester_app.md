---
title: "[WS2812B] LED Tester"
description: "Comprobador de LEDs WS2812B. Diseñada para verificar que los LEDs WS2812B funcionan correctamente."
pack: extra
category: "GPIO"
appid: "ws2812b_tester_app"
lastUpdated: false
original: ["https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/gpio/ws2812b_tester", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/ws2812b_tester"]
---
# [WS2812B] LED Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ws2812b_tester_app.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Comprobador de LEDs WS2812B. Diseñada para verificar que los LEDs WS2812B funcionan correctamente.

![Captura de pantalla de [WS2812B] LED Tester en Flipper Zero](/pack/screens/ws2812b_tester_app.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `Testers` |
| **Ruta en SD** | `/ext/apps/GPIO/Testers/ws2812b_tester_app.fap` |
| **Autor** | jamisonderek |
| **Catálogo oficial** | [Publicado por UFW](https://lab.flipper.net/apps/ws2812b_tester_app) |

## Cómo usarla

- Conecta la línea de datos WS2812B a un pin GPIO compatible (`A4`, `A6`, `A7`, `B2`, `B3` o `C3`); respeta los límites de corriente (3V3 máx. 1200 mA, 5V pin 1 máx. 1000 mA).
- Abre `Apps → GPIO → Testers → [WS2812B] LED Tester` y selecciona `Test WS2812B`.
- Ajusta `LED Pin`, `LED Count`, `LED Pattern`, `LED Brightness` y activa `+5V pin` solo si alimentas los LED desde el pin 1.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/gpio/ws2812b_tester)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/ws2812b_tester)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/ws2812b_tester_app)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
