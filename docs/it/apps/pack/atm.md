---
title: "ATM player"
description: "Lettore musicale ATM tratto da Arduventure."
pack: extra
category: "Media"
appid: "atm"
lastUpdated: false
original: ["https://github.com/apfxtech/FlipperATM", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/FlipperATM"]
---
# ATM player

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/atm.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">Media / Players</span>
</div>

Lettore musicale ATM tratto da Arduventure.

![Screenshot di ATM player su Flipper Zero](/pack/screens/atm.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Media |
| **Sottocartella** | `Players` |
| **Percorso SD** | `/ext/apps/Media/Players/atm.fap` |
| **Autore** | @apfxtech |
| **Versione** | `1.0` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/apfxtech/FlipperATM" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Media → Players → ATM player` per riprodurre brani chiptune ATMsynth a 4 canali.
- Posiziona i file DSL testuali `.atm` in `/ext/apps_assets/ATM/`; il player li compila in bytecode ATM al caricamento.
- La sintassi dei brani usa `ATM1`, `NAME` opzionale, `ENTRY a b c d`, `TRACK ... ENDTRACK` e `END` (con commenti `#`, `NOTE 0..63`, `DELAY`, loop, tempo/volume/vibrato e byte grezzi `DB`).
- Usa il D-pad e `OK` per controllare la riproduzione e premi `Back` per uscire.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/apfxtech/FlipperATM)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/FlipperATM)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
