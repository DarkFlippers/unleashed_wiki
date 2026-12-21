---
title: "BarCode ScannerE"
description: "Emula un lector de códigos de barras para probar cajas registradoras. ¿Para qué comprar un escáner si tienes un Flipper?"
pack: extra
category: "USB"
appid: "bc_scanner"
lastUpdated: false
original: ["https://github.com/polarikus/flipper-zero_bc_scanner_emulator", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/bc_scanner_emulator"]
---
# BarCode ScannerE

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/bc_scanner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Emula un lector de códigos de barras para probar cajas registradoras. ¿Para qué comprar un escáner si tienes un Flipper?

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | USB |
| **Ruta en SD** | `/ext/apps/USB/bc_scanner.fap` |
| **Autor** | Igor Danilov |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/bc_scanner) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/polarikus/flipper-zero_bc_scanner_emulator" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta el Flipper por USB (emula un puerto COM a `19200` baudios) o `UART (TX 13 / RX 14)`, y luego abre `Apps → USB → BarCode ScannerE`.
- Para el modo archivo, guarda códigos de barras en texto plano (incluidos caracteres de control GS1/GS) con extensión `.bc` en `/ext/bcscanner`.
- Selecciona un archivo `.bc` y pulsa `Run` para transmitir hasta que la pantalla llegue al `100%`; pulsa `Run` de nuevo para reenviar o `Back` para salir.
- También admite una app complementaria de Android (`flipper-zero_bc_scanner_emulator-Android-app`) que escanea códigos de barras/QR con la cámara del móvil y los reenvía por BLE RPC sin archivos `.bc`.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/polarikus/flipper-zero_bc_scanner_emulator)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/bc_scanner_emulator)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/bc_scanner)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
