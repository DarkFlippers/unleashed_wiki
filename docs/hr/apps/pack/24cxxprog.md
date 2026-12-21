---
title: "24Cxx Programmer"
description: "Programator EEPROM čipova 24Cxx putem I2C sučelja s opcijama čitanja, pisanja, brisanja te spremanja i vraćanja zapisa."
pack: extra
category: "GPIO"
appid: "24cxxprog"
lastUpdated: false
original: ["https://github.com/kamylwnb/24cxxprog", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/24cxxprog"]
---
# 24Cxx Programmer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/24cxxprog.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Programator EEPROM čipova 24Cxx putem I2C sučelja s opcijama čitanja, pisanja, brisanja te spremanja i vraćanja zapisa.

![Snimka zaslona aplikacije 24Cxx Programmer na Flipper Zero](/pack/screens/24cxxprog.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `Programmers` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/Programmers/24cxxprog.fap` |
| **Autor** | @Dr.Mosfet |
| **Verzija** | `2.1` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/24cxxprog) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/kamylwnb/24cxxprog" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite I2C EEPROM čip 24Cxx na Flipper `C0` (`SCL`), `C1` (`SDA`), `3.3V` i `GND`.
- Otvorite `Apps → GPIO → Programmers → 24Cxx Programmer` za čitanje (klizni heksadecimalni preglednik), pisanje na određene adrese ili brisanje po bajtu, stranici ili cijelom čipu.
- Spremite ili vratite `.bin` i `.rom` sigurnosne kopije u `/ext/24cxxprog` uz prikaz napretka uživo.
- Konfigurirajte I2C adresu (`0x50`–`0x57`), automatsku/ručnu veličinu memorije (`1KB`–`64KB`+) i veličinu stranice (`8`–`256` bajtova); postavke se čuvaju između pokretanja.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/kamylwnb/24cxxprog)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/24cxxprog)
- [Flipper Lab katalog](https://lab.flipper.net/apps/24cxxprog)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
