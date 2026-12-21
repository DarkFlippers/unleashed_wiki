---
title: "[TEA5767] FM Radio"
description: "Sintonizza e controlla un modulo ricevitore radio FM I2C esterno TEA5767 da Flipper Zero."
pack: extra
category: "GPIO"
appid: "fmradio_controller"
lastUpdated: false
original: ["https://coolshrimp/flipperzero-firmware-wPlugins/", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fm_radio_controller"]
---
# [TEA5767] FM Radio

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fmradio_controller.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Sintonizza e controlla un modulo ricevitore radio FM I2C esterno TEA5767 da Flipper Zero.

![Screenshot di [TEA5767] FM Radio su Flipper Zero](/pack/screens/fmradio_controller.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Percorso SD** | `/ext/apps/GPIO/fmradio_controller.fap` |
| **Autore** | coolshrimp |
| **Versione** | `0.8` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/hangman) |

## Come usarla

- Collega un modulo radio FM TEA5767 esterno ai pin I2C di Flipper (`C0` SCL / `C1` SDA).
- Apri `Apps → GPIO → [TEA5767] FM Radio`, regola `Freq (MHz)` e `Volume` in `Config`, poi seleziona `Listen Now`.
- Usa `Left`/`Right` per cercare verso il basso/alto, `Up`/`Down` per cambiare preset e `OK` per attivare/disattivare il muto.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://coolshrimp/flipperzero-firmware-wPlugins/)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fm_radio_controller)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/hangman)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
