---
title: "[HC-SR] Dist. Sensor"
description: "Lettore per sensore di distanza HC-SR(04)."
pack: base
category: "GPIO"
appid: "hc_sr04"
lastUpdated: false
original: ["https://github.com/Sanqui/flipperzero-firmware/tree/hc_sr04", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/hc_sr04"]
---
# [HC-SR] Dist. Sensor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/hc_sr04.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Lettore per sensore di distanza HC-SR(04).

![Screenshot di [HC-SR] Dist. Sensor su Flipper Zero](/pack/screens/hc_sr04.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | GPIO |
| **Sottocartella** | `Sensors` |
| **Percorso SD** | `/ext/apps/GPIO/Sensors/hc_sr04.fap` |
| **Autore** | @xMasterX (first implementation by @Sanqui) |
| **Versione** | `1.1` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

- Collega un sensore a ultrasuoni HC-SR04 a `5V` (pin 1), `GND`, `TX` (pin 13) e `RX` (pin 14).
- Apri `Apps → GPIO → Sensors → [HC-SR] Dist. Sensor` per leggere in tempo reale le misure di distanza sullo schermo.

## Note del pacchetto

(originale di Sanqui) - Come collegare -> (5V -> VCC) / (GND -> GND) / (13\.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/Sanqui/flipperzero-firmware/tree/hc_sr04)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/hc_sr04)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
