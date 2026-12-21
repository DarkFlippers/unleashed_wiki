---
title: "Pinball0"
description: "Juego de pinball de mesa con paletas, rebotadores y registro de récords."
pack: extra
category: "Games"
appid: "pinball0"
lastUpdated: false
original: ["https://github.com/rdefeo/pinball0", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pinball0"]
---
# Pinball0

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pinball0.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Juegos / Arcade</span>
</div>

Juego de pinball de mesa con paletas, rebotadores y registro de récords.

![Captura de pantalla de Pinball0 en Flipper Zero](/pack/screens/pinball0.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Juegos |
| **Subcarpeta** | `Arcade` |
| **Ruta en SD** | `/ext/apps/Games/Arcade/pinball0.fap` |
| **Autor** | Roberto De Feo |
| **Versión** | `0.5.2` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/pinball0) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/rdefeo/pinball0" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Games → Arcade → Pinball0` y elige una mesa (las mesas JSON predeterminadas y personalizadas están en `/apps_assets/pinball0/tables`).
- Controles: `OK` lanza la bola, `Left`/`Right` accionan las paletas, `Back` vuelve al menú o sale y `Up` golpea la mesa (máx. 1/s; un tercer golpe hace falta y pierde la bola si `tilt_detect` está activado).
- Selecciona `SETTINGS` (última entrada de la lista de mesas) para alternar sonido, LED, vibración y modo depuración (`Up`/`Down` navegan, `OK` alterna; guardado en `/data/.pinball0.conf`).
- El menú se cierra automáticamente tras ~2 minutos de inactividad para ahorrar batería.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/rdefeo/pinball0)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pinball0)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/pinball0)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
