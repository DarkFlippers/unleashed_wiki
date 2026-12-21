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

![Screenshot di Z5Flip su Flipper Zero](/pack/screens/z5flip.png)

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

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/Tobirg/z5flip" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Scollega l'alimentazione 12V del Z-5R e collega il suo header jumper 2x4: `2` (`SDA`)→`C1` (`pin 15`), `6` (`SCL`)→`C0` (`pin 16`), `5` (alimentazione EEPROM)→`5V` (`pin 1`), `7`/`8`→`GND` (`pin 18`); lascia `1` scollegato.
- Apri `Apps → GPIO → Programmers → Z5Flip` (`Info / connection` mostra il cablaggio) ed esegui `Read: controller / file` (salva automaticamente `controller_last.bin` o carica `.bin` da 4/8 KB da `/ext/apps_data/z5flip/`).
- In `Base` usa `Add key` (Normal/Master/Blocking/Inactive via iButton DS1990, RFID EM4100/H10301, `.ibtn`/`.rfid` o 12 cifre esadecimali) e `Set open time`.
- Usa `Edit keys list` per filtrare, cambiare tipo, eliminare o esportare in `/ext/ibutton/` e `/ext/lfrfid/`, poi `Save to: controller / file / both` (verificato con richiesta backup) o `Erase controller`.

## Note del pacchetto

Legge, modifica e scrive i database chiavi dei controller d'accesso IronLogic Z-5R direttamente su EEPROM I2C (24C64/24C32), con import/export `.bin` BaseZ5R ed export chiavi `.ibtn`/`.rfid`.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/Tobirg/z5flip)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/z5flip)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/z5flip)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
