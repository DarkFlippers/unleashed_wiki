---
title: "USB CD-ROM"
description: "Emula una unidad USB CD/DVD-ROM a partir de imágenes .iso guardadas en la tarjeta SD."
pack: extra
category: "USB"
appid: "usb_cdrom"
lastUpdated: false
original: ["https://github.com/piersroberts/flippercd", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/usb_cdrom"]
---
# USB CD-ROM

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/usb_cdrom.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Emula una unidad USB CD/DVD-ROM a partir de imágenes .iso guardadas en la tarjeta SD.

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | USB |
| **Ruta en SD** | `/ext/apps/USB/usb_cdrom.fap` |
| **Autor** | piersroberts |
| **Versión** | `0.1.2` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/piersroberts/flippercd" target="_blank" rel="noopener">documentación original</a>.</p>

- Coloca imágenes `.iso` simples de sectores de 2048 bytes menores de 4 GB en la tarjeta SD (`.bin`/`.cue`, `.nrg`, `.mdf` y CDs de audio no son compatibles).
- Abre `Apps → USB → USB CD-ROM`, opcionalmente cambia `Disc type` (imágenes >912 MB usan DVD-ROM por defecto), elige `Insert disc` y conecta por USB.
- Pulsa `OK` para expulsar (o mantén `OK` para forzar la expulsión si BIOS/DOS muestra `Locked`), vuelve a pulsar `OK` para cambiar archivos `.iso` en caliente y pulsa `Back` para desconectar.
- Para arrancar un PC, elige primero el `.iso`, conecta directamente a un puerto USB trasero (sin hubs) y selecciona `USB CDROM` o `USB CD/DVD` en el menú de arranque.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/piersroberts/flippercd)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/usb_cdrom)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
