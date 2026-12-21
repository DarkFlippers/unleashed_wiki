---
title: "Radiation Sensor"
description: "Funziona con il modulo esterno RadSens."
pack: extra
category: "GPIO"
appid: "rad_sens"
lastUpdated: false
original: ["https://github.com/sionyx/flipper_radsens", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_radsens"]
---
# Radiation Sensor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/rad_sens.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Funziona con il modulo esterno RadSens.

![Screenshot di Radiation Sensor su Flipper Zero](/pack/screens/rad_sens.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `Sensors` |
| **Percorso SD** | `/ext/apps/GPIO/Sensors/rad_sens.fap` |
| **Autore** | @sionyx |
| **Versione** | `1.0` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/radsens) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/sionyx/flipper_radsens" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega un modulo dosimetro con tubo Geiger RadSens ai pin I2C di Flipper (`C0` SCL / `C1` SDA) e apri `Apps → GPIO → Sensors → Radiation Sensor`.
- Premi `Up` per attivare/disattivare un impulso di vibrazione a ogni particella rilevata, `Right` per passare a Plot Mode e `Left` per tornare a Measurement Mode.
- RadSens continua a contare le particelle finché è alimentato e l'app conserva i conteggi accumulati tra gli avvii.

## Note del pacchetto

funziona con modulo RadSens.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/sionyx/flipper_radsens)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_radsens)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/radsens)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
