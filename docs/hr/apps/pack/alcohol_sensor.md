---
title: "MQ-3 Alcometer"
description: "Alkotest pomoću senzora MQ-3 s dinamičkom kalibracijom nule i ljestvicom razine alkoholiziranosti."
pack: extra
category: "GPIO"
appid: "alcohol_sensor"
lastUpdated: false
original: ["https://github.com/serjantlk/MQ-3-Alcometer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mq3_alcometer"]
---
# MQ-3 Alcometer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/alcohol_sensor.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Alkotest pomoću senzora MQ-3 s dinamičkom kalibracijom nule i ljestvicom razine alkoholiziranosti.

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `Sensors` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/Sensors/alcohol_sensor.fap` |
| **Autor** | Serjantlk |
| **Verzija** | `1.0.0` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

- Spojite vanjski modul senzora alkohola MQ-3 na Flipper 5V (pin 1), GND i GPIO (`A7` pin 2 / `C3` pin 7).
- Otvorite `Apps → GPIO → Sensors → MQ-3 Alcometer`, pričekajte da se stabilizira dinamička kalibracija nule i testirajte očitanja daha prema ljestvici.
- Očitanja se zapisuju u `/ext/apps_data/alcohol_sensor/measuring.log`.

## Napomene paketa

Alkotest, radi s vanjskim MQ-3 modulom senzora alkohola.

## Kako preuzeti

Predinstalirano u Unleashed e inačici. Za dodavanje u zadanu ili c inačicu preuzmite paket Extra iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/serjantlk/MQ-3-Alcometer)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mq3_alcometer)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
