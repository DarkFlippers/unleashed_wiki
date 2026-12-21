---
title: "[ESP32] WiFi Marauder"
description: "Zahtijeva povezanu razvojnu ploču s firmverom Marauder. Pogledajte upute za instalaciju autora UberGuidoZ."
pack: base
category: "GPIO"
appid: "esp32_wifi_marauder"
lastUpdated: false
original: ["https://github.com/0xchocolate/flipperzero-wifi-marauder", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_marauder_companion"]
---
# [ESP32] WiFi Marauder

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esp32_wifi_marauder.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Zahtijeva povezanu razvojnu ploču s firmverom Marauder. Pogledajte upute za instalaciju autora UberGuidoZ.

![Snimka zaslona aplikacije [ESP32] WiFi Marauder na Flipper Zero](/pack/screens/esp32_wifi_marauder.png)

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | GPIO |
| **Podmapa** | `ESP32` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/ESP32/esp32_wifi_marauder.fap` |
| **Autor** | 0xchocolate |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/esp32_wifi_marauder) |

## Kako koristiti

- Povežite ESP32 ploču s firmverom Marauder putem UART-a (`TX 13` / `RX 14`) i `5V` GPIO (pin 1).
- Otvorite `Apps → GPIO → ESP32 → [ESP32] WiFi Marauder`, pokrenite `Scan` i `Select`, zatim započnite zadatke `Sniff`, `Deauth`, `Probe` ili `Beacon`.
- Spremajte zapise konzole ili `.pcap` snimke izravno na SD karticu kada koristite Marauder inačicu prevedenu s opcijom `WRITE_PACKETS_SERIAL`.

## Napomene paketa

Spremanje .pcap datoteka na microSD karticu Flippera (tcpassos) -> Samo s prilagođenim Marauder firmverom (potrebno je odkomentirati "#define WRITE_PACKETS_SERIAL" u configs.h u Marauder firmveru i prevesti firmver za Wi-Fi ploču) ili preuzmite unaprijed prevedenu inačicu -> esp32_marauder_ver_flipper_sd_serial.bin.

## Detaljan vodič

- [Pročitajte potpuni wiki vodič za ovu aplikaciju](/hr/gpio/esp32)

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/0xchocolate/flipperzero-wifi-marauder)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_marauder_companion)
- [Flipper Lab katalog](https://lab.flipper.net/apps/esp32_wifi_marauder)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
