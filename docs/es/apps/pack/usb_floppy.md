---
title: "USB Floppy"
description: "Emula una disquetera USB (UFI) a partir de una imagen de disco de 720K o 1.44M."
pack: extra
category: "USB"
appid: "usb_floppy"
lastUpdated: false
original: ["https://github.com/piersroberts/flipperfloppy", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/usb_floppy"]
---
# USB Floppy

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/usb_floppy.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Emula una disquetera USB (UFI) a partir de una imagen de disco de 720K o 1.44M.

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | USB |
| **Ruta en SD** | `/ext/apps/USB/usb_floppy.fap` |
| **Autor** | piersroberts |
| **Versión** | `0.1.3` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/piersroberts/flipperfloppy" target="_blank" rel="noopener">documentación original</a>.</p>

- Coloca imágenes de disquete `.img` de tamaño exacto (`1,474,560` bytes para 1.44M o `737,280` bytes para 720K) en la tarjeta SD.
- Abre `Apps → USB → USB Floppy`, ajusta `Transport` (`CBI` primero, o `Bulk-Only` si la BIOS no lo detecta) y `Write protect` (solo lectura), y elige `Select disk image`.
- Para arrancar un PC antiguo, carga primero la imagen, conecta directamente a un puerto USB trasero (sin hubs), activa el soporte USB heredado y arranca desde `USB-FDD` o `USB Floppy`.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/piersroberts/flipperfloppy)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/usb_floppy)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
