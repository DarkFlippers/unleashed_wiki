---
title: "Flipper Share"
description: "Transferencia directa de archivos entre Flippers por Sub-GHz."
pack: base
category: "Sub-GHz"
appid: "flipper_share"
lastUpdated: false
original: ["https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share"]
---
# Flipper Share

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_share.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Transferencia directa de archivos entre Flippers por Sub-GHz.

![Captura de pantalla de Flipper Share en Flipper Zero](/pack/screens/flipper_share.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | Sub-GHz |
| **Ruta en SD** | `/ext/apps/Sub-GHz/flipper_share.fap` |
| **Autor** | @lomalkin |
| **Versión** | `1.5` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/flipper_share) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share" target="_blank" rel="noopener">documentación original</a>.</p>

- En el Flipper receptor, abre `Apps → Sub-GHz → Flipper Share` y selecciona `Receive`; en el emisor, selecciona `Send`, elige un archivo y pulsa `OK`.
- Transfiere cualquier archivo sin hardware extra por el CC1101 interno a ~700 B/s con protocolo reanudable y comprobación de integridad; admite difusión para que varios receptores descarguen a la vez.
- Espera hasta que finalice la verificación MD5; los archivos recibidos se guardan en `/ext/inbox/`.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/flipper_share)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
