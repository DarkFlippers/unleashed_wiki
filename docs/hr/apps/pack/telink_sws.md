---
title: "Telink SWS"
description: "Telink SWire (SWS) master: detekcija, čitanje RAM-a i registara te ispis SPI flash memorije."
pack: extra
category: "GPIO"
appid: "telink_sws"
lastUpdated: false
original: ["https://github.com/ngxson/flipper-telink", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/telink_sws"]
---
# Telink SWS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/telink_sws.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Telink SWire (SWS) master: detekcija, čitanje RAM-a i registara te ispis SPI flash memorije.

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `Programmers` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/Programmers/telink_sws.fap` |
| **Autor** | ngxson |
| **Verzija** | `0.1` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/telink_sws) |

## Kako koristiti

- Spojite Telink TLSR SWS linije na Flipper GPIO `C0` (pin 16), `C1` (pin 15) i `C3` (pin 7) te GND.
- Otvorite `Apps → GPIO → Programmers → Telink SWS` i koristite CLI naredbu `sws` za ispitivanje čipova, čitanje RAM-a/registara i izradu kopije SPI flash memorije.

## Napomene paketa

SWire (SWS) master za čipove Telink TLSR — detekcija, čitanje RAM-a/registara i dump SPI flasha putem bitbanga, upravljano CLI naredbom `sws`.

## Kako preuzeti

Predinstalirano u Unleashed e inačici. Za dodavanje u zadanu ili c inačicu preuzmite paket Extra iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/ngxson/flipper-telink)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/telink_sws)
- [Flipper Lab katalog](https://lab.flipper.net/apps/telink_sws)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
