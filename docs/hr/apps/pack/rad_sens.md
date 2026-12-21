---
title: "Radiation Sensor"
description: "Radi s vanjskim modulom RadSens."
pack: extra
category: "GPIO"
appid: "rad_sens"
lastUpdated: false
original: ["https://github.com/sionyx/flipper_radsens", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_radsens"]
---
# Radiation Sensor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/rad_sens.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Radi s vanjskim modulom RadSens.

![Snimka zaslona aplikacije Radiation Sensor na Flipper Zero](/pack/screens/rad_sens.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `Sensors` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/Sensors/rad_sens.fap` |
| **Autor** | @sionyx |
| **Verzija** | `1.0` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/radsens) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/sionyx/flipper_radsens" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite modul dozimetra RadSens s Geigerovom cijevi na I2C pinove Flippera (`C0` SCL / `C1` SDA) i otvorite `Apps → GPIO → Sensors → Radiation Sensor`.
- Pritisnite `Up` za uključivanje/isključivanje vibracijskog impulsa na svaku otkrivenu česticu, `Right` za prelazak u grafički prikaz (Plot Mode) i `Left` za povratak u način mjerenja.
- RadSens nastavlja brojati čestice dok je pod napajanjem, a aplikacija zadržava prikupljeni zbroj između pokretanja.

## Napomene paketa

radi s modulom RadSens.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/sionyx/flipper_radsens)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_radsens)
- [Flipper Lab katalog](https://lab.flipper.net/apps/radsens)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
