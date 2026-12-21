---
title: "[MH-Z19] CO2 sensor"
description: "Legge in tempo reale la concentrazione di CO2 in ppm da un sensore di gas a infrarossi MH-Z19 / MH-Z19B via UART."
pack: extra
category: "GPIO"
appid: "mh_z19"
lastUpdated: false
original: ["https://github.com/meshchaninov/flipper-zero-mh-z19", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mh_z19"]
---
# [MH-Z19] CO2 sensor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mh_z19.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Legge in tempo reale la concentrazione di CO2 in ppm da un sensore di gas a infrarossi MH-Z19 / MH-Z19B via UART.

![Screenshot di [MH-Z19] CO2 sensor su Flipper Zero](/pack/screens/mh_z19.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `Sensors` |
| **Percorso SD** | `/ext/apps/GPIO/Sensors/mh_z19.fap` |
| **Autore** | meshchaninov |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/mh_z19) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/meshchaninov/flipper-zero-mh-z19" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega un sensore CO2 MH-Z19 o MH-Z19B ai GPIO di Flipper: `5V` (pin 1) → `5V`, `GND` (pin 8) → `GND` e `A6` (pin 3) → `PWM`.
- Apri `Apps → GPIO → Sensors → [MH-Z19] CO2 sensor` per leggere in tempo reale sullo schermo la concentrazione di CO2 in ppm.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/meshchaninov/flipper-zero-mh-z19)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mh_z19)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/mh_z19)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
