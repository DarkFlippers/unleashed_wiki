---
title: "FlipIRFreq"
description: "Odašilje IR signale u nosivom ili niskofrekventnom impulsnom načinu s isprekidanim ili neprekidnim izlazom."
pack: extra
category: "Infrared"
appid: "flipirfreq"
lastUpdated: false
original: ["https://github.com/jsammarco/FlipIRFreq", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipIRFreq"]
---
# FlipIRFreq

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipirfreq.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">Infracrveno</span>
</div>

Odašilje IR signale u nosivom ili niskofrekventnom impulsnom načinu s isprekidanim ili neprekidnim izlazom.

![Snimka zaslona aplikacije FlipIRFreq na Flipper Zero](/pack/screens/flipirfreq.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | Infracrveno |
| **Putanja na SD kartici** | `/ext/apps/Infrared/flipirfreq.fap` |
| **Autor** | jsammarco |
| **Verzija** | `0.2` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/jsammarco/FlipIRFreq" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → Infrared → FlipIRFreq` i postavite `Signal Type` na `CARR` (`10 kHz`–`1 MHz`) ili `PULSE` (`10.0 Hz`–`500.0 Hz`).
- Podesite `Frequency` tipkama `Left`/`Right` (`CARR`: kratak pritisak ±`100 Hz`, držanje ±`1 kHz`; `PULSE`: kratak pritisak ±`0.1 Hz`, držanje ±`1.0 Hz`), `Duty Cycle` (`1%`–`99%`) i `Burst Time` (`1 ms`–`5000 ms` u `BURST` naspram `CONT`).
- Odaberite `IR Output` (`AUTO`, `INT` ili `EXT` na GPIO `PA7` pin 2) i aktivirajte `Transmit` (mijenja se u `STOP` tijekom odašiljanja).
- Postavke se čuvaju između pokretanja u `/ext/apps_data/flipirfreq/flipirfreq.settings`.

## Napomene paketa

Šalje IR u nosivom ili niskofrekventnom impulsnom načinu s podesivom frekvencijom, radnim ciklusom i izlazom.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/jsammarco/FlipIRFreq)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipIRFreq)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
