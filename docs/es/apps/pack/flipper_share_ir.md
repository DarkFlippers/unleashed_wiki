---
title: "Flipper Share IR"
description: "Transferencia directa de archivos entre Flippers por infrarrojos."
pack: base
category: "Infrared"
appid: "flipper_share_ir"
lastUpdated: false
original: ["https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_ir", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share_ir"]
---
# Flipper Share IR

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_share_ir.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">Infrarrojos</span>
</div>

Transferencia directa de archivos entre Flippers por infrarrojos.

![Captura de pantalla de Flipper Share IR en Flipper Zero](/pack/screens/flipper_share_ir.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | Infrarrojos |
| **Ruta en SD** | `/ext/apps/Infrared/flipper_share_ir.fap` |
| **Autor** | @lomalkin |
| **Versión** | `1.5` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/flipper_share_ir) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_ir" target="_blank" rel="noopener">documentación original</a>.</p>

- En el Flipper receptor, abre `Apps → Infrared → Flipper Share IR` y elige `Receive via IR`; en el emisor, elige `Send via IR`, selecciona un archivo y pulsa `OK`.
- Mantén ambas ventanas IR superiores apuntándose entre sí; transfiere en semidúplex a ~130 B/s hasta ~30 m en línea de vista sin interferencias IR ambientales.
- Usa un protocolo reanudable con temporizaciones pensadas para no activar televisores ni aires acondicionados; los archivos verificados con MD5 se guardan en `/ext/inbox/`.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_ir)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share_ir)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/flipper_share_ir)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
