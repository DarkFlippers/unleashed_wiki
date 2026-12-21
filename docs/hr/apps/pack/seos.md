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

![Snimka zaslona aplikacije Seos Compatible na Flipper Zero](/pack/screens/seos.png)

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

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/bettse/seos_compatible" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → NFC → Access → Seos Compatible` i odaberite `Read NFC`, `Start BLE Reader`, `Saved` ili `Saved (Seader)`.
- Pokrenite `NFC Emulate`, `BLE Emulate Central`, `BLE Emulate Peripheral`, `Write` ili `Inspect` na učitanoj vjerodajnici.
- Zadano koristi nulte ključeve (`00`) i ADF OID `030107090000000000`; postavite `keys.txt` u `/ext/apps_data/seos/` za automatsko učitavanje prilagođenih ključeva.
- Dodajte dodatne skupove `*_keys.txt` u `/ext/apps_data/seos/` i birajte ih pomoću Key Switchera; Seader `.txt` datoteke učitavaju se iz `/ext/apps_data/seader`.
- Za vanjski hardver spojite `UART` (`TX` pin 13 / `RX` pin 14) ili `LPUART` (`C0` / `C1`) uz `5V` GPIO (`pin 1`).

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/bettse/seos_compatible)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/seos)
- [Flipper Lab katalog](https://lab.flipper.net/apps/seos)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
