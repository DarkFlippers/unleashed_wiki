---
title: "[GPIO] Sentry Safe"
description: "Aplicación que aprovecha una vulnerabilidad para abrir cualquier caja fuerte electrónica Sentry Safe y Master Lock sin código PIN mediante pines UART."
pack: base
category: "GPIO"
appid: "gpio_sentry_safe"
lastUpdated: false
original: ["https://github.com/H4ckd4ddy/flipperzero-sentry-safe-plugin", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/sentry_safe"]
---
# [GPIO] Sentry Safe

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gpio_sentry_safe.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Aplicación que aprovecha una vulnerabilidad para abrir cualquier caja fuerte electrónica Sentry Safe y Master Lock sin código PIN mediante pines UART.

![Captura de pantalla de [GPIO] Sentry Safe en Flipper Zero](/pack/screens/gpio_sentry_safe.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | GPIO |
| **Ruta en SD** | `/ext/apps/GPIO/gpio_sentry_safe.fap` |
| **Autor** | @H4ckd4ddy & @xMasterX (ported to latest firmware) |
| **Versión** | `2.0` |
| **Catálogo oficial** | [Publicado por UFW](https://lab.flipper.net/apps/gpio_sentry_safe) |

## Cómo usarla

- Abre `Apps → GPIO → [GPIO] Sentry Safe` y mantén pulsado `OK` para abrir la guía de cableado (desplázate con `Up`/`Down`).
- Conecta las líneas UART de la caja fuerte al GPIO del Flipper tal como se indica en el menú de ayuda de la aplicación.
- Elige un código de 5 dígitos (o `00000` para borrar), selecciona `P` (primario) o `S` (secundario) y pulsa `OK` para enviar el payload de apertura.

## Guía detallada

- [Leer la guía completa en la wiki para esta aplicación](/es/apps/sentry-safe)

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/H4ckd4ddy/flipperzero-sentry-safe-plugin)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/sentry_safe)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/gpio_sentry_safe)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
