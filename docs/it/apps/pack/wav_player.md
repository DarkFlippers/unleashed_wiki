---
title: "WAV Player"
description: "Lettore audio per file WAV; si consiglia di convertire i file in PCM stereo unsigned a 8 bit, ma può funzionare anche con altri formati."
pack: base
category: "Media"
appid: "wav_player"
lastUpdated: false
original: ["https://github.com/flipperdevices/flipperzero-firmware/tree/zlo/wav-player", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wav_player"]
---
# WAV Player

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wav_player.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">Media / Players</span>
</div>

Lettore audio per file WAV; si consiglia di convertire i file in PCM stereo unsigned a 8 bit, ma può funzionare anche con altri formati.

![Screenshot di WAV Player su Flipper Zero](/pack/screens/wav_player.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | Media |
| **Sottocartella** | `Players` |
| **Percorso SD** | `/ext/apps/Media/Players/wav_player.fap` |
| **Autore** | @DrZlo13 & (ported, fixed by @xMasterX), (improved by @LTVA1) |
| **Versione** | `1.4` |
| **Catalogo ufficiale** | [Pubblicata da UFW](https://lab.flipper.net/apps/wav_player) |

## Come usarla

- Inserisci file `.wav` mono/stereo a 8 o 16 bit in `/ext/wav_player` sulla scheda microSD.
- Apri `Apps → Media → Players → WAV Player` e seleziona un file `.wav` da riprodurre sull'altoparlante interno.
- In alternativa, preleva l'uscita audio esterna direttamente dal pin GPIO `A6` (pin 3).

## Note del pacchetto

Corretto e migliorato da LTVA1 -> Invia l'audio anche sul pin `PA6` `3(A6)`.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/flipperdevices/flipperzero-firmware/tree/zlo/wav-player)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wav_player)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/wav_player)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
