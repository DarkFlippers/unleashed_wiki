---
title: "LIDAR Emulator"
description: "Emite patrones de pulsos infrarrojos que emulan señales de LIDAR / radares láser mediante el transmisor IR."
pack: extra
category: "Infrared"
appid: "lidar_emulator"
lastUpdated: false
original: ["https://github.com/regaly/flipperzero-lidar_emulator", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/lidar_emulator"]
---
# LIDAR Emulator

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/lidar_emulator.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Infrarrojos</span>
</div>

Emite patrones de pulsos infrarrojos que emulan señales de LIDAR / radares láser mediante el transmisor IR.

![Captura de pantalla de LIDAR Emulator en Flipper Zero](/pack/screens/lidar_emulator.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Infrarrojos |
| **Ruta en SD** | `/ext/apps/Infrared/lidar_emulator.fap` |
| **Autor** | regaly |
| **Versión** | `0.3` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/lidar_emulator) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/regaly/flipperzero-lidar_emulator" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Infrared → LIDAR Emulator`, elige un patrón en `Predefined GUNs` o abre `Settings` para elegir `IR Output` (LED IR interno o GPIO externo `A7`, pin 2) y `5V on GPIO`.
- Apunta a tu objetivo de prueba y mantén pulsado `OK` para transmitir de forma continua (el LED azul se ilumina mientras emite); pulsa `Back` para salir.
- Diseñado para probar la respuesta de inhibidores LIDAR (no puede inhibir radares LIDAR policiales; el pulso IR mínimo interno es de ~`2 µs` frente a `10–30 ns` en pistolas LIDAR reales).

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/regaly/flipperzero-lidar_emulator)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/lidar_emulator)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/lidar_emulator)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
