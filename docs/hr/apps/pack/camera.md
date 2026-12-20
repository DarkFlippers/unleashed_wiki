---
title: "Camera"
description: "Prikaz slike uživo i snimanje fotografija putem ESP32-CAM modula."
pack: extra
category: "GPIO"
appid: "camera"
lastUpdated: false
original: ["https://github.com/Z4urce/flipper-camera", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero-camera"]
---
# Camera

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/camera.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Prikaz slike uživo i snimanje fotografija putem ESP32-CAM modula.

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `ESP32` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/ESP32/camera.fap` |
| **Autor** | Z4urce |
| **Službeni katalog** | [Objavio UFW](https://lab.flipper.net/apps/bt_trigger) |

## Kako koristiti

- Spojite modul ESP32-CAM na Flipper UART (`TX` 13 / `RX` 14).
- Otvorite `Apps → GPIO → ESP32 → Camera` za pregled slike uživo i snimanje fotografija.
- Snimljene `.bmp` slike spremaju se u `/ext/DCIM`.

## Kako preuzeti

Predinstalirano u Unleashed e inačici. Za dodavanje u zadanu ili c inačicu preuzmite paket Extra iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/Z4urce/flipper-camera)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero-camera)
- [Flipper Lab katalog](https://lab.flipper.net/apps/bt_trigger)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
