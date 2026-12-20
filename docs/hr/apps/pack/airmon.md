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

- Spojite senzor Plantower PMS5003/PMS7003/PMS9003: Flipper pin 1 (5V) → 5V, pin 11 → GND, pin 13 (TX) → senzor RX, pin 14 (RX) → senzor TX.
- Otvorite `Apps → GPIO → Sensors → [PMSx003] Airmon` za uključivanje 5V GPIO napajanja i praćenje očitanja kvalitete zraka uživo putem UART-a.

## Kako preuzeti

Predinstalirano u Unleashed e inačici. Za dodavanje u zadanu ili c inačicu preuzmite paket Extra iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/3cky/flipperzero-airmon)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/airmon)
- [Flipper Lab katalog](https://lab.flipper.net/apps/airmon)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
