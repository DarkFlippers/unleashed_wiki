---
title: "[ESP32] Camera Suite"
description: "Aplikacija za upravljanje kamerom za modul Flipper Zero ESP32-CAM."
pack: base
category: "GPIO"
appid: "camera_suite"
lastUpdated: false
original: ["https://github.com/CodyTolene/Flipper-Zero-Cam", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/camera_suite"]
---
# [ESP32] Camera Suite

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/camera_suite.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Aplikacija za upravljanje kamerom za modul Flipper Zero ESP32-CAM.

![Snimka zaslona aplikacije [ESP32] Camera Suite na Flipper Zero](/pack/screens/camera_suite.png)

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | GPIO |
| **Podmapa** | `ESP32` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/ESP32/camera_suite.fap` |
| **Autor** | @CodyTolene @Z4urce @leedave @rnadyrshin |
| **Verzija** | `1.9` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/camera_suite) |

## Kako koristiti

- Spojite modul ESP32-CAM putem UART-a (`TX 13` / `RX 14`), zatim otvorite `Apps → GPIO → ESP32 → [ESP32] Camera Suite`.
- Odaberite `Stream Camera to Screen` za prikaz uživo ili otvorite `Camera Settings` za podešavanje opcija `Orientation`, `Dithering Type` i `Flash`.
- Konfigurirajte povratne signale u `Application Settings` ili provjerite `Camera Suite Guide`; snimljene `.bmp` fotografije spremaju se u `/ext/DCIM`.

## Detaljan vodič

- [Pročitajte potpuni wiki vodič za ovu aplikaciju](/hr/gpio/esp32)

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/CodyTolene/Flipper-Zero-Cam)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/camera_suite)
- [Flipper Lab katalog](https://lab.flipper.net/apps/camera_suite)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
