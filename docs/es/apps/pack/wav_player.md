---
title: "WAV Player"
description: "Reproductor de audio para archivos WAV; se recomienda convertir los archivos a PCM estéreo sin signo de 8 bits, aunque puede funcionar con otros formatos."
pack: base
category: "Media"
appid: "wav_player"
lastUpdated: false
original: ["https://github.com/flipperdevices/flipperzero-firmware/tree/zlo/wav-player", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wav_player"]
---
# WAV Player

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wav_player.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">Multimedia / Players</span>
</div>

Reproductor de audio para archivos WAV; se recomienda convertir los archivos a PCM estéreo sin signo de 8 bits, aunque puede funcionar con otros formatos.

![Captura de pantalla de WAV Player en Flipper Zero](/pack/screens/wav_player.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | Multimedia |
| **Subcarpeta** | `Players` |
| **Ruta en SD** | `/ext/apps/Media/Players/wav_player.fap` |
| **Autor** | @DrZlo13 & (ported, fixed by @xMasterX), (improved by @LTVA1) |
| **Versión** | `1.4` |
| **Catálogo oficial** | [Publicado por UFW](https://lab.flipper.net/apps/wav_player) |

## Cómo usarla

- Coloca archivos `.wav` mono o estéreo de 8 o 16 bits en `/ext/wav_player` en tu tarjeta microSD.
- Abre `Apps → Media → Players → WAV Player` y elige un archivo `.wav` para reproducirlo por el altavoz interno.
- Opcionalmente, obtén salida de audio externa directamente desde el pin GPIO `A6` (pin 3).

## Notas del paquete

Corregido y mejorado por LTVA1 -> También saca audio por el pin `PA6` `3(A6)`.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/flipperdevices/flipperzero-firmware/tree/zlo/wav-player)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wav_player)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/wav_player)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
