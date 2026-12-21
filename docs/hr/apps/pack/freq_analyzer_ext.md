---
title: "Frequency Analyzer"
description: "Sub-GHz analizator frekvencija izdvojen iz Unleashed firmvera s podrškom za vanjske CC1101 module."
pack: extra
category: "Sub-GHz"
appid: "freq_analyzer_ext"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/freq_analyzer_ext"]
---
# Frequency Analyzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/freq_analyzer_ext.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Analyzers</span>
</div>

Sub-GHz analizator frekvencija izdvojen iz Unleashed firmvera s podrškom za vanjske CC1101 module.

![Snimka zaslona aplikacije Frequency Analyzer na Flipper Zero](/pack/screens/freq_analyzer_ext.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | Sub-GHz |
| **Podmapa** | `Analyzers` |
| **Putanja na SD kartici** | `/ext/apps/Sub-GHz/Analyzers/freq_analyzer_ext.fap` |
| **Autor** | bolknote |
| **Verzija** | `1.3` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/hangman) |

## Kako koristiti

- Otvorite `Apps → Sub-GHz → Analyzers → Frequency Analyzer` i pritisnite tipku obližnjeg Sub-GHz odašiljača za mjerenje njegove frekvencije i jačine signala.
- Po želji spojite vanjski CC1101 putem `SPI (A7 MOSI / A6 MISO / B3 SCK / A4 CS)` i `5V GPIO (pin 1)`; prilagođeni popisi učitavaju se iz `/ext/subghz/assets/setting_user`.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/freq_analyzer_ext)
- [Flipper Lab katalog](https://lab.flipper.net/apps/hangman)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
