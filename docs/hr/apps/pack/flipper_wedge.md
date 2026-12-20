---
title: "Flipper Wedge"
description: "Čita RFID/NFC oznake i upisuje njihove UID-ove kao HID tipkovnicu putem USB-a ili Bluetootha. Podržava 5 načina skeniranja i NDEF tekstualne zapise."
pack: extra
category: "Tools"
appid: "flipper_wedge"
lastUpdated: false
original: ["https://github.com/DangerousThings/flipper-wedge", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_wedge"]
---
# Flipper Wedge

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_wedge.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">Alati</span>
</div>

Čita RFID/NFC oznake i upisuje njihove UID-ove kao HID tipkovnicu putem USB-a ili Bluetootha. Podržava 5 načina skeniranja i NDEF tekstualne zapise.

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | Alati |
| **Putanja na SD kartici** | `/ext/apps/Tools/flipper_wedge.fap` |
| **Autor** | Dangerous Things |
| **Verzija** | `1.1` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/flipper_wedge) |

## Kako koristiti

- Otvorite `Apps → Tools → Flipper Wedge`, uđite u `Settings` i odaberite `Output:` (USB ili Bluetooth putem `Pair Bluetooth...`) te `KB Layout:`.
- Odaberite jedan od 5 načina skeniranja (`Start Mode:`) i prislonite NFC ili RFID oznaku kako biste upisali njezin UID ili NDEF tekst kao HID unos tipkovnice.
- Prilagodite `Byte Delimiter:`, `Append Enter:`, `NDEF Max Len:` i `Log to SD:` (zapisi se spremaju u `/ext/apps_data/flipper_wedge/scan_log.txt`; rasporedi u `layouts/`).

## Napomene paketa

Čita NFC/RFID oznake i upisuje UID-ove kao HID tipkovnica putem USB-a ili BT-a.

## Kako preuzeti

Predinstalirano u Unleashed e inačici. Za dodavanje u zadanu ili c inačicu preuzmite paket Extra iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/DangerousThings/flipper-wedge)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_wedge)
- [Flipper Lab katalog](https://lab.flipper.net/apps/flipper_wedge)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
