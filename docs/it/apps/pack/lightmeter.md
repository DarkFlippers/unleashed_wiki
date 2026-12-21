---
title: "Lightmeter"
description: "App esposimetro per fotografia."
pack: base
category: "GPIO"
appid: "lightmeter"
lastUpdated: false
original: ["https://github.com/oleksiikutuzov/flipperzero-lightmeter", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/lightmeter"]
---
# Lightmeter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/lightmeter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

App esposimetro per fotografia.

![Screenshot di Lightmeter su Flipper Zero](/pack/screens/lightmeter.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | GPIO |
| **Sottocartella** | `Sensors` |
| **Percorso SD** | `/ext/apps/GPIO/Sensors/lightmeter.fap` |
| **Autore** | Oleksii Kutuzov |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/lightmeter) |

## Come usarla

- Collega un sensore di luce I2C BH1750 o MAX44009 a `3.3V`, `GND`, `C0` (`SCL`) e `C1` (`SDA`) (verifica in `Help and Pinout`).
- Apri `Apps → GPIO → Sensors → Lightmeter` e seleziona `Sensor`, `I2C address` e `Resolution`.
- Regola `ISO`, `ND factor` e `Diffusion dome` per le letture esposimetriche, oppure attiva `Lux meter only` per l'output grezzo in lux.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/oleksiikutuzov/flipperzero-lightmeter)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/lightmeter)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/lightmeter)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
