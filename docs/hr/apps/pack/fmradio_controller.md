---
title: "[TEA5767] FM Radio"
description: "Ugađanje i upravljanje vanjskim I2C FM radio prijamnikom TEA5767 s Flipper Zero."
pack: extra
category: "GPIO"
appid: "fmradio_controller"
lastUpdated: false
original: ["https://coolshrimp/flipperzero-firmware-wPlugins/", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fm_radio_controller"]
---
# [TEA5767] FM Radio

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fmradio_controller.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Ugađanje i upravljanje vanjskim I2C FM radio prijamnikom TEA5767 s Flipper Zero.

![Snimka zaslona aplikacije [TEA5767] FM Radio na Flipper Zero](/pack/screens/fmradio_controller.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Putanja na SD kartici** | `/ext/apps/GPIO/fmradio_controller.fap` |
| **Autor** | coolshrimp |
| **Verzija** | `0.8` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/hangman) |

## Kako koristiti

- Spojite vanjski FM radio modul TEA5767 na Flipper I2C pinove (`C0` SCL / `C1` SDA).
- Otvorite `Apps → GPIO → [TEA5767] FM Radio`, podesite `Freq (MHz)` i `Volume` u `Config`, zatim odaberite `Listen Now`.
- Koristite `Left`/`Right` za traženje stanica nadolje/nagore, `Up`/`Down` za promjenu predložaka i `OK` za utišavanje.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://coolshrimp/flipperzero-firmware-wPlugins/)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fm_radio_controller)
- [Flipper Lab katalog](https://lab.flipper.net/apps/hangman)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
