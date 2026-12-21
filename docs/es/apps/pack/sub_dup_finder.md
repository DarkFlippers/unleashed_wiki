---
title: "Sub Duplicate Finder"
description: "Identifica y limpia archivos .sub duplicados en el almacenamiento."
pack: extra
category: "Sub-GHz"
appid: "sub_dup_finder"
lastUpdated: false
original: ["https://github.com/Endika/flipper-sub-dup", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_sub_dup"]
---
# Sub Duplicate Finder

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/sub_dup_finder.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Files</span>
</div>

Identifica y limpia archivos .sub duplicados en el almacenamiento.

![Captura de pantalla de Sub Duplicate Finder en Flipper Zero](/pack/screens/sub_dup_finder.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Sub-GHz |
| **Subcarpeta** | `Files` |
| **Ruta en SD** | `/ext/apps/Sub-GHz/Files/sub_dup_finder.fap` |
| **Autor** | Endika |
| **Versión** | `1.3.1` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/sub_dup_finder) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/Endika/flipper-sub-dup" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Sub-GHz → Files → Sub Duplicate Finder`, elige `Folder:` (`..` sube un nivel) y selecciona `[Use this folder]` (se guarda entre sesiones; por defecto `/ext/subghz`).
- Ejecuta `Find Duplicates` para escanear archivos `*.sub` un nivel dentro de la carpeta elegida (no escanea subcarpetas; máx. 128 archivos por escaneo).
- Los candidatos se emparejan por CRC32 y tamaño, y luego se verifican byte a byte antes de que `Delete` elimine el archivo `.sub` seleccionado de la tarjeta SD.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/Endika/flipper-sub-dup)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_sub_dup)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/sub_dup_finder)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
