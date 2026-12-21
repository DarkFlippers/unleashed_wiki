---
title: "Volt Probe"
description: "Voltímetro, comprobador de fusibles y sonda de alimentación para el GPIO de Flipper Zero. ADC de 0-2.048 V directo, x6/x11 con divisor externo. La prueba de fusibles mide solo presencia de tensión, no ohmios. Probado en hardware real."
pack: extra
category: "GPIO"
appid: "volt_probe"
lastUpdated: false
original: ["https://github.com/Leeak82/Volt-Probe", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/volt_probe"]
---
# Volt Probe

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/volt_probe.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Voltímetro, comprobador de fusibles y sonda de alimentación para el GPIO de Flipper Zero. ADC de 0-2.048 V directo, x6/x11 con divisor externo. La prueba de fusibles mide solo presencia de tensión, no ohmios. Probado en hardware real.

![Captura de pantalla de Volt Probe en Flipper Zero](/pack/screens/volt_probe.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `Testers` |
| **Ruta en SD** | `/ext/apps/GPIO/Testers/volt_probe.fap` |
| **Autor** | Anthony Lee |
| **Versión** | `1.0` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/Leeak82/Volt-Probe" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → GPIO → Testers → Volt Probe` y lee primero `Wiring & Safety`; prueba en una fuente conocida (p. ej., pila AA de 1.5 V en `x1` `PA7`) antes de usar en vehículos.
- En `Voltmeter`, usa `Up`/`Down` para elegir pin sensor (`PA7`/`2`, `PA6`/`3`, `PA4`/`4`, `PC3`/`7`, `PC1`/`15`, `PC0`/`16`), `Left`/`Right` para rango y `OK` para retener.
- Rangos: `x1` directo (`0`–`2.048 V`, nunca superes `3.3 V` en un pin), `x6` (divisor `10k`+`2k`, ~`12.29 V`), `x11` (`10k`+`1k`, ~`22.53 V`).
- Para `Fuse Tester` (sin alimentación, fusible aislado), conecta `3V3` (`pin 9`) → `1k` → fusible → `PA7` (`pin 2`) con pulldown de `10k` a `GND` (comprobación de voltaje, no ohmios).
- Usa `Power Probe` solo para salidas de baja corriente `5V`/`3.3V`/`PB2` (pines 3.3V máx. 20 mA; no puede alimentar motores ni lámparas).

## Notas del paquete

Voltímetro GPIO (0-2.048 V directo, divisor x6/x11), comprobador de fusibles y sonda de alimentación 5V/3.3V/PB2 + correcciones de salida, ADC/GPIO e interfaz.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/Leeak82/Volt-Probe)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/volt_probe)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
