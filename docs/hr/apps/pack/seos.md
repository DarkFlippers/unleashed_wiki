---
title: "Seos Compatible"
description: "Čitač i emulator kompatibilan sa sustavom Seos."
pack: extra
category: "NFC"
appid: "seos"
lastUpdated: false
original: ["https://github.com/bettse/seos_compatible", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/seos"]
---
# Seos Compatible

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/seos.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">NFC / Access</span>
</div>

Čitač i emulator kompatibilan sa sustavom Seos.

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | NFC |
| **Podmapa** | `Access` |
| **Putanja na SD kartici** | `/ext/apps/NFC/Access/seos.fap` |
| **Autor** | bettse |
| **Verzija** | `1.4` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/seos) |

## Kako koristiti

- Otvorite `Apps → NFC → Access → Seos Compatible` i odaberite `Read NFC`, `Start BLE Reader`, `Saved` ili `Saved (Seader)`.
- Pokrenite `NFC Emulate`, `BLE Emulate Central`, `BLE Emulate Peripheral`, `Write` ili `Inspect` na učitanoj vjerodajnici.
- Za vanjski hardver spojite `UART (TX 13 / RX 14)` ili `LPUART (C0 / C1)` s `5V GPIO (pin 1)`; Seader `.txt` datoteke učitavaju se iz `/ext/apps_data/seader`.

## Kako preuzeti

Predinstalirano u Unleashed e inačici. Za dodavanje u zadanu ili c inačicu preuzmite paket Extra iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/bettse/seos_compatible)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/seos)
- [Flipper Lab katalog](https://lab.flipper.net/apps/seos)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
