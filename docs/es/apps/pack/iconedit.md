---
title: "IconEdit"
description: "Dibuja y edita iconos pixel art de 1 bit directamente en Flipper Zero y guárdalos en la tarjeta SD."
pack: extra
category: "Tools"
appid: "iconedit"
lastUpdated: false
original: ["https://github.com/rdefeo/iconedit", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iconedit"]
---
# IconEdit

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/iconedit.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Herramientas / Editors</span>
</div>

Dibuja y edita iconos pixel art de 1 bit directamente en Flipper Zero y guárdalos en la tarjeta SD.

![Captura de pantalla de IconEdit en Flipper Zero](/pack/screens/iconedit.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Herramientas |
| **Subcarpeta** | `Editors` |
| **Ruta en SD** | `/ext/apps/Tools/Editors/iconedit.fap` |
| **Autor** | Roberto De Feo |
| **Versión** | `0.7.1` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/iconedit) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/rdefeo/iconedit" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Tools → Editors → IconEdit` para crear o editar iconos de 1 bit estáticos y animados de hasta `128×64` (lienzo desplazable si >32 px) con píxeles, líneas, círculos y rectángulos.
- Gestiona fotogramas de animación (insertar, duplicar, eliminar, tasa de fotogramas) y previsualiza con reproducción/pausa, zoom y avance paso a paso.
- Abre archivos `.png` o `.bmx` y guarda como `.png`, `.c` multifotograma, `.bmx` o `.xbm` en `/ext/apps_data/iconedit/` (las animaciones exportan archivos `.png`/`.xbm` numerados en una subcarpeta).
- Envía la salida `.c` del icono directamente al PC por USB (o recibe binarios `.png`/`.bmx` con la utilidad Python del repositorio) sin extraer la tarjeta SD.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/rdefeo/iconedit)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iconedit)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/iconedit)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
