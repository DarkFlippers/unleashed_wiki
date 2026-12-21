---
title: "AC Detector"
description: "Prepoznaje infracrveni (IR) protokol kojim komunicira daljinski upravljač klima-uređaja."
pack: extra
category: "Infrared"
appid: "ac_detector"
lastUpdated: false
original: ["https://github.com/xMasterX/flipper_ac", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ac_detector"]
---
# AC Detector

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ac_detector.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">Infracrveno / ACs</span>
</div>

Prepoznaje infracrveni (IR) protokol kojim komunicira daljinski upravljač klima-uređaja.

![Snimka zaslona aplikacije AC Detector na Flipper Zero](/pack/screens/ac_detector.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | Infracrveno |
| **Podmapa** | `ACs` |
| **Putanja na SD kartici** | `/ext/apps/Infrared/ACs/ac_detector.fap` |
| **Autor** | xMasterX |
| **Verzija** | `1.1` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/xMasterX/flipper_ac" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → Infrared → ACs → AC Detector` kako biste utvrdili koja aplikacija za daljinski upravljač odgovara vašem klima-uređaju.
- Usmjerite izvorni daljinski upravljač klime prema IR prozorčiću Flippera i pritisnite `Power` za hvatanje i dekodiranje okvira.
- Detektor prikazuje stvarni IR protokol, uobičajene marke koje ga koriste i odgovarajući daljinski upravljač koji treba otvoriti pod `Apps → Infrared → ACs`.
- Uvijek izvršite detekciju umjesto pogađanja prema marki — OEM uređaji često dijele protokole među brendovima (npr. Mitsubishi Electric i Heavy Industries, ili daljinski upravljači Sharp/Gree koji koriste Kelvinator).

## Napomene paketa

Prepoznaje koji protokol klima-uređaja koristi daljinski upravljač.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/xMasterX/flipper_ac)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ac_detector)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
