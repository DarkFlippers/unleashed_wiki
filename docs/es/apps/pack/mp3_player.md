---
title: "MP3 Player"
description: "Reproduce cualquier archivo MP3 por el altavoz interno, un amplificador I2S MAX98357A o un PAM8403 con filtro."
pack: extra
category: "Media"
appid: "mp3_player"
lastUpdated: false
original: ["https://github.com/coolshrimp/flipperzero-mp3-player", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero_mp3_player"]
---
# MP3 Player

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mp3_player.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Multimedia / Players</span>
</div>

Reproduce cualquier archivo MP3 por el altavoz interno, un amplificador I2S MAX98357A o un PAM8403 con filtro.

![Captura de pantalla de MP3 Player en Flipper Zero](/pack/screens/mp3_player.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Multimedia |
| **Subcarpeta** | `Players` |
| **Ruta en SD** | `/ext/apps/Media/Players/mp3_player.fap` |
| **Autor** | Coolshrimp |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/mp3_player) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/coolshrimp/flipperzero-mp3-player" target="_blank" rel="noopener">documentación original</a>.</p>

- Coloca archivos MP3 en `/ext/music` (o elige otra carpeta con el selector integrado) y abre `Apps → Media → Players → MP3 Player`.
- Elige una salida a la vez (`Internal`, `MAX98357A` o `PAM8403`) con volumen, repetición y referencia de pinout en la app; los ajustes se guardan en `/ext/apps_data/mp3_player`.
- Conecta el hardware externo a los GPIO `A4`/`A6`/`A7`/`B3` y `5V` (pin 1); `PAM8403` emite un flujo PDM de 500 kHz en `pin 3`/`PA6` y requiere un filtro paso bajo RC externo.
- La reproducción por el altavoz piezo interno es muy baja y de poca fidelidad por límites del hardware; se recomienda un amplificador I2S externo `MAX98357A` para audio alto y claro.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/coolshrimp/flipperzero-mp3-player)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero_mp3_player)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/mp3_player)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
