---
title: "UHF Expansion"
description: "Čitač za inventuru UHF RFID oznaka putem GPIO UART sučelja."
pack: extra
category: "GPIO"
appid: "uhf_expansion"
lastUpdated: false
original: ["https://github.com/mtoolstec/fz-uhf-expansion", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uhf_expansion"]
---
# UHF Expansion

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uhf_expansion.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

Čitač za inventuru UHF RFID oznaka putem GPIO UART sučelja.

![Snimka zaslona aplikacije UHF Expansion na Flipper Zero](/pack/screens/uhf_expansion.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `UHF` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/UHF/uhf_expansion.fap` |
| **Autor** | MTools Tec |
| **Verzija** | `1.9` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/uhf_expansion) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/mtoolstec/fz-uhf-expansion" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite MTools UHF proširenje putem USART-a (115200 bauda): `pin 13` (`TX`)→`RX`, `pin 14` (`RX`)→`TX`, `pin 16` (`C0`)→aktivno-niski `RST`, `3.3V`→`VCC`, `pin 18` (`GND`)→`GND`.
- Otvorite `Apps → GPIO → UHF → UHF Expansion` za `Inventory Scan` (uključujući oznake bez EPC-a putem TID-a), `TID Decoder`, `EPC Fuzzing` i `EPC ASCII` (12-znakovni 96-bitni EPC uređivač).
- Koristite `EPC Filter` za zvučni signal/prikaz ASCII podudaranja bez obzira na veličinu slova (`Back` uređuje filtar, `Right` prebacuje prikaz samo popisa) te selektivno čitajte/pišite EPC, TID ili User banke.
- Konfigurirajte regionalne predloške (`FCC`, `ETSI`, `CHN`, prilagođeno) i RF snagu `0`–`20 dBm`; spremljene biblioteke oznaka nalaze se u `/ext/apps_data/uhf_expansion/`.

## Napomene paketa

Inventura UHF RFID oznaka, čitanje/pisanje memorije oznake, EPC filtriranje, regionalne/frekvencijske postavke (FCC, ETSI, CHN, prilagođeno) i biblioteka spremljenih oznaka za MTools UHF proširenu ploču.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/mtoolstec/fz-uhf-expansion)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uhf_expansion)
- [Flipper Lab katalog](https://lab.flipper.net/apps/uhf_expansion)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
