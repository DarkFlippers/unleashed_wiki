---
title: "AC Detector"
description: "Identifica el protocolo infrarrojo que utiliza un mando de aire acondicionado."
pack: extra
category: "Infrared"
appid: "ac_detector"
lastUpdated: false
original: ["https://github.com/xMasterX/flipper_ac", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ac_detector"]
---
# AC Detector

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ac_detector.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Infrarrojos / ACs</span>
</div>

Identifica el protocolo infrarrojo que utiliza un mando de aire acondicionado.

![Captura de pantalla de AC Detector en Flipper Zero](/pack/screens/ac_detector.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Infrarrojos |
| **Subcarpeta** | `ACs` |
| **Ruta en SD** | `/ext/apps/Infrared/ACs/ac_detector.fap` |
| **Autor** | xMasterX |
| **Versión** | `1.1` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/xMasterX/flipper_ac" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Infrared → ACs → AC Detector` para identificar qué app de mando coincide con tu aire acondicionado.
- Apunta el mando original del aire acondicionado a la ventana IR del Flipper y pulsa `Power` para capturar y decodificar su trama.
- El detector informa del protocolo IR real, las marcas habituales que lo usan y el mando correspondiente a abrir en `Apps → Infrared → ACs`.
- Detecta siempre en lugar de adivinar por la marca: los equipos OEM suelen compartir protocolos entre fabricantes (p. ej., Mitsubishi Electric frente a Heavy Industries, o mandos Sharp/Gree que usan Kelvinator).

## Notas del paquete

Identifica qué protocolo de aire acondicionado usa un mando.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/xMasterX/flipper_ac)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ac_detector)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
