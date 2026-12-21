---
title: "MP3 Player"
description: "Riproduce file MP3 tramite l'altoparlante interno, un amplificatore I2S MAX98357A o un PAM8403 filtrato."
pack: extra
category: "Media"
appid: "mp3_player"
lastUpdated: false
original: ["https://github.com/coolshrimp/flipperzero-mp3-player", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero_mp3_player"]
---
# MP3 Player

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mp3_player.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">Media / Players</span>
</div>

Riproduce file MP3 tramite l'altoparlante interno, un amplificatore I2S MAX98357A o un PAM8403 filtrato.

![Screenshot di MP3 Player su Flipper Zero](/pack/screens/mp3_player.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Media |
| **Sottocartella** | `Players` |
| **Percorso SD** | `/ext/apps/Media/Players/mp3_player.fap` |
| **Autore** | Coolshrimp |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/mp3_player) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/coolshrimp/flipperzero-mp3-player" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Copia i file MP3 in `/ext/music` (o scegli un'altra cartella tramite il selettore integrato) e apri `Apps → Media → Players → MP3 Player`.
- Seleziona un'uscita alla volta (`Internal`, `MAX98357A` o `PAM8403`) con volume, ripetizione e schema pinout in-app; le impostazioni vengono salvate in `/ext/apps_data/mp3_player`.
- Collega l'hardware esterno ai GPIO `A4`/`A6`/`A7`/`B3` e `5V` (pin 1); `PAM8403` emette un flusso PDM a 500 kHz su `pin 3`/`PA6` e richiede un filtro passa-basso RC esterno.
- La riproduzione dallo speaker piezo interno è molto bassa e a bassa fedeltà per limiti hardware; per un audio forte e pulito si consiglia un amplificatore I2S esterno `MAX98357A`.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/coolshrimp/flipperzero-mp3-player)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero_mp3_player)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/mp3_player)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
