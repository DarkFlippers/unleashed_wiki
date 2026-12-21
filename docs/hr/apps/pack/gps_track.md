---
title: "GPS Track"
description: "GPS NMEA tragač s navigacijom po tragovima (breadcrumb)."
pack: extra
category: "GPIO"
appid: "gps_track"
lastUpdated: false
original: ["https://github.com/xumbax/GPS-Track", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gps_track"]
---
# GPS Track

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gps_track.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / GPS</span>
</div>

GPS NMEA tragač s navigacijom po tragovima (breadcrumb).

![Snimka zaslona aplikacije GPS Track na Flipper Zero](/pack/screens/gps_track.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `GPS` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/GPS/gps_track.fap` |
| **Autor** | xumbax |
| **Verzija** | `1.0` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/xumbax/GPS-Track" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite NMEA 0183 GPS modul na Flipper GPIO: `VCC` → pin `9` (`3.3V`), `GND` → pin `11`, GPS `TX` → pin `14` (`RX`) i opcijski GPS `RX` → pin `13` (`TX`).
- Otvorite `Apps → GPIO → GPS → GPS Track` za prikaz koordinata, brzine, smjera, nadmorske visine, satelita i lokalnog vremena; LED treperi crveno (nema signala), plavo (ima signala, bez fixa) ili zeleno (fix).
- Koristite `Breadcrumbs (CRUMBS)` za automatsko bilježenje točaka (1 min nakon fixa, zatim svakih 10 min / ≥50 m) i povratak pomoću strelice i LED-a (zeleno <15°, žuto/cijan 15–45°, magenta/plavo 45–90°, crveno >90°).
- Podržava mjerenje površine (do 30 prilagodljivih vrhova u v2.0) ili dijagnostiku NMEA zapisa (v1.0); podaci se spremaju u `/ext/apps_data`.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/xumbax/GPS-Track)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gps_track)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
