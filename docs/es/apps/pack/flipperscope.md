---
title: "Scope"
description: "Aplicación de osciloscopio: aplica la señal al pin 16/PC0 con un voltaje de 0 V a 2.5 V y masa al pin 18/GND."
pack: extra
category: "GPIO"
appid: "flipperscope"
lastUpdated: false
original: ["https://github.com/anfractuosity/flipperscope", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperscope"]
---
# Scope

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipperscope.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Aplicación de osciloscopio: aplica la señal al pin 16/PC0 con un voltaje de 0 V a 2.5 V y masa al pin 18/GND.

![Captura de pantalla de Scope en Flipper Zero](/pack/screens/flipperscope.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `Testers` |
| **Ruta en SD** | `/ext/apps/GPIO/Testers/flipperscope.fap` |
| **Autor** | anfractuosity |
| **Versión** | `0.4` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/flipperscope) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/anfractuosity/flipperscope" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta la señal de entrada (`0V` a `2.5V` máx.) al pin 16 (`PC0`) y tierra al pin 18 (`GND`).
- Abre `Apps → GPIO → Testers → Scope`, configura `Time period`, `Scale`, `FFT window` y `Measurement` en `Setup`, y selecciona `Run`.
- Pulsa `OK` para pausar/reanudar la traza en vivo; mide frecuencia (Hz), voltaje mín./máx./`Vpp` y ejecuta análisis de espectro FFT.
- Las capturas `.dat` guardadas almacenan muestras ADC sin signo de 16 bits little-endian (`<H`) convertibles mediante `(raw / 2500) * 2.5 V`.

## Notas del paquete

Problemas de furi_bus corregidos por @xMasterX.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/anfractuosity/flipperscope)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperscope)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/flipperscope)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
