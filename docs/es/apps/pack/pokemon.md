---
title: "Pokemon Trade Tool"
description: "Intercambio de Pokémon entre Flipper Zero y Game Boy; compatible con juegos no japoneses de Generación I y II."
pack: extra
category: "GPIO"
appid: "pokemon"
lastUpdated: false
original: ["https://github.com/kbembedded/Flipper-Zero-Game-Boy-Pokemon-Trading", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gb-pokemon-trading"]
---
# Pokemon Trade Tool

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pokemon.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Intercambio de Pokémon entre Flipper Zero y Game Boy; compatible con juegos no japoneses de Generación I y II.

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Ruta en SD** | `/ext/apps/GPIO/pokemon.fap` |
| **Autor** | Kris Bahnsen, Esteban Fuentealba, ProteanReverie, Darryn Cull |
| **Versión** | `[2, 3]` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/pokemon) |

## Cómo usarla

- Conecta un cable link de Game Boy a pines GPIO configurables del Flipper y asigna `SI`/`SO` en `Select EXT Pinout`.
- Abre `Apps → GPIO → Pokemon Trade Tool`, elige `Gen I (R/B/Y non-JPN)` o `Gen II (G/S/C non-JPN)` y configura `Select Types`, `Select Moves` y el género.
- Elige `Trade PKMN` para intercambiar con la Game Boy, o `Reset Connection` si el enlace necesita reiniciarse.

## Notas del paquete

Actualizaciones por R4g3D.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/kbembedded/Flipper-Zero-Game-Boy-Pokemon-Trading)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gb-pokemon-trading)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/pokemon)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
