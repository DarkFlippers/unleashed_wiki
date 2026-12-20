---
title: "ESP Flasher"
description: "Flasher per moduli ESP con modalità QuickFlash e altre modifiche di @WillyJL, sorgenti firmware Marauder e BlackMagic."
pack: extra
category: "GPIO"
appid: "esp_flasher"
lastUpdated: false
original: ["https://github.com/0xchocolate/flipperzero-esp-flasher", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/esp_flasher"]
---
# ESP Flasher

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esp_flasher.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Flasher per moduli ESP con modalità QuickFlash e altre modifiche di @WillyJL, sorgenti firmware Marauder e BlackMagic.

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `ESP32` |
| **Percorso SD** | `/ext/apps/GPIO/ESP32/esp_flasher.fap` |
| **Autore** | 0xchocolate |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/esp_flasher) |

## Come usarla

- Collega la scheda ESP alla UART di Flipper (`TX` 13 / `RX` 14), a 5V (pin 1) e ai pin GPIO opzionali di boot/reset.
- Apri `Apps → GPIO → ESP32 → ESP Flasher` per flashare firmware (come Marauder o BlackMagic) in modalità standard o QuickFlash.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/0xchocolate/flipperzero-esp-flasher)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/esp_flasher)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/esp_flasher)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
