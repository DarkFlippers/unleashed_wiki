---
title: "24Cxx Programmer"
description: "Programmatore EEPROM 24Cxx via I2C con opzioni di lettura, scrittura, cancellazione e dump/ripristino."
pack: extra
category: "GPIO"
appid: "24cxxprog"
lastUpdated: false
original: ["https://github.com/kamylwnb/24cxxprog", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/24cxxprog"]
---
# 24Cxx Programmer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/24cxxprog.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Programmatore EEPROM 24Cxx via I2C con opzioni di lettura, scrittura, cancellazione e dump/ripristino.

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `Programmers` |
| **Percorso SD** | `/ext/apps/GPIO/Programmers/24cxxprog.fap` |
| **Autore** | @Dr.Mosfet |
| **Versione** | `2.1` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/24cxxprog) |

## Come usarla

- Collega un chip EEPROM I2C 24Cxx ai pin `C0` (`SCL`), `C1` (`SDA`), `3.3V` e `GND` di Flipper.
- Apri `Apps → GPIO → Programmers → 24Cxx Programmer` per leggere, scrivere, cancellare, eseguire dump o ripristinare file `.bin` e `.rom` in `/ext/24cxxprog`.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/kamylwnb/24cxxprog)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/24cxxprog)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/24cxxprog)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
