---
title: "[GPIO] i2c Tools"
description: "Raccolta di strumenti I2C per Flipper Zero."
pack: base
category: "GPIO"
appid: "i2ctools"
lastUpdated: false
original: ["https://github.com/NaejEL/flipperzero-i2ctools", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_i2ctools"]
---
# [GPIO] i2c Tools

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/i2ctools.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Raccolta di strumenti I2C per Flipper Zero.

![Screenshot di [GPIO] i2c Tools su Flipper Zero](/pack/screens/i2ctools.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | GPIO |
| **Percorso SD** | `/ext/apps/GPIO/i2ctools.fap` |
| **Autore** | @NaejEL |
| **Versione** | `1.1` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/i2ctools) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/NaejEL/flipperzero-i2ctools" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega il dispositivo I2C a `3.3V` ai pin `C0` (`SCL`, pin 16), `C1` (`SDA`, pin 15) e `GND`; usa un isolatore I2C come `ISO1541` se la tensione logica del target non è certa.
- Apri `Apps → GPIO → [GPIO] i2c Tools` per eseguire `Scanner` (trova gli indirizzi delle periferiche), `Sender` (invia comandi e legge risposte) o fare sniffing del traffico sul bus.

## Note del pacchetto

C0 -> SCL / C1 -> SDA / GND -> GND.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/NaejEL/flipperzero-i2ctools)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_i2ctools)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/i2ctools)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
