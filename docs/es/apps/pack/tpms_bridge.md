---
title: "TPMS Bridge"
description: "Lee sensores de presión de neumáticos de coches: 39 protocolos, presión, temperatura y señal."
pack: extra
category: "Sub-GHz"
appid: "tpms_bridge"
lastUpdated: false
original: ["https://github.com/VishovVladimir/flipper-zero-tpms", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/tpms_bridge"]
---
# TPMS Bridge

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tpms_bridge.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Sensors</span>
</div>

Lee sensores de presión de neumáticos de coches: 39 protocolos, presión, temperatura y señal.

![Captura de pantalla de TPMS Bridge en Flipper Zero](/pack/screens/tpms_bridge.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Sub-GHz |
| **Subcarpeta** | `Sensors` |
| **Ruta en SD** | `/ext/apps/Sub-GHz/Sensors/tpms_bridge.fap` |
| **Autor** | Vishov Vladimir |
| **Versión** | `1.1` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/tpms_bridge) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/VishovVladimir/flipper-zero-tpms" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Sub-GHz → Sensors → TPMS Bridge` para escanear simultáneamente 39 protocolos automotrices TPMS mediante el CC1101.
- Visualiza sensores detectados con su nivel de señal en pantalla y abre cualquier entrada para ver presión, temperatura y detalles.
- Las tramas decodificadas también se envían como JSON delimitado por líneas por la CLI USB para graficado opcional en escritorio y exportación CSV.
- Nota: Jeep/Citroen y Schrader 3039/Subaru SMD3MA4 comparten formatos de trama solapados que pueden alterar la escala de la presión informada.

## Notas del paquete

Lee sensores TPMS de presión de neumáticos.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/VishovVladimir/flipper-zero-tpms)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/tpms_bridge)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/tpms_bridge)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
