---
title: "Hotspot Arcade"
description: "Pokrenite izvanmrežnu Wi-Fi pristupnu točku za igre više igrača na ESP32 ploči (službena S2 razvojna ploča, WROOM ili C5)."
pack: extra
category: "GPIO"
appid: "hotspot_arcade"
lastUpdated: false
original: ["https://github.com/tarikbc/hotspot-arcade", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/hotspot_arcade"]
---
# Hotspot Arcade

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/hotspot_arcade.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Pokrenite izvanmrežnu Wi-Fi pristupnu točku za igre više igrača na ESP32 ploči (službena S2 razvojna ploča, WROOM ili C5).

![Snimka zaslona aplikacije Hotspot Arcade na Flipper Zero](/pack/screens/hotspot_arcade.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `ESP32` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/ESP32/hotspot_arcade.fap` |
| **Autor** | Tarik Caramanico |
| **Verzija** | `1.10.1` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/hotspot_arcade) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/tarikbc/hotspot-arcade" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite podržanu ESP32 ploču (službeni WiFi Dev Board `ESP32-S2`, `ESP32 WROOM` ili `ESP32-C5`) na UART (`TX` 13 / `RX` 14) i `5V` (pin 1).
- Otvorite `Apps → GPIO → ESP32 → Hotspot Arcade`, odaberite model ploče i pokrenite otvorenu Wi-Fi pristupnu točku; obližnji telefoni spajaju se putem captive portala u pregledniku bez interneta ili instalacije aplikacije.
- Flipper vodi predvorje i tablicu rezultata dok ESP32 poslužuje 20 igara na telefonima (`Trivia` iz paketa na SD kartici, `Would You Rather`, `Word Scramble`, `Spectrum`, `Kiss Marry Kill`, `Secrets`) uz emoji avatare i reakcije.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/tarikbc/hotspot-arcade)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/hotspot_arcade)
- [Flipper Lab katalog](https://lab.flipper.net/apps/hotspot_arcade)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
