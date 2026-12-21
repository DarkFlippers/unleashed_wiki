---
title: "Flashlight"
description: "Uključuje 3,3 V na pinu 7/C3 pritiskom na OK i ostavlja ga uključenim nakon izlaska iz aplikacije."
pack: extra
category: "GPIO"
appid: "flashlight"
lastUpdated: false
original: ["https://github.com/xMasterX/flipper-flashlight", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-flashlight"]
---
# Flashlight

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flashlight.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Uključuje 3,3 V na pinu 7/C3 pritiskom na OK i ostavlja ga uključenim nakon izlaska iz aplikacije.

![Snimka zaslona aplikacije Flashlight na Flipper Zero](/pack/screens/flashlight.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Putanja na SD kartici** | `/ext/apps/GPIO/flashlight.fap` |
| **Autor** | @xMasterX |
| **Verzija** | `1.3` |
| **Službeni katalog** | [Objavio UFW](https://lab.flipper.net/apps/flashlight) |

## Kako koristiti

- Spojite vanjsku LED diodu između Flipper pina 7 (`C3`) za `+` i `GND` pina.
- Otvorite `Apps → GPIO → Flashlight` i pritisnite `OK` za izlaz od 3.3V na pinu 7 (`C3`); napajanje ostaje uključeno i nakon izlaska iz aplikacije.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/xMasterX/flipper-flashlight)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-flashlight)
- [Flipper Lab katalog](https://lab.flipper.net/apps/flashlight)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
