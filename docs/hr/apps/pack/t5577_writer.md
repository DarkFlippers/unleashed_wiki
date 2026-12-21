---
title: "T5577 Raw Writer"
description: "Izravno pisanje sirovih konfiguracijskih i podatkovnih blokova na 125 kHz RFID oznake T5577."
pack: extra
category: "RFID"
appid: "t5577_writer"
lastUpdated: false
original: ["https://github.com/zinongli/T5577_Raw_Writer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/t5577_raw_writer"]
---
# T5577 Raw Writer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/t5577_writer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Izravno pisanje sirovih konfiguracijskih i podatkovnih blokova na 125 kHz RFID oznake T5577.

![Snimka zaslona aplikacije T5577 Raw Writer na Flipper Zero](/pack/screens/t5577_writer.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | RFID |
| **Putanja na SD kartici** | `/ext/apps/RFID/t5577_writer.fap` |
| **Autor** | Torron |
| **Verzija** | `1.2` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/t5577_writer) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/zinongli/T5577_Raw_Writer" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → RFID → T5577 Raw Writer` i odaberite `Config` za podešavanje modulacije, RF takta, broja blokova i podataka blokova, ili `Load` za učitavanje `.t5577` datoteke.
- Prislonite T5577 125 kHz oznaku na stražnju stranu Flippera i odaberite `Write`, ili izaberite `Save` za spremanje rasporeda.
- Napomena: konfiguracija `.t5577` čita se isključivo iz podataka bloka 0 — uređivanje tekstualnih oznaka (`Modulation`, `RF Clock`, `Number of User Blocks`) u datoteci nema nikakav učinak.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/zinongli/T5577_Raw_Writer)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/t5577_raw_writer)
- [Flipper Lab katalog](https://lab.flipper.net/apps/t5577_writer)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
