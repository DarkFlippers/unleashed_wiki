---
title: "Simultaneous UHF RFID Reader"
description: "Istodobni UHF RFID čitač koji podržava serije čitača M6E Nano, M7E Hecto i YRM1000. Čita do 150 UHF oznaka u sekundi [uz ThingMagic čitače]!"
pack: extra
category: "GPIO"
appid: "simultaneous_rfid_reader"
lastUpdated: false
original: ["https://github.com/haffnerriley/Simultaneous-UHF-RFID-FlipperZero", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/simultaneous_rfid_reader"]
---
# Simultaneous UHF RFID Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/simultaneous_rfid_reader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

Istodobni UHF RFID čitač koji podržava serije čitača M6E Nano, M7E Hecto i YRM1000. Čita do 150 UHF oznaka u sekundi [uz ThingMagic čitače]!

![Snimka zaslona aplikacije Simultaneous UHF RFID Reader na Flipper Zero](/pack/screens/simultaneous_rfid_reader.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `UHF` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/UHF/simultaneous_rfid_reader.fap` |
| **Autor** | @RileyHaffner |
| **Verzija** | `1.1.2` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/simultaneous_rfid_reader) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/haffnerriley/Simultaneous-UHF-RFID-FlipperZero" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite UHF čitač M6E Nano, M7E Hecto ili YRM1000 na Flipper UART (`TX` pin 13 / `RX` pin 14) i `5V` (`pin 1`).
- Otvorite `Apps → GPIO → UHF → Simultaneous UHF RFID Reader`, podesite `Configure` i pokrenite `Read` (M6E/M7E čitaju do 150 oznaka/s i kruže kroz više oznaka).
- Pregledajte klizne podatke banaka EPC, TID, User i Reserved ili upravljajte oznakama u `Saved` (`Tag Data`, `Write`, `Lock`, `Kill`, `Rename`, `Delete`).
- Spremljene oznake čuvaju se u `/ext/apps_data/simultaneous_rfid_reader/`; pisanje u TID ne uspijeva na zaključanim oznakama, a lock/kill ograničeni su na M6E/M7E.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/haffnerriley/Simultaneous-UHF-RFID-FlipperZero)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/simultaneous_rfid_reader)
- [Flipper Lab katalog](https://lab.flipper.net/apps/simultaneous_rfid_reader)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
