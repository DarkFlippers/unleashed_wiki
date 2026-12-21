---
title: "Mine Sweeper"
description: "Implementación de Buscaminas para Flipper Zero."
pack: base
category: "Games"
appid: "minesweeper_redux"
lastUpdated: false
original: ["https://github.com/squee72564/F0_Minesweeper_Fap", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/minesweeper"]
---
# Mine Sweeper

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/minesweeper_redux.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">Juegos / Puzzle</span>
</div>

Implementación de Buscaminas para Flipper Zero.

![Captura de pantalla de Mine Sweeper en Flipper Zero](/pack/screens/minesweeper_redux.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | Juegos |
| **Subcarpeta** | `Puzzle` |
| **Ruta en SD** | `/ext/apps/Games/Puzzle/minesweeper_redux.fap` |
| **Autor** | Alexander Rodriguez |
| **Versión** | `1.6` |
| **Catálogo oficial** | [Publicado por UFW](https://lab.flipper.net/apps/minesweeper) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/squee72564/F0_Minesweeper_Fap" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Games → Puzzle → Mine Sweeper` para jugar; las esquinas son inicios seguros y, con `Ensure Solvable` activado, `(0,0)` tiene solución garantizada sin adivinar.
- Usa la cruceta (mantén para seguir moviéndote) para desplazarte, pulsa `OK` para descubrir una casilla y mantén `OK` sobre un número descubierto con las banderas correctas para abrir las casillas adyacentes.
- Mantén `Back` en una casilla cubierta para poner/quitar bandera, o mantén `Back` en una casilla descubierta para saltar hacia casillas cubiertas cercanas.
- Pulsa `Back` para abrir ajustes y configurar `Difficulty`, `Board Width`, `Board Height`, `Ensure Solvable`, `Wrap`, `Feedback` y `Right For Info`.

## Notas del paquete

La versión antigua de @panki27 está publicada en el catálogo oficial; se sustituirá por la versión redux de @squee72564.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/squee72564/F0_Minesweeper_Fap)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/minesweeper)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/minesweeper)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
