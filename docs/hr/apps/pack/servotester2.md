---
title: "Servo Tester 2"
description: "Koristi pin A7 za PWM izlaz za upravljanje servo motorima."
pack: extra
category: "GPIO"
appid: "servotester2"
lastUpdated: false
original: ["https://github.com/mhasbini/ServoTesterApp/tree/master", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ServoTesterApp"]
---
# Servo Tester 2

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/servotester2.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Koristi pin A7 za PWM izlaz za upravljanje servo motorima.

![Snimka zaslona aplikacije Servo Tester 2 na Flipper Zero](/pack/screens/servotester2.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `Testers` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/Testers/servotester2.fap` |
| **Autor** | @mhasbini |
| **Verzija** | `1.0` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/mhasbini/ServoTesterApp/tree/master" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite PWM signalni pin servomotora na Flipper `A7` te spojite napajanje servomotora sa zajedničkim `GND` na Flipperu.
- Otvorite `Apps → GPIO → Testers → Servo Tester 2` i pritisnite `Up`/`Down` za prebacivanje između načina `Manual`, `Center` i `Sweep`.
- U načinu `Manual` (0°–180°) pritisnite `Left` za povećanje kuta za 10° i `Right` za smanjenje za 10°.
- `Center` pomiče servo na 90°; `Sweep` svake 1 sekunde naizmjenično mijenja položaj između 0° i 180°.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/mhasbini/ServoTesterApp/tree/master)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ServoTesterApp)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
