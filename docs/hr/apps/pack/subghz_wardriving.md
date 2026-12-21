---
title: "Sub-GHz WarDriving"
description: "Prikuplja i automatski sprema Sub-GHz signale pomoću GPS (NMEA-UART) modula, temeljeno na značajkama iz Momentum FW (autor @WillyJL)."
pack: base
category: "Sub-GHz"
appid: "subghz_wardriving"
lastUpdated: false
original: ["https://github.com/Dmitry422/subghz_wardriving", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz_wardriving"]
---
# Sub-GHz WarDriving

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_wardriving.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Prikuplja i automatski sprema Sub-GHz signale pomoću GPS (NMEA-UART) modula, temeljeno na značajkama iz Momentum FW (autor @WillyJL).

![Snimka zaslona aplikacije Sub-GHz WarDriving na Flipper Zero](/pack/screens/subghz_wardriving.png)

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | Sub-GHz |
| **Putanja na SD kartici** | `/ext/apps/Sub-GHz/subghz_wardriving.fap` |
| **Autor** | Dmitry422 |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

- Povežite NMEA GPS modul putem UART-a (`TX 13` / `RX 14` ili LPUART `C0`/`C1`), zatim otvorite `Apps → Sub-GHz → Sub-GHz WarDriving`.
- Konfigurirajte `GPS source`, `GPS Baudrate`, `GPS Pins`, `Module`, `Frequency` i `Modulation` (te `Bin RAW` ili `Remove Duplicates`).
- Pokrenite skeniranje za automatsko spremanje geolociranih Sub-GHz snimki u `/ext/subghz/wardriving`.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/Dmitry422/subghz_wardriving)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz_wardriving)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
