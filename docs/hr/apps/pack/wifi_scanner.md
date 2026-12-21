---
title: "[WiFi] Scanner"
description: "Sučelje za Wi-Fi skener modul temeljeno na ESP8266."
pack: base
category: "GPIO"
appid: "wifi_scanner"
lastUpdated: false
original: ["https://github.com/SequoiaSan/FlipperZero-WiFi-Scanner_Module", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_scanner"]
---
# [WiFi] Scanner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wifi_scanner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Sučelje za Wi-Fi skener modul temeljeno na ESP8266.

![Snimka zaslona aplikacije [WiFi] Scanner na Flipper Zero](/pack/screens/wifi_scanner.png)

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | GPIO |
| **Podmapa** | `ESP32` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/ESP32/wifi_scanner.fap` |
| **Autor** | @SequoiaSan & @xMasterX |
| **Verzija** | `1.1` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/SequoiaSan/FlipperZero-WiFi-Scanner_Module" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite ESP8266 (npr. Wemos D1 Mini, preporučeno) ili ESP32 s firmverom WiFi Scanner putem UART-a (`TX` pin 13 / `RX` pin 14) i `5V` (`pin 1`).
- Otvorite `Apps → GPIO → ESP32 → [WiFi] Scanner` i koristite `Up`/`Down` na popisu skeniranja za pregled obližnjih pristupnih točaka.
- Kratko pritisnite `OK` za ulaz u način praćenja radi lociranja određene pristupne točke, držite `OK` za ponovno skeniranje ili pritisnite `Back` za izlaz.
- U načinu praćenja držite `OK` za ponovno skeniranje, kratko pritisnite `Back` za povratak na popis skeniranja ili držite `Back` za izlaz.

## Detaljan vodič

- [Pročitajte potpuni wiki vodič za ovu aplikaciju](/hr/gpio/esp32)

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/SequoiaSan/FlipperZero-WiFi-Scanner_Module)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_scanner)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
