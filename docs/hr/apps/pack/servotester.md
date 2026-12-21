---
title: "ServoTester"
description: "Koristi pin A7 za PWM izlaz servo motora. Podržava različite načine rada: Manual, Center, Auto."
pack: extra
category: "GPIO"
appid: "servotester"
lastUpdated: false
original: ["https://github.com/spin7ion/flipper-servotester", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/servotester"]
---
# ServoTester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/servotester.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Koristi pin A7 za PWM izlaz servo motora. Podržava različite načine rada: Manual, Center, Auto.

![Snimka zaslona aplikacije ServoTester na Flipper Zero](/pack/screens/servotester.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `Testers` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/Testers/servotester.fap` |
| **Autor** | Alexander Semion |
| **Verzija** | `1.2` |
| **Službeni katalog** | [Objavio UFW](https://lab.flipper.net/apps/servotester) |

## Kako koristiti

- Spojite PWM signalnu žicu serva na Flipper pin `A7` (te 5V na pinu 1 / GND ako servo male potrošnje napajate s Flippera).
- Otvorite `Apps → GPIO → Testers → ServoTester` i prebacujte između načina `Manual`, `Center` i `Auto` za testiranje serva.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/spin7ion/flipper-servotester)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/servotester)
- [Flipper Lab katalog](https://lab.flipper.net/apps/servotester)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
