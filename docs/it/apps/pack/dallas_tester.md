---
title: "Dallas Tester"
description: "Tester in sola lettura per chiavi e blank Dallas iButton: misura il tempo basso di rilevamento presenza 1-Wire (tPDL) con il contatore di cicli DWT, con intervallo/jitter, tPDH e family code. Non scrive mai sulla chiave."
pack: base
category: "iButton"
appid: "dallas_tester"
lastUpdated: false
original: ["https://github.com/DarkFlippers/flipper-dallas-tester", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper-dallas-tester"]
---
# Dallas Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dallas_tester.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">iButton</span>
</div>

Tester in sola lettura per chiavi e blank Dallas iButton: misura il tempo basso di rilevamento presenza 1-Wire (tPDL) con il contatore di cicli DWT, con intervallo/jitter, tPDH e family code. Non scrive mai sulla chiave.

![Screenshot di Dallas Tester su Flipper Zero](/pack/screens/dallas_tester.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | iButton |
| **Percorso SD** | `/ext/apps/iButton/dallas_tester.fap` |
| **Autore** | mishamyte |
| **Versione** | `0.1` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

- Apri `Apps → iButton → Dallas Tester` e scegli `Test` (strumento da banco in sola lettura; non scrive mai sulle chiavi).
- Appoggia una chiave o un blank Dallas iButton (DS1990A, RW1990, TM1990) sui contatti iButton di Flipper.
- Verifica `FAM` (`01` per DS1990), `CRC ok` e la mediana `tPDL` (~100–160 µs indica un blank affidabile per citofoni esigenti).

## Note del pacchetto

Misuratore da banco in sola lettura di tPDL e family code per chiavi e blank iButton / Dallas (DS1990A, RW1990, TM1990 …).

## Come ottenerla

Preinstallata nella build predefinita di Unleashed e nella build e. Per installarla separatamente, scarica il pacchetto Base dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/DarkFlippers/flipper-dallas-tester)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper-dallas-tester)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
