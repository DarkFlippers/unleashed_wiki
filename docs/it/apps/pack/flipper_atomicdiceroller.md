---
title: "[J305] Atomic Dice Roller"
description: "Generatore hardware di lanci di dadi realmente casuali basato sugli impulsi di radiazione di un modulo esterno con tubo Geiger J305."
pack: extra
category: "GPIO"
appid: "flipper_atomicdiceroller"
lastUpdated: false
original: ["https://github.com/Ka3u6y6a/flipper-zero-dice", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_atomicdiceroller"]
---
# [J305] Atomic Dice Roller

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_atomicdiceroller.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Generatore hardware di lanci di dadi realmente casuali basato sugli impulsi di radiazione di un modulo esterno con tubo Geiger J305.

![Screenshot di [J305] Atomic Dice Roller su Flipper Zero](/pack/screens/flipper_atomicdiceroller.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Percorso SD** | `/ext/apps/GPIO/flipper_atomicdiceroller.fap` |
| **Autore** | Ka3u6y6a |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/dice_app) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/Ka3u6y6a/flipper-zero-dice" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega un modulo esterno con tubo Geiger J305 a `5V` (pin 1), `GND` e al pin segnale `A7` (pin 2).
- Apri `Apps → GPIO → [J305] Atomic Dice Roller` per lanciare dadi realmente casuali guidati dagli impulsi di radiazione in ingresso.
- Supporta i tipi `Coin`, `d4`, `d6`, `d8`, `d10`, `d12`, `d20` e `d100`.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/Ka3u6y6a/flipper-zero-dice)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_atomicdiceroller)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/dice_app)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
