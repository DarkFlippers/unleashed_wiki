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

![Screenshot di UHF Expansion su Flipper Zero](/pack/screens/uhf_expansion.png)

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

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/mtoolstec/fz-uhf-expansion" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega l'espansione UHF MTools via USART (115200 baud): `pin 13` (`TX`)→`RX`, `pin 14` (`RX`)→`TX`, `pin 16` (`C0`)→`RST` attivo-basso, `3.3V`→`VCC`, `pin 18` (`GND`)→`GND`.
- Apri `Apps → GPIO → UHF → UHF Expansion` per `Inventory Scan` (inclusi tag senza EPC tramite TID), `TID Decoder`, `EPC Fuzzing` ed `EPC ASCII` (editor EPC 96 bit a 12 caratteri).
- Usa `EPC Filter` per segnalare con bip/schermata corrispondenze ASCII case-insensitive (`Back` modifica il filtro, `Right` passa alla vista solo elenco) e leggi/scrivi selettivamente i banchi EPC, TID o User.
- Configura i preset regionali (`FCC`, `ETSI`, `CHN`, personalizzato) e la potenza RF `0`–`20 dBm`; le librerie tag salvate si trovano in `/ext/apps_data/uhf_expansion/`.

## Note del pacchetto

Inventario RFID UHF, lettura/scrittura memoria tag, filtro EPC, preset regione/frequenza (FCC, ETSI, CHN, personalizzato) e libreria di tag salvati per la scheda di espansione UHF MTools.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/mtoolstec/fz-uhf-expansion)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uhf_expansion)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/uhf_expansion)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
