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

![Snimka zaslona aplikacije MQ-3 Alcometer na Flipper Zero](/pack/screens/alcohol_sensor.png)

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

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/serjantlk/MQ-3-Alcometer" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite modul MQ-3: `VCC` → pin 1 (`5V`), `GND` → pin 8 (`GND`), `HEATER` → `A7` (pin 2), `AOUT` → `C3` (pin 7, ADC; koristite djelilo napona tako da `AOUT` nikada ne prijeđe `2.048V`).
- Otvorite `Apps → GPIO → Sensors → MQ-3 Alcometer`, pritisnite `OK` za 30-sekundno zagrijavanje s automatskom kalibracijom nule, zatim ponovno pritisnite `OK` i pušite tijekom 10-sekundnog mjerenja.
- Rezultati prikazuju vršnu koncentraciju, ljestvicu opijenosti od 5 razina (`Sober` do `Critical`) i procijenjeno vrijeme triježnjenja; grijač se automatski isključuje nakon 60 s mirovanja.
- Kontrole: `OK` pokreće novi test, `Back` vraća/izlazi, `Left` otvara dnevnik mjerenja (`Up`/`Down` za pomicanje, `OK` briše uz potvrdu).
- Mjerenja se dodaju u `/ext/apps_data/alcohol_sensor/measuring.log` u formatu `DD.MM.YY HH:MM - X.XXX mg/l`.

## Napomene paketa

Alkotest, radi s vanjskim MQ-3 modulom senzora alkohola.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/serjantlk/MQ-3-Alcometer)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mq3_alcometer)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
