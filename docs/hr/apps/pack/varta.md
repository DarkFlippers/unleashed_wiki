---
title: "Varta"
description: "Aplikacija za rad s ključevima i čitačima Varta-M."
pack: base
category: "RFID"
appid: "varta"
lastUpdated: false
original: ["https://github.com/DarkFlippers/varta", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/varta"]
---
# Varta

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/varta.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Aplikacija za rad s ključevima i čitačima Varta-M.

![Snimka zaslona aplikacije Varta na Flipper Zero](/pack/screens/varta.png)

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | RFID |
| **Putanja na SD kartici** | `/ext/apps/RFID/varta.fap` |
| **Autor** | mishamyte |
| **Verzija** | `1.1` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/DarkFlippers/varta" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → RFID → Varta` i odaberite `Read` s Varta-M (`АКД-2020М`) privjeskom na stražnjoj strani Flippera za provjeru ID-a i skrivene oznake protiv kopiranja.
- Čitanje prijavljuje `Genuine key`, `Unprotected clone` (obična EM4100 kopija koja neće otvoriti vrata), `Not a Varta key` ili `Not an EM4100`.
- Koristite `Add Manually` za ponovnu izgradnju potpunog radnog ključa koristeći samo ID broj otisnut na privjesku.
- Pokrenite `Emulate` za otvaranje kompatibilnih portafona, `Info` za pregled polja ili `Save T5577 Dump` za spremanje `.rfid` kopije u `/ext/lfrfid`.

## Napomene paketa

Čitanje, prepoznavanje i emulacija portafonskih ključeva Варта-М (Varta-M), rekonstrukcija ispravnog ključa iz broja na privjesku i provjera što čitač zahtijeva.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/DarkFlippers/varta)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/varta)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
