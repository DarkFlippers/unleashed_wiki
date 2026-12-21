---
title: "SH1106 Test"
description: "Herramienta de diagnóstico para pantallas OLED I2C SH1106 de 128x64."
pack: extra
category: "GPIO"
appid: "gbhobbytech_sh1106_test"
lastUpdated: false
original: ["https://github.com/gbhobbytech/ssd1306_test", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_sh1106_test"]
---
# SH1106 Test

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gbhobbytech_sh1106_test.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Displays</span>
</div>

Herramienta de diagnóstico para pantallas OLED I2C SH1106 de 128x64.

![Captura de pantalla de SH1106 Test en Flipper Zero](/pack/screens/gbhobbytech_sh1106_test.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `Displays` |
| **Ruta en SD** | `/ext/apps/GPIO/Displays/gbhobbytech_sh1106_test.fap` |
| **Autor** | gbhobbytech |
| **Versión** | `0.5` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/gbhobbytech_sh1106_test) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/gbhobbytech/ssd1306_test" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta una OLED I2C SH1106 de 128×64 a `GND` (pin 18), `3.3V` (pin 9), `SCL` `C0` (pin 16) y `SDA` `C1` (pin 15); mantén las líneas de datos I2C a lógica `3.3V` (evita `5V` salvo si es obligatorio solo para VCC).
- Abre `Apps → GPIO → Displays → SH1106 Test` para ejecutar el escáner/autodetección I2C, prueba de FPS, reloj + panel de estado (batería/fecha/nombre del dispositivo, compatible con franja amarilla) y patrones de píxeles muertos/cuadrícula/zonas de color.
- Ajusta contraste (`0`–`255`), inversión, volteo H/V, encendido total forzado, alimentación, modo mono/franja amarilla o desplazamiento hardware horizontal/diagonal de 8 velocidades; se guarda en `/ext/apps_data/gbhobbytech_sh1106_test`.

## Notas del paquete

Diagnóstico para OLED I2C SH1106 de 128x64: panel de reloj/estado, patrones de prueba, escáner I2C, prueba de FPS y desplazamiento por software (adaptación de SSD1306 Test de martin bogomolni).

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/gbhobbytech/ssd1306_test)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_sh1106_test)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/gbhobbytech_sh1106_test)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
