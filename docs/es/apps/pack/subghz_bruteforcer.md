---
title: "Sub-GHz Bruteforcer"
description: "Herramienta Sub-GHz BruteForcer del firmware Unleashed."
pack: base
category: "Sub-GHz"
appid: "subghz_bruteforcer"
lastUpdated: false
original: ["https://github.com/derskythe/flipperzero-subbrute", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subbrute"]
---
# Sub-GHz Bruteforcer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_bruteforcer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Herramienta Sub-GHz BruteForcer del firmware Unleashed.

![Captura de pantalla de Sub-GHz Bruteforcer en Flipper Zero](/pack/screens/subghz_bruteforcer.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | Sub-GHz |
| **Ruta en SD** | `/ext/apps/Sub-GHz/subghz_bruteforcer.fap` |
| **Autor** | @derskythe & xMasterX |
| **Versión** | `4.3` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/derskythe/flipperzero-subbrute" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Sub-GHz → Sub-GHz Bruteforcer`, elige protocolo/frecuencia con `Up`/`Down` (por defecto CAME 12 bits 433 MHz) y pulsa `OK` para empezar.
- Ajusta las repeticiones de sondeo con `Left`/`Right` (3 por código por defecto; valores más altos ayudan con receptores difíciles pero ralentizan el barrido).
- Admite CAME, NICE, Ansonic, Holtek HT12X, Chamberlain, Linear y UNILARM (combinaciones DIP), además de `TimeDelay`, `Repeats`, `Te`, `PT2262Code` y `Show Extra`.
- Guarda los códigos encontrados como archivos `.sub` en `/ext/subghz`; pulsa `Back` para salir.

## Notas del paquete

original de Ganapati y xMasterX.

## Guía detallada

- [Leer la guía completa en la wiki para esta aplicación](/es/subghz/bruteforce)

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/derskythe/flipperzero-subbrute)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subbrute)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
