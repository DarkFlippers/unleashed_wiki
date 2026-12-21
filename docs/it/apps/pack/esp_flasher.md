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

![Screenshot di ESP Flasher su Flipper Zero](/pack/screens/esp_flasher.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `ESP32` |
| **Percorso SD** | `/ext/apps/GPIO/ESP32/esp_flasher.fap` |
| **Autore** | 0xchocolate |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/esp_flasher) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/0xchocolate/flipperzero-esp-flasher" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega un target ESP (`ESP32`, `ESP8266`, `ESP32-S2`/`S3`, `ESP32-C2`/`C3`, `ESP32-H2` o Wi-Fi Devboard) alla UART di Flipper (`TX` 13 / `RX` 14), a `5V` (pin 1) e agli eventuali pin di boot/reset.
- Apri `Apps → GPIO → ESP32 → ESP Flasher` per flashare il firmware direttamente dalla scheda SD senza PC, in modalità standard o `QuickFlash`.
- Per Marauder sulla Wi-Fi Devboard, copia i 3 binari (`0x1000` bootloader, `0x8000` partizioni, `0x10000` firmware; `Boot App` non è necessario, mentre altre schede ESP usano in genere tutti e 4 i file).
- Usa con cautela: gli offset di memoria flash sono preimpostati per ciascuna famiglia di chip ESP.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/0xchocolate/flipperzero-esp-flasher)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/esp_flasher)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/esp_flasher)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
