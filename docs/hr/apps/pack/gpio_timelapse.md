---
title: "[GPIO] Timelapse"
description: "Intervalometar i upravljač okidača za fotoaparate spojene na GPIO Flipper Zero."
pack: extra
category: "GPIO"
appid: "gpio_timelapse"
lastUpdated: false
original: ["https://github.com/theageoflove/flipperzero-zeitraffer", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/timelapse"]
---
# [GPIO] Timelapse

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gpio_timelapse.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Intervalometar i upravljač okidača za fotoaparate spojene na GPIO Flipper Zero.

![Snimka zaslona aplikacije [GPIO] Timelapse na Flipper Zero](/pack/screens/gpio_timelapse.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Putanja na SD kartici** | `/ext/apps/GPIO/gpio_timelapse.fap` |
| **Autor** | Aurelius Rosenbaum |
| **Verzija** | `1.2` |
| **Službeni katalog** | [Objavio UFW](https://lab.flipper.net/apps/gpio_timelapse) |

## Kako koristiti

- Spojite 3-pinski okidač fotoaparata (putem optokaplera poput EL817C) na Flipper GPIO, zatim otvorite `Apps → GPIO → [GPIO] Timelapse`.
- Postavite interval tipkama `Up`/`Down` i broj kadrova tipkama `Left`/`Right` (`0` beskonačno, `-1` `BULB`; držite strelice za korake ±10).
- Pritisnite `OK` za pokretanje/pauzu (kašnjenje 3 sekunde), dugo pritisnite `OK` za pozadinsko osvjetljenje, `Back` za resetiranje i dugo pritisnite `Back` za izlaz.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/theageoflove/flipperzero-zeitraffer)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/timelapse)
- [Flipper Lab katalog](https://lab.flipper.net/apps/gpio_timelapse)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
