---
title: "Dallas Tester"
description: "Tester samo za čitanje za Dallas iButton ključeve i prazne ključeve: mjeri vrijeme niskog stanja detekcije prisutnosti na 1-Wire sabirnici (tPDL) pomoću DWT brojača ciklusa, uz raspon/jitter, tPDH i family code. Nikada ne piše na ključ."
pack: base
category: "iButton"
appid: "dallas_tester"
lastUpdated: false
original: ["https://github.com/DarkFlippers/flipper-dallas-tester", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper-dallas-tester"]
---
# Dallas Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dallas_tester.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">iButton</span>
</div>

Tester samo za čitanje za Dallas iButton ključeve i prazne ključeve: mjeri vrijeme niskog stanja detekcije prisutnosti na 1-Wire sabirnici (tPDL) pomoću DWT brojača ciklusa, uz raspon/jitter, tPDH i family code. Nikada ne piše na ključ.

![Snimka zaslona aplikacije Dallas Tester na Flipper Zero](/pack/screens/dallas_tester.png)

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | iButton |
| **Putanja na SD kartici** | `/ext/apps/iButton/dallas_tester.fap` |
| **Autor** | mishamyte |
| **Verzija** | `0.1` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/DarkFlippers/flipper-dallas-tester" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → iButton → Dallas Tester`, odaberite `Test` (mjerni alat samo za čitanje; nikada ne zapisuje) i prislonite DS1990A/RW1990/TM1990 ključ ili praznu kopiju na iButton kontakte Flippera.
- Provjerite `FAM` (`01` za DS1990), `CRC ok`, medijan `tPDL` (`~100–160 µs` je ispravno; klonovi oko `80–90 µs` ne prolaze stroge portafone poput Vizita), raspon `lo`-`hi` i podrhtavanje `sdN` (`sd0`–`sd2` je stabilno).
- Prikazuje i medijan kašnjenja `tPDH` te `n=N` valjanih impulsa od 24 resetiranja po seriji.
- Jedan zeleni treptaj LED-a potvrđuje detekciju ključa; `Bus low / Check contacts` označava kratki spoj ili zaglavljenu 1-Wire sabirnicu.

## Napomene paketa

Mjerni instrument samo za čitanje za tPDL i family code za iButton / Dallas ključeve i blankove (DS1990A, RW1990, TM1990 …).

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/DarkFlippers/flipper-dallas-tester)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper-dallas-tester)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
