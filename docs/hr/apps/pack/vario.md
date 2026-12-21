---
title: "[BME280] Vario"
description: "Variometar za paragliding i planinarenje pomoću senzora tlaka BME280."
pack: extra
category: "GPIO"
appid: "vario"
lastUpdated: false
original: ["https://github.com/xumbax/flipper-vario", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vario"]
---
# [BME280] Vario

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/vario.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Variometar za paragliding i planinarenje pomoću senzora tlaka BME280.

![Snimka zaslona aplikacije [BME280] Vario na Flipper Zero](/pack/screens/vario.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `Sensors` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/Sensors/vario.fap` |
| **Autor** | xumbax |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/xumbax/flipper-vario" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite BME280 ili BMP280 putem I2C-a (automatski otkriva `0x76`/`0x77`): `pin 9` (`3.3V`)→`VCC`, `pin 11`→`GND`, `pin 16` (`C0`)→`SCL`, `pin 15` (`C1`)→`SDA`.
- Otvorite `Apps → GPIO → Sensors → [BME280] Vario` za prikaz visine, Kalman-filtrirane vertikalne brzine (traka `±5 m/s` i graf ~228 s), temperature i tlaka.
- Na glavnom zaslonu pritisnite `Up` za uključivanje/isključivanje zvuka (`M` = utišano), `Down` za stalno pozadinsko osvjetljenje, `OK` za izbornik i `Back` za izlaz.
- Koristite `Correct Alt.` u izborniku (`Up`/`Down` ±10 m, `OK` za primjenu); `/ext/VarioLog.csv` bilježi svakih 30 s i resetira se pri svakom pokretanju.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/xumbax/flipper-vario)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vario)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
