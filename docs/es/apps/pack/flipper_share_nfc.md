---
title: "Flipper Share NFC"
description: "Transferencia directa de archivos entre Flippers por NFC."
pack: base
category: "NFC"
appid: "flipper_share_nfc"
lastUpdated: false
original: ["https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_nfc", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share_nfc"]
---
# Flipper Share NFC

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_share_nfc.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Transferencia directa de archivos entre Flippers por NFC.

![Captura de pantalla de Flipper Share NFC en Flipper Zero](/pack/screens/flipper_share_nfc.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | NFC |
| **Ruta en SD** | `/ext/apps/NFC/flipper_share_nfc.fap` |
| **Autor** | @lomalkin |
| **Versión** | `1.5` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/flipper_share_nfc) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_nfc" target="_blank" rel="noopener">documentación original</a>.</p>

- En el Flipper receptor, abre `Apps → NFC → Flipper Share NFC` y selecciona `Receive via NFC`; en el emisor, selecciona `Send via NFC`, elige un archivo y pulsa `OK`.
- Mantén las antenas NFC de ambos Flippers (borde superior/trasero) en contacto; funciona a ~7 KB/s sobre ISO14443-3A (el transporte más rápido de Flipper Share).
- Las transferencias interrumpidas se reanudan automáticamente al volver a juntar las antenas; los archivos verificados con MD5 se guardan en `/ext/inbox/`.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_nfc)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share_nfc)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/flipper_share_nfc)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
