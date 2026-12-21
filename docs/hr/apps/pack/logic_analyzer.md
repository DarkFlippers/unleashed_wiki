---
title: "Logic Analyzer"
description: "Koristite Flipper kao Openbench Logic Sniffer (OLS) logički analizator u programu PulseView."
pack: extra
category: "GPIO"
appid: "logic_analyzer"
lastUpdated: false
original: ["https://github.com/g3gg0/flipper-logic_analyzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/logic_analyzer"]
---
# Logic Analyzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/logic_analyzer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Koristite Flipper kao Openbench Logic Sniffer (OLS) logički analizator u programu PulseView.

![Snimka zaslona aplikacije Logic Analyzer na Flipper Zero](/pack/screens/logic_analyzer.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `Testers` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/Testers/logic_analyzer.fap` |
| **Autor** | @g3gg0 |
| **Verzija** | `1.0` |
| **Službeni katalog** | [Objavio UFW](https://lab.flipper.net/apps/logic_analyzer) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/g3gg0/flipper-logic_analyzer" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite do 8 digitalnih kanala (`C0` ch0, `C1` ch1, `C3` ch2, `B2` ch3, `B3` ch4, `A4` ch5, `A6` ch6, `A7` ch7) i povežite Flipper s računalom putem USB-a.
- Otvorite `Apps → GPIO → Testers → Logic Analyzer`, zatim u programu PulseView dodajte uređaj `Openbench Logic Sniffer (ols)` na drugom serijskom priključku Flippera (ili pokrenite `pulseview -d ols:conn=/dev/ttyACM1`).
- Pripremite jednokratno snimanje (do `16,384` uzoraka, raspon ~100 kHz; svaki zadani okidač reagira na promjenu signala) te zatvorite i ponovno otvorite prozor snimanja u PulseViewu između mjerenja.

## Napomene paketa

Upute za korištenje.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/g3gg0/flipper-logic_analyzer)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/logic_analyzer)
- [Flipper Lab katalog](https://lab.flipper.net/apps/logic_analyzer)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
