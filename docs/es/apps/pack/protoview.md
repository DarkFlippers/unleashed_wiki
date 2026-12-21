---
title: "ProtoView"
description: "Herramienta de detección, visualización, edición y respuesta de señales digitales."
pack: base
category: "Sub-GHz"
appid: "protoview"
lastUpdated: false
original: ["https://github.com/antirez/protoview", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/protoview"]
---
# ProtoView

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/protoview.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Analyzers</span>
</div>

Herramienta de detección, visualización, edición y respuesta de señales digitales.

![Captura de pantalla de ProtoView en Flipper Zero](/pack/screens/protoview.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | Sub-GHz |
| **Subcarpeta** | `Analyzers` |
| **Ruta en SD** | `/ext/apps/Sub-GHz/Analyzers/protoview.fap` |
| **Autor** | @antirez & (fixes by @xMasterX) |
| **Versión** | `1.3` |
| **Catálogo oficial** | [Publicado por UFW](https://lab.flipper.net/apps/protoview) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/antirez/protoview" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Sub-GHz → Analyzers → ProtoView` para capturar y visualizar trenes de pulsos Sub-GHz en crudo.
- Pulsa `Left` y `Right` para alternar entre vistas de forma de onda, ajustes de frecuencia/modulación, decodificadores de protocolos y pantallas de edición/reproducción; pulsa `Back` para volver a la señal coherente más larga.
- Los decodificadores integrados identifican sensores TPMS (Renault, Toyota, Schrader, Citroen, Ford), Microchip HCS200/300/301 KeeLoq, termómetro Oregon v2 y mandos PT2262/SC5262.
- Las señales decodificadas pueden remuestrearse a anchos de pulso teóricos limpios y retransmitirse.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/antirez/protoview)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/protoview)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/protoview)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
