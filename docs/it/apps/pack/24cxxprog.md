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

![Screenshot di 24Cxx Programmer su Flipper Zero](/pack/screens/24cxxprog.png)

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

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/kamylwnb/24cxxprog" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega un chip EEPROM I2C 24Cxx a Flipper sui pin `C0` (`SCL`), `C1` (`SDA`), `3.3V` e `GND`.
- Apri `Apps → GPIO → Programmers → 24Cxx Programmer` per leggere (visualizzatore esadecimale scorrevole), scrivere indirizzi specifici o cancellare per byte, pagina o intero chip.
- Esporta o ripristina backup `.bin` e `.rom` in `/ext/24cxxprog` con avanzamento in tempo reale.
- Configura l'indirizzo I2C (`0x50`–`0x57`), la dimensione di memoria automatica o manuale (`1KB`–`64KB`+) e la dimensione di pagina (`8`–`256` byte); le impostazioni vengono salvate tra gli avvii.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/kamylwnb/24cxxprog)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/24cxxprog)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/24cxxprog)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
