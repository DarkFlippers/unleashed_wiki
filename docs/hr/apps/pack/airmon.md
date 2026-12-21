---
title: "[PMSx003] Airmon"
description: "Čitač senzora kvalitete zraka Plantower PMSx003."
pack: extra
category: "GPIO"
appid: "airmon"
lastUpdated: false
original: ["https://github.com/3cky/flipperzero-airmon", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/airmon"]
---
# [PMSx003] Airmon

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/airmon.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Čitač senzora kvalitete zraka Plantower PMSx003.

![Snimka zaslona aplikacije [PMSx003] Airmon na Flipper Zero](/pack/screens/airmon.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `Sensors` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/Sensors/airmon.fap` |
| **Autor** | 3cky |
| **Verzija** | `1.4` |
| **Službeni katalog** | [Objavio UFW](https://lab.flipper.net/apps/airmon) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/3cky/flipperzero-airmon" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite Plantower senzor `PMS5003`/`PMS7003`/`PMS9003`: Flipper pin 1 (`5V`) → senzor pin 1 (`5V`), pin 11 (`GND`) → pin 2 (`GND`), pin 13 (`TX`) → pin 4 (`RX`), pin 14 (`RX`) → pin 5 (`TX`).
- Otvorite `Apps → GPIO → Sensors → [PMSx003] Airmon` za uključenje 5V GPIO napajanja i praćenje koncentracija PM1.0/PM2.5/PM10 te izračunatog AQI-ja uživo.
- Pritisnite `Left`/`Right` za prebacivanje između prikaza PM i AQI; LED Flippera treperi pri svakom očitanju u boji koja odgovara trenutačnom AQI-ju.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/3cky/flipperzero-airmon)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/airmon)
- [Flipper Lab katalog](https://lab.flipper.net/apps/airmon)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
