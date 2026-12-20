---
title: "[YRM100] UHF RFID"
description: "Koristi modul YRM100 za omogućavanje UHF RFID funkcionalnosti."
pack: extra
category: "GPIO"
appid: "uhf_rfid"
lastUpdated: false
original: ["https://github.com/frux-c/uhf_rfid", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/uhf_rfid"]
---
# [YRM100] UHF RFID

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uhf_rfid.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

Koristi modul YRM100 za omogućavanje UHF RFID funkcionalnosti.

![Snimka zaslona aplikacije [YRM100] UHF RFID na Flipper Zero](/pack/screens/uhf_rfid.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `UHF` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/UHF/uhf_rfid.fap` |
| **Autor** | @frux-c |
| **Verzija** | `1.0` |
| **Službeni katalog** | [Objavio UFW](https://lab.flipper.net/apps/uhf_rfid) |

## Kako koristiti

- Spojite UHF RFID modul YRM100 na Flipper UART (`TX` 13 / `RX` 14), 5V (pin 1) i `A7` (pin 2).
- Otvorite `Apps → GPIO → UHF → [YRM100] UHF RFID` i odaberite `Read Tag` ili `Saved` za pregled EPC, TID i USER memorijskih banaka.
- Koristite `Write` (`Write EPC`, `Write User` itd.) i podesite `Baudrate`, `Power(DBM)` i `Region` u postavkama modula.

## Napomene paketa

U razvoju (WIP) -> (+ dodao ikonu @xMasterX).

## Kako preuzeti

Predinstalirano u Unleashed e inačici. Za dodavanje u zadanu ili c inačicu preuzmite paket Extra iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/frux-c/uhf_rfid)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/uhf_rfid)
- [Flipper Lab katalog](https://lab.flipper.net/apps/uhf_rfid)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
