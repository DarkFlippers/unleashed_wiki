---
title: "UHF Expansion"
description: "Lettore di inventario RFID UHF tramite GPIO UART."
pack: extra
category: "GPIO"
appid: "uhf_expansion"
lastUpdated: false
original: ["https://github.com/mtoolstec/fz-uhf-expansion", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uhf_expansion"]
---
# UHF Expansion

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uhf_expansion.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

Lettore di inventario RFID UHF tramite GPIO UART.

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `UHF` |
| **Percorso SD** | `/ext/apps/GPIO/UHF/uhf_expansion.fap` |
| **Autore** | MTools Tec |
| **Versione** | `1.9` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/uhf_expansion) |

## Come usarla

- Collega una scheda di espansione UHF MTools alla UART di Flipper (`TX` 13 / `RX` 14) più i pin di controllo `A7` (pin 2) e `C0` (pin 16).
- Apri `Apps → GPIO → UHF → UHF Expansion` per eseguire scansioni di inventario, filtrare EPC, leggere/scrivere la memoria dei tag e impostare preset regionali (FCC, ETSI, CHN, personalizzato).
- Le librerie di tag salvati vengono memorizzate in `/ext/apps_data/uhf_expansion/`.

## Note del pacchetto

Inventario RFID UHF, lettura/scrittura memoria tag, filtro EPC, preset regione/frequenza (FCC, ETSI, CHN, personalizzato) e libreria di tag salvati per la scheda di espansione UHF MTools.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/mtoolstec/fz-uhf-expansion)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uhf_expansion)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/uhf_expansion)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
