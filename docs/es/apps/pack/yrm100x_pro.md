---
title: "YRM100X_PRO"
description: "Lector, grabador, clonador y kit de herramientas para etiquetas UHF RFID."
pack: extra
category: "GPIO"
appid: "yrm100x_pro"
lastUpdated: false
original: ["https://github.com/AlexeySmirnov74/YRM100X_PRO", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/yrm100x_pro"]
---
# YRM100X_PRO

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/yrm100x_pro.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

Lector, grabador, clonador y kit de herramientas para etiquetas UHF RFID.

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `UHF` |
| **Ruta en SD** | `/ext/apps/GPIO/UHF/yrm100x_pro.fap` |
| **Autor** | @AlexeySmirnov74 |
| **Versión** | `1.7` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/yrm100x_pro) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/AlexeySmirnov74/YRM100X_PRO" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta un módulo UHF YRM100/YRM100X por USART de 5 cables (`TX`/`RX` cruzados en `pin 13`/`14`, `VCC` en `pin 1` `5V`).
- Abre `Apps → GPIO → UHF → YRM100X_PRO`, ajusta las opciones del lector en `Configure` y ejecuta `Read (Single)`, `Read (Multi)`, `Read Full` o `Read Forever`.
- Usa `Get Info Bank on Tag`, `Check TAG Rewritable` y `Saved Dumps` (`/ext/apps_data/yrm100x_pro/`) para inspeccionar, editar, bloquear, inutilizar o clonar selectivamente bancos EPC, TID, User y Reserved.
- Ejecuta `Test UMI Auto` para aprender marcadores reversibles `PC3000`/`PC3400` en modelos TID compatibles; Clone sondea tamaños de banco destino, verifica escrituras y revierte si falla.

## Notas del paquete

Kit de lectura, escritura, clonación, bloqueo y desactivación UHF RFID para el módulo YRM100X.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/AlexeySmirnov74/YRM100X_PRO)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/yrm100x_pro)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/yrm100x_pro)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
