---
title: "FlipIRFreq"
description: "Transmite señales IR en modo portadora o pulsos de baja frecuencia con salida en ráfaga o continua."
pack: extra
category: "Infrared"
appid: "flipirfreq"
lastUpdated: false
original: ["https://github.com/jsammarco/FlipIRFreq", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipIRFreq"]
---
# FlipIRFreq

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipirfreq.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Infrarrojos</span>
</div>

Transmite señales IR en modo portadora o pulsos de baja frecuencia con salida en ráfaga o continua.

![Captura de pantalla de FlipIRFreq en Flipper Zero](/pack/screens/flipirfreq.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Infrarrojos |
| **Ruta en SD** | `/ext/apps/Infrared/flipirfreq.fap` |
| **Autor** | jsammarco |
| **Versión** | `0.2` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/jsammarco/FlipIRFreq" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Infrared → FlipIRFreq` y ajusta `Signal Type` a `CARR` (`10 kHz`–`1 MHz`) o `PULSE` (`10.0 Hz`–`500.0 Hz`).
- Ajusta `Frequency` con `Left`/`Right` (`CARR`: toque ±`100 Hz`, mantener ±`1 kHz`; `PULSE`: toque ±`0.1 Hz`, mantener ±`1.0 Hz`), `Duty Cycle` (`1%`–`99%`) y `Burst Time` (`1 ms`–`5000 ms` en `BURST` frente a `CONT`).
- Selecciona `IR Output` (`AUTO`, `INT` o `EXT` en GPIO `PA7` pin 2) y activa `Transmit` (cambia a `STOP` mientras emite).
- Los ajustes se conservan entre sesiones en `/ext/apps_data/flipirfreq/flipirfreq.settings`.

## Notas del paquete

Envía señales IR en modo portadora o pulsos de baja frecuencia con frecuencia, ciclo de trabajo y salida ajustables.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/jsammarco/FlipIRFreq)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipIRFreq)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
