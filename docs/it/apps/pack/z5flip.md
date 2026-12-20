---
title: "Z5Flip"
description: "Z5Flip: editor del database chiavi per controller IronLogic Z-5R."
pack: extra
category: "GPIO"
appid: "z5flip"
lastUpdated: false
original: ["https://github.com/Tobirg/z5flip", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/z5flip"]
---
# Z5Flip

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/z5flip.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Z5Flip: editor del database chiavi per controller IronLogic Z-5R.

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `Programmers` |
| **Percorso SD** | `/ext/apps/GPIO/Programmers/z5flip.fap` |
| **Autore** | Tobirg |
| **Versione** | `1.0` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/z5flip) |

## Come usarla

- Collega un'EEPROM I2C IronLogic Z-5R (24C64/24C32) ai pin `C0` (pin 16, SCL) e `C1` (pin 15, SDA) di Flipper.
- Apri `Apps → GPIO → Programmers → Z5Flip` per leggere, modificare, contrassegnare, eliminare e scrivere le voci del database chiavi.
- Importa/esporta file `.bin` BaseZ5R in `/ext/apps_data/z5flip`, oppure esporta le chiavi come `.ibtn` (`/ext/ibutton`) e `.rfid` (`/ext/lfrfid`).

## Note del pacchetto

Legge, modifica e scrive i database chiavi dei controller d'accesso IronLogic Z-5R direttamente su EEPROM I2C (24C64/24C32), con import/export `.bin` BaseZ5R ed export chiavi `.ibtn`/`.rfid`.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/Tobirg/z5flip)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/z5flip)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/z5flip)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
