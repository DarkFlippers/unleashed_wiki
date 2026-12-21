---
title: "Flashlight"
description: "Abilita 3,3 V sul pin 7/C3 premendo OK e lo lascia attivo anche all'uscita dall'app."
pack: extra
category: "GPIO"
appid: "flashlight"
lastUpdated: false
original: ["https://github.com/xMasterX/flipper-flashlight", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-flashlight"]
---
# Flashlight

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flashlight.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Abilita 3,3 V sul pin 7/C3 premendo OK e lo lascia attivo anche all'uscita dall'app.

![Screenshot di Flashlight su Flipper Zero](/pack/screens/flashlight.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Percorso SD** | `/ext/apps/GPIO/flashlight.fap` |
| **Autore** | @xMasterX |
| **Versione** | `1.3` |
| **Catalogo ufficiale** | [Pubblicata da UFW](https://lab.flipper.net/apps/flashlight) |

## Come usarla

- Collega un LED esterno tra il pin 7 (`C3`) di Flipper per `+` e un pin `GND`.
- Apri `Apps → GPIO → Flashlight` e premi `OK` per erogare 3.3V sul pin 7 (`C3`); l'alimentazione resta attiva anche dopo l'uscita dall'app.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/xMasterX/flipper-flashlight)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-flashlight)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/flashlight)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
