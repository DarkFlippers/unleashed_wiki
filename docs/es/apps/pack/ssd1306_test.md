---
title: "SSD1306 Test"
description: "Herramienta de diagnóstico para pantallas OLED I2C SSD1306 (128x64, variantes monocromo y con franja amarilla)."
pack: extra
category: "GPIO"
appid: "ssd1306_test"
lastUpdated: false
original: ["https://github.com/martinbogo/ssd1306_test", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssd1306_test"]
---
# SSD1306 Test

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ssd1306_test.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Displays</span>
</div>

Herramienta de diagnóstico para pantallas OLED I2C SSD1306 (128x64, variantes monocromo y con franja amarilla).

![Captura de pantalla de SSD1306 Test en Flipper Zero](/pack/screens/ssd1306_test.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `Displays` |
| **Ruta en SD** | `/ext/apps/GPIO/Displays/ssd1306_test.fap` |
| **Autor** | martin bogomolni |
| **Versión** | `1.1` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/ssd1306_test) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/martinbogo/ssd1306_test" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta la OLED SSD1306: `VCC` → `3.3V` (`pin 9`), `GND` → `pin 18`, `SCL` → `C0` (`pin 16`), `SDA` → `C1` (`pin 15`) (mantén las líneas I2C tolerantes a 3.3V).
- Abre `Apps → GPIO → Displays → SSD1306 Test` para autodetectar la dirección I2C y ejecutar diagnósticos o el reloj + panel de estado en vivo.
- Prueba píxeles y distribución con patrones (blanco/negro, tablero, líneas, borde, zona de color, relleno de página, degradado, formas/texto) y desplazamiento hardware de 8 velocidades.
- Ajusta contraste (`0`–`255`), comandos de inversión/volteo/energía o alterna modo mono frente a franja amarilla; el estado se guarda en `/ext/apps_data/ssd1306_test`.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/martinbogo/ssd1306_test)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssd1306_test)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/ssd1306_test)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
