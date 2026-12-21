---
title: "MagSpoof"
description: "Omogućuje bežični prijenos podataka magnetne trake."
pack: extra
category: "GPIO"
appid: "magspoof"
lastUpdated: false
original: ["https://github.com/zacharyweiss/magspoof_flipper", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/magspoof_flipper"]
---
# MagSpoof

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/magspoof.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Omogućuje bežični prijenos podataka magnetne trake.

![Snimka zaslona aplikacije MagSpoof na Flipper Zero](/pack/screens/magspoof.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Putanja na SD kartici** | `/ext/apps/GPIO/magspoof.fap` |
| **Autor** | Zachary Weiss |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/magspoof) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/zacharyweiss/magspoof_flipper" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite MagSpoof H-most/zavojnicu za odašiljanje (npr. Multi Pass, flipspoof, Electronic Cats Magspoof; samo emulira, ne čita) na zadane GPIO pinove `A7`, `A6`, `A4` (moguće promijeniti) i po potrebi `5V` (pin 1).
- Prvo pokretanje stvara `/ext/apps_data/magspoof/` s oglednim `.mag` predlošcima (čita i `/ext/mag` ili `/ext/magspoof`); otvorite `Apps → GPIO → MagSpoof`.
- Konfigurirajte `Input pin`, `Output pin`, `TX via` (GPIO ili eksperimentalni unutarnji RFID/NFC/RF/Piezo), `Clock`, `Track`, `Reverse`, `Repeat` i `Interpacket`, zatim odaberite `Emulate`.
- Postavite kut zavojnice izravno iznad glave čitača i isprobajte blage promjene kuta/dubine kod oklopljenih čitača.

## Napomene paketa

Način čitanja autora hummusec + ispravci GPIO-a i napajanja.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/zacharyweiss/magspoof_flipper)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/magspoof_flipper)
- [Flipper Lab katalog](https://lab.flipper.net/apps/magspoof)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
