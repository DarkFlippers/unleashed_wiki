---
title: "Scope"
description: "Applicazione oscilloscopio: applica il segnale al pin 16/PC0 con tensione da 0 V a 2,5 V e la massa al pin 18/GND."
pack: extra
category: "GPIO"
appid: "flipperscope"
lastUpdated: false
original: ["https://github.com/anfractuosity/flipperscope", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperscope"]
---
# Scope

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipperscope.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Applicazione oscilloscopio: applica il segnale al pin 16/PC0 con tensione da 0 V a 2,5 V e la massa al pin 18/GND.

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `Testers` |
| **Percorso SD** | `/ext/apps/GPIO/Testers/flipperscope.fap` |
| **Autore** | anfractuosity |
| **Versione** | `0.4` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/flipperscope) |

## Come usarla

- Applica il segnale in ingresso (da 0V a 2.5V max) al pin 16 (`PC0`) e collega la massa al pin 18 (`GND`).
- Apri `Apps → GPIO → Testers → Scope`, regola `Time period`, `Scale`, `FFT window` e `Measurement` in `Setup`, poi scegli `Run`.

## Note del pacchetto

Corretti problemi furi_bus da @xMasterX.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/anfractuosity/flipperscope)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperscope)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/flipperscope)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
