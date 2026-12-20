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

- Conecta una pantalla OLED I2C SH1106 de 128x64 a los pines I2C del Flipper (`C0` SCL / `C1` SDA).
- Abre `Apps → GPIO → Displays → SH1106 Test` para ejecutar el escáner I2C, patrones de prueba, benchmark de FPS, panel de reloj/estado y demos de desplazamiento.
- El estado guardado se almacena en `/ext/apps_data/gbhobbytech_sh1106_test`.

## Notas del paquete

Diagnóstico para OLED I2C SH1106 de 128x64: panel de reloj/estado, patrones de prueba, escáner I2C, prueba de FPS y desplazamiento por software (adaptación de SSD1306 Test de martin bogomolni).

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/gbhobbytech/ssd1306_test)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_sh1106_test)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/gbhobbytech_sh1106_test)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
