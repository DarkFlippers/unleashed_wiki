---
title: "LIDAR Emulator"
description: "Emitira infracrvene impulsne uzorke koji emuliraju signale LIDAR / laserskih mjerača brzine putem IR odašiljača."
pack: extra
category: "Infrared"
appid: "lidar_emulator"
lastUpdated: false
original: ["https://github.com/regaly/flipperzero-lidar_emulator", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/lidar_emulator"]
---
# LIDAR Emulator

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/lidar_emulator.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">Infracrveno</span>
</div>

Emitira infracrvene impulsne uzorke koji emuliraju signale LIDAR / laserskih mjerača brzine putem IR odašiljača.

![Snimka zaslona aplikacije LIDAR Emulator na Flipper Zero](/pack/screens/lidar_emulator.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | Infracrveno |
| **Putanja na SD kartici** | `/ext/apps/Infrared/lidar_emulator.fap` |
| **Autor** | regaly |
| **Verzija** | `0.3` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/lidar_emulator) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/regaly/flipperzero-lidar_emulator" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → Infrared → LIDAR Emulator`, odaberite uzorak pod `Predefined GUNs` ili otvorite `Settings` za odabir `IR Output` (unutarnji IR LED ili vanjski GPIO `A7`, pin 2) i `5V on GPIO`.
- Usmjerite prema testnom cilju i pritisnite te držite `OK` za neprekidno odašiljanje (plavi LED svijetli dok je aktivan); pritisnite `Back` za izlaz.
- Namijenjeno testiranju odziva LIDAR ometača (ne može ometati policijske LIDAR uređaje; minimalni impuls unutarnjeg IR-a iznosi ~`2 µs` u odnosu na `10–30 ns` kod pravih LIDAR pištolja).

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/regaly/flipperzero-lidar_emulator)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/lidar_emulator)
- [Flipper Lab katalog](https://lab.flipper.net/apps/lidar_emulator)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
