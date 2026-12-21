---
title: "Wii EC Analyser"
description: "Aplikacija za testiranje dodataka Wii Extension Controllers."
pack: extra
category: "GPIO"
appid: "wii_ec_anal"
lastUpdated: false
original: ["https://github.com/csBlueChip/FlipperZero_WiiEC", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wii_ec_anal"]
---
# Wii EC Analyser

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wii_ec_anal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Aplikacija za testiranje dodataka Wii Extension Controllers.

![Snimka zaslona aplikacije Wii EC Analyser na Flipper Zero](/pack/screens/wii_ec_anal.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `Testers` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/Testers/wii_ec_anal.fap` |
| **Autor** | @csBlueChip |
| **Verzija** | `1.0` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/csBlueChip/FlipperZero_WiiEC" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite Wii Extension Controller (putem WiiChuck/Nunchucky adaptera) na Flipper I2C: `+3V3`→`pin 9`, `SCL`→`C0` (`pin 16`), `SDA`→`C1` (`pin 15`), `GND`→`pin 18`.
- Upozorenje: WiiChuck/Nunchucky adapteri nemaju zaštitu od obrnute polarizacije — dvaput provjerite orijentaciju pinova prije spajanja kako biste izbjegli obrnuti napon.
- Otvorite `Apps → GPIO → Testers → Wii EC Analyser` (uvodni zaslon nestaje na bilo koju tipku ili nakon 3.5 s) za testiranje i kalibraciju službenih Nunchuck i Classic kontrolera.
- Rade samo kontroleri koji podržavaju inicijalizaciju s zaobilaženjem šifriranja; na zaslonu čekanja pritisnite `Left` za uvodni zaslon ili `Back` za izlaz.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/csBlueChip/FlipperZero_WiiEC)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wii_ec_anal)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
