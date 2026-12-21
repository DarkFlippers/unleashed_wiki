---
title: "Weather Station"
description: "Prima meteorološke podatke sa širokog raspona podržanih daljinskih Sub-1GHz senzora."
pack: base
category: "Sub-GHz"
appid: "weather_station"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/weather_station"]
---
# Weather Station

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/weather_station.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Sensors</span>
</div>

Prima meteorološke podatke sa širokog raspona podržanih daljinskih Sub-1GHz senzora.

![Snimka zaslona aplikacije Weather Station na Flipper Zero](/pack/screens/weather_station.png)

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | Sub-GHz |
| **Podmapa** | `Sensors` |
| **Putanja na SD kartici** | `/ext/apps/Sub-GHz/Sensors/weather_station.fap` |
| **Verzija** | `2.2` |
| **Službeni katalog** | [Službeni (OFW)](https://lab.flipper.net/apps/weather_station) |

## Kako koristiti

- Otvorite `Apps → Sub-GHz → Sensors → Weather Station` i odaberite `Read Weather Station` za prijem obližnjih Sub-GHz meteoroloških senzora.
- Prilagodite `Frequency`, `Hopping` i `Modulation` (ugrađeni ili vanjski CC1101) ili koristite `Lock Keyboard` tijekom nenadziranog osluškivanja.
- Odaberite `Read RAW File` za dekodiranje meteoroloških paketa iz spremljene `.sub` RAW snimke u `/ext/subghz`.

## Napomene paketa

dodana podrška za vanjski radio modul + Read RAW File (dekodiranje senzora iz spremljene Sub-GHz RAW snimke), autor @Lechnio.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/weather_station)
- [Flipper Lab katalog](https://lab.flipper.net/apps/weather_station)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
