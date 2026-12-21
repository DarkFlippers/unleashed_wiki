---
title: "Camera"
description: "Streaming live e acquisizione foto con ESP32-CAM."
pack: extra
category: "GPIO"
appid: "camera"
lastUpdated: false
original: ["https://github.com/Z4urce/flipper-camera", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero-camera"]
---
# Camera

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/camera.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Streaming live e acquisizione foto con ESP32-CAM.

![Screenshot di Camera su Flipper Zero](/pack/screens/camera.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `ESP32` |
| **Percorso SD** | `/ext/apps/GPIO/ESP32/camera.fap` |
| **Autore** | Z4urce |
| **Catalogo ufficiale** | [Pubblicata da UFW](https://lab.flipper.net/apps/bt_trigger) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/Z4urce/flipper-camera" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega un modulo `ESP32-CAM` alla UART di Flipper (`TX` 13 / `RX` 14) e apri `Apps → GPIO → ESP32 → Camera` per l'anteprima dal vivo.
- Controlli: `Up`/`Down` regolano il contrasto, `Left` inverte i colori, `Right` attiva/disattiva il dithering, `OK` scatta una foto e `Back` chiude l'app.
- Le foto `.bmp` scattate vengono salvate in `/ext/DCIM`.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/Z4urce/flipper-camera)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero-camera)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/bt_trigger)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
