---
title: "Cross Remote"
description: "Envía múltiples comandos con un solo toque."
pack: extra
category: "Infrared"
appid: "xremote"
lastUpdated: false
original: ["https://github.com/leedave/flipper-zero-cross-remote", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cross_remote"]
---
# Cross Remote

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/xremote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Infrarrojos</span>
</div>

Envía múltiples comandos con un solo toque.

![Captura de pantalla de Cross Remote en Flipper Zero](/pack/screens/xremote.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Infrarrojos |
| **Ruta en SD** | `/ext/apps/Infrared/xremote.fap` |
| **Autor** | Leedave |
| **Versión** | `3.5` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/leedave/flipper-zero-cross-remote" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Infrared → Cross Remote`, elige `New Command Chain` y encadena pasos de `Infrared` (`.ir` desde `/ext/infrared`), `SubGhz` (`.sub`) y `Pause`.
- Ejecuta o gestiona cadenas guardadas en `/ext/apps_data/xremote` mediante `Run Saved Command` o `Edit / Delete Command`.
- Configura `IR time ms`, `SubG. time ms` (solo señales codificadas; RAW se reproduce entero), `Loop transmit`, `LED FX` y `External IR & 5V on GPIO` (`pin 1`) en ajustes.
- Advertencia: mover, renombrar o eliminar archivos `.sub` referenciados rompe los pasos Sub-GHz en las cadenas existentes.

## Notas del paquete

Mando macro de un solo toque: envía varios comandos IR/Sub-GHz.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/leedave/flipper-zero-cross-remote)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cross_remote)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
