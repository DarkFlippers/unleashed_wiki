---
title: "CFS Tag Writer+"
description: "Lee, escribe y clona etiquetas NFC de bobinas de filamento CFS."
pack: extra
category: "NFC"
appid: "cfs_tag_writer_plus"
lastUpdated: false
original: ["https://github.com/BaniMun/cfs-tag-writer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cfs_tag_writer_plus"]
---
# CFS Tag Writer+

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/cfs_tag_writer_plus.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Lee, escribe y clona etiquetas NFC de bobinas de filamento CFS.

![Captura de pantalla de CFS Tag Writer+ en Flipper Zero](/pack/screens/cfs_tag_writer_plus.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | NFC |
| **Ruta en SD** | `/ext/apps/NFC/cfs_tag_writer_plus.fap` |
| **Autor** | BaniMun |
| **Versión** | `1.5` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/cfs_tag_writer_plus) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/BaniMun/cfs-tag-writer" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → NFC → CFS Tag Writer+` y acerca una etiqueta de bobina Creality CFS —o cualquier etiqueta genérica escribible `MIFARE Classic 1K`— a la parte trasera del Flipper.
- Usa `Reading tags` para inspeccionar marca, material, color, peso, longitud, serie, UID y el payload ASCII+hex de 48 bytes en `Raw / Details`.
- Usa `Writing tags` (`brand → material → color → weight`, con 240 tonos con nombre), `Clone & Edit`, `Dual tag (x2)` (con aviso para cambiar ambas etiquetas de la bobina) o `Erasing`.
- Gestiona etiquetas `.nfc` estándar y plantillas en `Saved Tags` y `Template` dentro de `/ext/apps_data/cfs_tag_writer_plus`.

## Notas del paquete

Lee, escribe, clona y borra etiquetas NFC de bobinas de filamento CFS: selector de marca/material/color/peso, biblioteca de etiquetas guardadas y plantillas de bobina reutilizables.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/BaniMun/cfs-tag-writer)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cfs_tag_writer_plus)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/cfs_tag_writer_plus)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
