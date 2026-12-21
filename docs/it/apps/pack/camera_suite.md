---
title: "[ESP32] Camera Suite"
description: "Suite fotocamera per il modulo ESP32-CAM di Flipper Zero."
pack: base
category: "GPIO"
appid: "camera_suite"
lastUpdated: false
original: ["https://github.com/CodyTolene/Flipper-Zero-Cam", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/camera_suite"]
---
# [ESP32] Camera Suite

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/camera_suite.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Suite fotocamera per il modulo ESP32-CAM di Flipper Zero.

![Screenshot di [ESP32] Camera Suite su Flipper Zero](/pack/screens/camera_suite.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | GPIO |
| **Sottocartella** | `ESP32` |
| **Percorso SD** | `/ext/apps/GPIO/ESP32/camera_suite.fap` |
| **Autore** | @CodyTolene @Z4urce @leedave @rnadyrshin |
| **Versione** | `1.9` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/camera_suite) |

## Come usarla

- Collega un modulo ESP32-CAM via UART (`TX 13` / `RX 14`), quindi apri `Apps → GPIO → ESP32 → [ESP32] Camera Suite`.
- Scegli `Stream Camera to Screen` per la visualizzazione live, oppure apri `Camera Settings` per regolare `Orientation`, `Dithering Type` e `Flash`.
- Configura il feedback in `Application Settings` o consulta `Camera Suite Guide`; le foto `.bmp` scattate vengono salvate in `/ext/DCIM`.

## Guida dettagliata

- [Leggi la guida wiki completa per questa app](/it/gpio/esp32)

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/CodyTolene/Flipper-Zero-Cam)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/camera_suite)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/camera_suite)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
