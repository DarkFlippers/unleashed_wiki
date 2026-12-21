---
title: "Laser Tag"
description: "Juego de Laser Tag para Flipper Zero."
pack: extra
category: "Games"
appid: "laser_tag"
lastUpdated: false
original: ["https://github.com/RocketGod-Git/Flipper-Zero-Laser-Tag", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/laser_tag_game"]
---
# Laser Tag

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/laser_tag.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Juegos / Arcade</span>
</div>

Juego de Laser Tag para Flipper Zero.

![Captura de pantalla de Laser Tag en Flipper Zero](/pack/screens/laser_tag.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Juegos |
| **Subcarpeta** | `Arcade` |
| **Ruta en SD** | `/ext/apps/Games/Arcade/laser_tag.fap` |
| **Autor** | @RocketGod-git & @jamisonderek |
| **Versión** | `2.3` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/laser_tag) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/RocketGod-Git/Flipper-Zero-Laser-Tag" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Games → Arcade → Laser Tag` en los Flippers participantes y pulsa `Left`/`Right` para elegir equipo Rojo o Azul.
- Apunta el transceptor IR a los oponentes y pulsa `OK` para disparar, `Down` para recargar cuando te quedes sin munición y `Back` para salir.
- Conecta o cambia en caliente un emisor IR GPIO externo (p. ej., Rabbit Labs Masta-Blasta en `5V` pin 1 / `A7` pin 2) en medio de la partida para cambiar de arma.
- Escanea potenciadores de munición RFID `T5577`/`EM4100`: `13 37 00 FD 0A` (universal), `13 37 A1 FD 0A` (Rojo) o `13 37 B2 FD 0A` (Azul); cambia el último byte para ajustar la cantidad recargada.

## Notas del paquete

Funciona por infrarrojos (IR).

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/RocketGod-Git/Flipper-Zero-Laser-Tag)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/laser_tag_game)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/laser_tag)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
