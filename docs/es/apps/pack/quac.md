---
title: "Quac!"
description: "Mando universal de acceso rápido: organiza y lanza acciones de Sub-GHz, Infrarrojos, NFC, RFID y listas de reproducción desde un único menú."
pack: base
category: "Tools"
appid: "quac"
lastUpdated: false
original: ["https://github.com/rdefeo/quac", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/quac"]
---
# Quac!

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/quac.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">Herramientas</span>
</div>

Mando universal de acceso rápido: organiza y lanza acciones de Sub-GHz, Infrarrojos, NFC, RFID y listas de reproducción desde un único menú.

![Captura de pantalla de Quac! en Flipper Zero](/pack/screens/quac.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | Herramientas |
| **Ruta en SD** | `/ext/apps/Tools/quac.fap` |
| **Autor** | Roberto De Feo |
| **Versión** | `0.10.0` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/quac) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/rdefeo/quac" target="_blank" rel="noopener">documentación original</a>.</p>

- Graba primero las señales en las apps nativas del Flipper y luego abre `Apps → Tools → Quac!` para lanzar archivos `.sub`, `.ir`, `.nfc`, `.rfid`, `.ibtn`, `.picopass` y listas desde un único menú.
- Pulsa `OK` para abrir una carpeta o emitir una señal (el LED azul parpadea al transmitir), `Up`/`Down` para navegar y `Back` para subir de carpeta.
- Mantén `Right` sobre un elemento para `* IMPORT ALL *`, `Import Here`, `Import Link Here`, `Create Group`, `Rename` o `Delete`.
- Las duraciones de emulación por defecto (`RFID` 2.5 s; `NFC`/`iButton`/`Picopass` 1 s) y el diseño se configuran en `Settings`; los `.sub` de código rodante guardan el contador automáticamente tras emitir.

## Notas del paquete

Varias correcciones por @WillyJL, correcciones de último Sub-GHz y archivos de enlace por @xMasterX, y primeras correcciones Sub-GHz por Dmitry.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/rdefeo/quac)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/quac)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/quac)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
