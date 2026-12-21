---
title: "[BME280] Vario"
description: "Variómetro para parapente y senderismo con sensor de presión BME280."
pack: extra
category: "GPIO"
appid: "vario"
lastUpdated: false
original: ["https://github.com/xumbax/flipper-vario", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vario"]
---
# [BME280] Vario

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/vario.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Variómetro para parapente y senderismo con sensor de presión BME280.

![Captura de pantalla de [BME280] Vario en Flipper Zero](/pack/screens/vario.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `Sensors` |
| **Ruta en SD** | `/ext/apps/GPIO/Sensors/vario.fap` |
| **Autor** | xumbax |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/xumbax/flipper-vario" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta un BME280 o BMP280 por I2C (autodetecta `0x76`/`0x77`): `pin 9` (`3.3V`)→`VCC`, `pin 11`→`GND`, `pin 16` (`C0`)→`SCL`, `pin 15` (`C1`)→`SDA`.
- Abre `Apps → GPIO → Sensors → [BME280] Vario` para ver altitud, velocidad vertical con filtro de Kalman (barra `±5 m/s` y gráfico ~228 s), temperatura y presión.
- En la pantalla principal, pulsa `Up` para alternar el audio (`M` = silenciado), `Down` para retroiluminación constante, `OK` para el menú y `Back` para salir.
- Usa `Correct Alt.` en el menú (`Up`/`Down` ±10 m, `OK` para aplicar); `/ext/VarioLog.csv` registra cada 30 s y se reinicia en cada apertura.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/xumbax/flipper-vario)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vario)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
