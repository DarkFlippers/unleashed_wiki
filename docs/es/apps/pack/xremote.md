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

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Infrarrojos |
| **Ruta en SD** | `/ext/apps/Infrared/xremote.fap` |
| **Autor** | Leedave |
| **Versión** | `3.5` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

- Abre `Apps → Infrared → Cross Remote` y selecciona `New Command Chain` para crear una macro de varios pasos.
- Añade pasos de `Infrared` (`.ir` desde `/ext/infrared`), `SubGhz` (`.sub`) y `Pause`, ajusta `Set Timing` y pulsa `Save`.
- Usa `Run Saved Command` o `Edit / Delete Command` para reproducir o gestionar macros en `/ext/apps_data/xremote`.
- Admite alimentación GPIO de 5V (`pin 1`) al transmitir con módulos externos IR o Sub-GHz.

## Notas del paquete

Mando macro de un solo toque: envía varios comandos IR/Sub-GHz.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/leedave/flipper-zero-cross-remote)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cross_remote)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
