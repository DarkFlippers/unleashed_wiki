---
title: "Theme Manager"
description: "Gestiona temas de animaciones del delfín desde la tarjeta SD."
pack: extra
category: "Tools"
appid: "theme_manager"
lastUpdated: false
original: ["https://github.com/Hoasker/flipper-theme-manager", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper-theme-manager"]
---
# Theme Manager

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/theme_manager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Herramientas</span>
</div>

Gestiona temas de animaciones del delfín desde la tarjeta SD.

![Captura de pantalla de Theme Manager en Flipper Zero](/pack/screens/theme_manager.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Herramientas |
| **Ruta en SD** | `/ext/apps/Tools/theme_manager.fap` |
| **Autor** | Hoasker |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/theme_manager) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/Hoasker/flipper-theme-manager" target="_blank" rel="noopener">documentación original</a>.</p>

- Coloca carpetas de temas en `/ext/animation_packs/` (Pack `[P]` con `manifest.txt`, Anim Pack `[A]` con `Anims/` o Single `[S]` con `meta.txt` + `frame_*.bm`).
- Abre `Apps → Tools → Theme Manager` para ver vistas previas animadas, tamaño y validación (los paquetes inválidos muestran `[!P]` y no pueden aplicarse).
- Pulsa `Up` en la pantalla de información de un tema para marcar favoritos (`*`), eliminar paquetes no deseados o aplicar un tema en `/ext/dolphin/`.
- Al aplicar se respalda automáticamente `/ext/dolphin/` y comienza una cuenta atrás de reinicio de 5 segundos (elige `Later` para cancelar); usa `Restore Previous` para revertir.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/Hoasker/flipper-theme-manager)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper-theme-manager)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/theme_manager)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
