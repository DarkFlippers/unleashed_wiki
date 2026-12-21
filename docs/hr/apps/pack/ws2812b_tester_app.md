---
title: "[WS2812B] LED Tester"
description: "Tester WS2812B LED dioda namijenjen provjeri njihove ispravnosti."
pack: extra
category: "GPIO"
appid: "ws2812b_tester_app"
lastUpdated: false
original: ["https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/gpio/ws2812b_tester", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/ws2812b_tester"]
---
# [WS2812B] LED Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ws2812b_tester_app.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Tester WS2812B LED dioda namijenjen provjeri njihove ispravnosti.

![Snimka zaslona aplikacije [WS2812B] LED Tester na Flipper Zero](/pack/screens/ws2812b_tester_app.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `Testers` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/Testers/ws2812b_tester_app.fap` |
| **Autor** | jamisonderek |
| **Službeni katalog** | [Objavio UFW](https://lab.flipper.net/apps/ws2812b_tester_app) |

## Kako koristiti

- Spojite podatkovnu liniju WS2812B na podržani GPIO pin (`A4`, `A6`, `A7`, `B2`, `B3` ili `C3`); poštujte ograničenja napajanja (3V3 maks. 1200mA, 5V pin 1 maks. 1000mA).
- Otvorite `Apps → GPIO → Testers → [WS2812B] LED Tester` i odaberite `Test WS2812B`.
- Postavite `LED Pin`, `LED Count`, `LED Pattern`, `LED Brightness` i uključite `+5V pin` samo ako LED diode napajate s pina 1.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/gpio/ws2812b_tester)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/ws2812b_tester)
- [Flipper Lab katalog](https://lab.flipper.net/apps/ws2812b_tester_app)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
