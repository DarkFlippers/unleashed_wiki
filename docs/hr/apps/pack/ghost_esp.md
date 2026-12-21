---
title: "Ghost ESP"
description: "Popratna aplikacija za Ghost ESP firmver na vanjskoj ESP32 ploči: skeniranje Wi-Fi i BLE mreža, napadi i paketni alati."
pack: extra
category: "GPIO"
appid: "ghost_esp"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ghost_esp_app"]
---
# Ghost ESP

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ghost_esp.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Popratna aplikacija za Ghost ESP firmver na vanjskoj ESP32 ploči: skeniranje Wi-Fi i BLE mreža, napadi i paketni alati.

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `ESP32` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/ESP32/ghost_esp.fap` |
| **Autor** | bolknote |
| **Verzija** | `1.8.1` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/hangman) |

## Kako koristiti

- Spojite ESP32 ploču s firmverom Ghost ESP na UART (`TX` 13 / `RX` 14) ili LPUART (`C0`/`C1`), uz 5V (pin 1) po potrebi.
- Otvorite `Apps → GPIO → ESP32 → Ghost ESP` za korištenje opcija `Network Scan`, `Evil Portal`, `WiFi Connection`, `AirTag`, `Flipper & Skimmer` i `IoT Control`.
- Spremite HTML portala u `/ext/apps_data/ghost/html`; zapisi, snimke i `settings.ini` nalaze se u `/ext/apps_data/ghost_esp/`.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ghost_esp_app)
- [Flipper Lab katalog](https://lab.flipper.net/apps/hangman)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
