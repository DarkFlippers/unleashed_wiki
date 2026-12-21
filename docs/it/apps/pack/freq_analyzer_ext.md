---
title: "Frequency Analyzer"
description: "Analizzatore di frequenze Sub-GHz estratto dal firmware Unleashed con supporto per moduli esterni CC1101."
pack: extra
category: "Sub-GHz"
appid: "freq_analyzer_ext"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/freq_analyzer_ext"]
---
# Frequency Analyzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/freq_analyzer_ext.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Analyzers</span>
</div>

Analizzatore di frequenze Sub-GHz estratto dal firmware Unleashed con supporto per moduli esterni CC1101.

![Screenshot di Frequency Analyzer su Flipper Zero](/pack/screens/freq_analyzer_ext.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Sub-GHz |
| **Sottocartella** | `Analyzers` |
| **Percorso SD** | `/ext/apps/Sub-GHz/Analyzers/freq_analyzer_ext.fap` |
| **Autore** | bolknote |
| **Versione** | `1.3` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/hangman) |

## Come usarla

- Apri `Apps → Sub-GHz → Analyzers → Frequency Analyzer` e premi il tasto di un trasmettitore Sub-GHz vicino per misurarne frequenza e livello del segnale.
- Opzionalmente collega un CC1101 esterno via `SPI (A7 MOSI / A6 MISO / B3 SCK / A4 CS)` e `5V GPIO (pin 1)`; le liste personalizzate si caricano da `/ext/subghz/assets/setting_user`.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/freq_analyzer_ext)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/hangman)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
