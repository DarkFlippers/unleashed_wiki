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

![Captura de pantalla de Pokemon Trade Tool en Flipper Zero](/pack/screens/pokemon.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Ruta en SD** | `/ext/apps/GPIO/pokemon.fap` |
| **Autor** | Kris Bahnsen, Esteban Fuentealba, ProteanReverie, Darryn Cull |
| **Versión** | `[2, 3]` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/pokemon) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/kbembedded/Flipper-Zero-Game-Boy-Pokemon-Trading" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta un cable link de Game Boy Color (o módulo GB Link) al GPIO del Flipper y asigna `SI`/`SO` en `Select EXT Pinout`.
- Abre `Apps → GPIO → Pokemon Trade Tool` y elige `Gen I (R/B/Y non-JPN)` o `Gen II (G/S/C non-JPN)`; NO intercambies con cartuchos japoneses, ya que puede corromper o borrar la partida.
- Personaliza Pokémon, apodo, nivel, movimientos, EV/IV, nombre/ID de EO, tipos de Gen I u objeto equipado, variocolor, género, Pokérus y forma de Unown en Gen II.
- Ejecuta `Trade PKMN` (los Pokémon intercambiados permanecen en memoria del Flipper para salir, editarlos y devolverlos) o usa `Reset Connection` para reiniciar el enlace.

## Notas del paquete

Actualizaciones por R4g3D.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/kbembedded/Flipper-Zero-Game-Boy-Pokemon-Trading)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gb-pokemon-trading)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/pokemon)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
