---
title: "MP3 Player"
description: "Reproducirajte MP3 datoteke putem ugrađenog zvučnika, I2S pojačala MAX98357A ili filtriranog pojačala PAM8403."
pack: extra
category: "Media"
appid: "mp3_player"
lastUpdated: false
original: ["https://github.com/coolshrimp/flipperzero-mp3-player", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero_mp3_player"]
---
# MP3 Player

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mp3_player.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">Mediji / Players</span>
</div>

Reproducirajte MP3 datoteke putem ugrađenog zvučnika, I2S pojačala MAX98357A ili filtriranog pojačala PAM8403.

![Snimka zaslona aplikacije MP3 Player na Flipper Zero](/pack/screens/mp3_player.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | Mediji |
| **Podmapa** | `Players` |
| **Putanja na SD kartici** | `/ext/apps/Media/Players/mp3_player.fap` |
| **Autor** | Coolshrimp |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/mp3_player) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/coolshrimp/flipperzero-mp3-player" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Postavite MP3 datoteke u `/ext/music` (ili odaberite drugu mapu putem ugrađenog birača mapa) i otvorite `Apps → Media → Players → MP3 Player`.
- Odaberite jedan izlaz odjednom (`Internal`, `MAX98357A` ili `PAM8403`) uz postavke glasnoće, ponavljanja i pregled pinova u aplikaciji; postavke se spremaju u `/ext/apps_data/mp3_player`.
- Spojite vanjski hardver na GPIO `A4`/`A6`/`A7`/`B3` i `5V` (pin 1); `PAM8403` daje 500 kHz PDM signal na `pin 3`/`PA6` i zahtijeva vanjski RC niskopropusni filtar.
- Reprodukcija na unutarnjem piezo zvučniku vrlo je tiha i niske vjernosti zbog hardverskih ograničenja; za glasan i čist zvuk preporučuje se vanjsko I2S pojačalo `MAX98357A`.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/coolshrimp/flipperzero-mp3-player)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero_mp3_player)
- [Flipper Lab katalog](https://lab.flipper.net/apps/mp3_player)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
