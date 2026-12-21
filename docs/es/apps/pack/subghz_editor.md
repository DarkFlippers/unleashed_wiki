---
title: "Sub-GHz Editor"
description: "Editor Sub-GHz: modifica preajustes de frecuencia, frecuencias personalizadas y códigos de llave en archivos Sub-GHz guardados."
pack: extra
category: "Sub-GHz"
appid: "subghz_editor"
lastUpdated: false
original: ["https://github.com/vazgen3201/flipper-subghz-editor", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/subghz_editor"]
---
# Sub-GHz Editor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_editor.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Files</span>
</div>

Editor Sub-GHz: modifica preajustes de frecuencia, frecuencias personalizadas y códigos de llave en archivos Sub-GHz guardados.

![Captura de pantalla de Sub-GHz Editor en Flipper Zero](/pack/screens/subghz_editor.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Sub-GHz |
| **Subcarpeta** | `Files` |
| **Ruta en SD** | `/ext/apps/Sub-GHz/Files/subghz_editor.fap` |
| **Autor** | Vazgen Grigoryan |
| **Versión** | `1.1` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/subghz_editor) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/vazgen3201/flipper-subghz-editor" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Sub-GHz → Files → Sub-GHz Editor` y elige `Open .sub File` desde `/ext/subghz` (o abre un `.sub` directamente desde el gestor de archivos).
- Inspecciona `Proto:`, rota preajustes estándar de frecuencia (`315`–`915 MHz`) o introduce un valor personalizado en Hz/MHz validado para las bandas del CC1101 (`300–348`, `387–464`, `779–928 MHz`).
- Edita el payload hexadecimal `Key:` en el dispositivo con validación hexadecimal en vivo.
- Selecciona `Save (Overwrite)` para actualizar el archivo original o `Save As Copy` para escribir una copia `_edit.sub` aparte.

## Notas del paquete

Edita el preajuste de frecuencia, la frecuencia personalizada y el código hexadecimal de archivos .sub guardados; sobrescribe el archivo o guarda una copia.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/vazgen3201/flipper-subghz-editor)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/subghz_editor)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/subghz_editor)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
