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

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | GPIO |
| **Percorso SD** | `/ext/apps/GPIO/i2ctools.fap` |
| **Autore** | @NaejEL |
| **Versione** | `1.1` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/i2ctools) |

## Come usarla

- Collega il dispositivo I2C a 3.3V ai pin `C0` (`SCL`, pin 16), `C1` (`SDA`, pin 15) e `GND`; usa un isolatore I2C se i livelli di tensione non sono certi.
- Apri `Apps → GPIO → [GPIO] i2c Tools` per scansionare gli indirizzi, fare sniffing del traffico sul bus o ispezionare i dispositivi I2C collegati.

## Note del pacchetto

C0 -> SCL / C1 -> SDA / GND -> GND.

## Come ottenerla

Preinstallata nella build predefinita di Unleashed e nella build e. Per installarla separatamente, scarica il pacchetto Base dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/NaejEL/flipperzero-i2ctools)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_i2ctools)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/i2ctools)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
