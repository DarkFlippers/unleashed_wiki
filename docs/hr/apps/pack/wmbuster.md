---
title: "wM-Buster"
description: "EU wM-Bus prijamnik: T1/C1/T+C/S1, AES-128 način 5, OMS DIF/VIF, upravljački programi proizvođača. Samo prijem (RX)."
pack: extra
category: "Sub-GHz"
appid: "wmbuster"
lastUpdated: false
original: ["https://github.com/i12bp8/wmbuster", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wmbuster"]
---
# wM-Buster

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wmbuster.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Sensors</span>
</div>

EU wM-Bus prijamnik: T1/C1/T+C/S1, AES-128 način 5, OMS DIF/VIF, upravljački programi proizvođača. Samo prijem (RX).

![Snimka zaslona aplikacije wM-Buster na Flipper Zero](/pack/screens/wmbuster.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | Sub-GHz |
| **Podmapa** | `Sensors` |
| **Putanja na SD kartici** | `/ext/apps/Sub-GHz/Sensors/wmbuster.fap` |
| **Autor** | wm-buster |
| **Verzija** | `1.0` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/i12bp8/wmbuster" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → Sub-GHz → Sensors → wM-Buster` za pasivno slušanje 868 MHz EU bežičnih M-Bus komunalnih brojila (isključivo prijam; koristite samo na vlastitim brojilima).
- Konfigurirajte `Mode` (zadani `T+C` dekodira T1 i C1, ili `T1`/`C1`/`S1`), `Filter`, `Sort by` i `Module` u `Settings`, zatim pokrenite `Scan`.
- Odaberite bilo koje brojilo na popisu RSSI/paketa za pregled raščlanjenih EN 13757-3 vrijednosti, sirovog heksa i statistike okvira.
- Dodajte AES-128 mode 5 ključeve u `Keys` (ili stavite `keys.csv` na SD) te uključite `Log to SD` za spremanje telegrama u `/ext/apps_data/wmbuster/` za `wmbusmeters`/`rtl_433`.
- Opcijski vanjski CC1101 spaja se putem `SPI` (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) i `5V` (`pin 1`).

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/i12bp8/wmbuster)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wmbuster)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
