---
title: "SubGHz Signal Generator"
description: "Generatore di segnali Sub-GHz per Flipper Zero."
pack: extra
category: "Sub-GHz"
appid: "subghz_signal_gen"
lastUpdated: false
original: ["https://github.com/RocketGod-Git/Flipper-Zero-SubGHz-Signal-Generator", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/subghz_signal_generator"]
---
# SubGHz Signal Generator

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_signal_gen.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Generatore di segnali Sub-GHz per Flipper Zero.

![Screenshot di SubGHz Signal Generator su Flipper Zero](/pack/screens/subghz_signal_gen.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Sub-GHz |
| **Percorso SD** | `/ext/apps/Sub-GHz/subghz_signal_gen.fap` |
| **Autore** | @RocketGod-git |
| **Versione** | `0.1` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/RocketGod-Git/Flipper-Zero-SubGHz-Signal-Generator" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Se usi un modulo CC1101 esterno (supporta `5V` su `pin 1`), collegalo al connettore GPIO prima di avviare l'app.
- Apri `Apps → Sub-GHz → SubGHz Signal Generator` e seleziona una frequenza nelle bande `300–348 MHz`, `387–464 MHz` o `779–928 MHz`.
- Premi `Left`/`Right` per spostarti tra le cifre della frequenza e `Up`/`Down` per regolare la cifra selezionata (i valori fuori banda si correggono automaticamente).
- Scegli una modalità di modulazione/pattern (come portante continua OOK 650 kHz) e avvia o ferma la trasmissione su schermo.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/RocketGod-Git/Flipper-Zero-SubGHz-Signal-Generator)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/subghz_signal_generator)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
