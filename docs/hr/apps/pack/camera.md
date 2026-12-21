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

![Snimka zaslona aplikacije Camera na Flipper Zero](/pack/screens/camera.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `ESP32` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/ESP32/camera.fap` |
| **Autor** | Z4urce |
| **Službeni katalog** | [Objavio UFW](https://lab.flipper.net/apps/bt_trigger) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/Z4urce/flipper-camera" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite modul `ESP32-CAM` na Flipper UART (`TX` 13 / `RX` 14) i otvorite `Apps → GPIO → ESP32 → Camera` za prikaz uživo.
- Kontrole: `Up`/`Down` podešavaju kontrast, `Left` invertira boje, `Right` uključuje ili isključuje dithering, `OK` snima fotografiju, a `Back` zatvara aplikaciju.
- Snimljene `.bmp` fotografije spremaju se u `/ext/DCIM`.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/Z4urce/flipper-camera)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero-camera)
- [Flipper Lab katalog](https://lab.flipper.net/apps/bt_trigger)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
