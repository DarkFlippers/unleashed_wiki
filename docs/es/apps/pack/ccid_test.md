---
title: "CCID Emu"
description: "Emula un lector USB de tarjetas inteligentes (CCID) con una tarjeta ISO7816 T=0."
pack: extra
category: "USB"
appid: "ccid_test"
lastUpdated: false
original: ["https://github.com/kidbomb/flipper-ccid-app", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_ccid_app"]
---
# CCID Emu

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ccid_test.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Emula un lector USB de tarjetas inteligentes (CCID) con una tarjeta ISO7816 T=0.

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | USB |
| **Ruta en SD** | `/ext/apps/USB/ccid_test.fap` |
| **Autor** | Filipe Rodrigues |
| **Versión** | `1.0` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/ccid_test) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/kidbomb/flipper-ccid-app" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta el Flipper por USB-C y abre `Apps → USB → CCID Emu`; se enumera como un lector USB CCID de tarjetas inteligentes (`VID 0x076B`, `PID 0x3A21`) con una tarjeta virtual ISO7816 `T=0` (`ATR 3B 00`) insertada automáticamente.
- Interactúa desde un cliente PC/SC en el equipo como `pcsc_scan` u `opensc-tool` (Linux requiere `pcscd` en ejecución; APDUs cortas de hasta 255 bytes).
- Selecciona `Insert smartcard` o `Remove smartcard` para simular eventos de tarjeta y pulsa `Back` para salir y restaurar el modo USB normal del Flipper.
- Solo emulador de desarrollo/pruebas: responde a APDUs de prueba y no puede leer ni clonar tarjetas físicas; la consola serie USB no está disponible mientras se ejecuta.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/kidbomb/flipper-ccid-app)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_ccid_app)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/ccid_test)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
