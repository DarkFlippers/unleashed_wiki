---
title: "ESP Flasher"
description: "Način rada QuickFlash i druge izmjene autora @WillyJL, izvori za Marauder i BlackMagic firmver."
pack: extra
category: "GPIO"
appid: "esp_flasher"
lastUpdated: false
original: ["https://github.com/0xchocolate/flipperzero-esp-flasher", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/esp_flasher"]
---
# ESP Flasher

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esp_flasher.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Način rada QuickFlash i druge izmjene autora @WillyJL, izvori za Marauder i BlackMagic firmver.

![Snimka zaslona aplikacije ESP Flasher na Flipper Zero](/pack/screens/esp_flasher.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `ESP32` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/ESP32/esp_flasher.fap` |
| **Autor** | 0xchocolate |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/esp_flasher) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/0xchocolate/flipperzero-esp-flasher" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite ciljni ESP (`ESP32`, `ESP8266`, `ESP32-S2`/`S3`, `ESP32-C2`/`C3`, `ESP32-H2` ili Wi-Fi Devboard) na Flipper UART (`TX` 13 / `RX` 14), `5V` (pin 1) i opcijske boot/reset pinove.
- Otvorite `Apps → GPIO → ESP32 → ESP Flasher` za zapisivanje firmvera izravno sa SD kartice bez računala u standardnom ili `QuickFlash` načinu.
- Za Marauder na Wi-Fi Devboardu kopirajte 3 binarne datoteke (`0x1000` bootloader, `0x8000` particije, `0x10000` firmver; `Boot App` nije potreban, dok ostale ESP ploče obično koriste sve 4 datoteke).
- Koristite oprezno: memorijski pomaci (offsets) flash memorije fiksno su zadani po obitelji ESP čipova.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/0xchocolate/flipperzero-esp-flasher)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/esp_flasher)
- [Flipper Lab katalog](https://lab.flipper.net/apps/esp_flasher)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
