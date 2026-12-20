---
title: "Simultaneous UHF RFID Reader"
description: "Lettore RFID UHF simultaneo compatibile con lettori serie M6E Nano, M7E Hecto e YRM1000. Legge fino a 150 tag UHF al secondo con lettori ThingMagic."
pack: extra
category: "GPIO"
appid: "simultaneous_rfid_reader"
lastUpdated: false
original: ["https://github.com/haffnerriley/Simultaneous-UHF-RFID-FlipperZero", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/simultaneous_rfid_reader"]
---
# Simultaneous UHF RFID Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/simultaneous_rfid_reader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

Lettore RFID UHF simultaneo compatibile con lettori serie M6E Nano, M7E Hecto e YRM1000. Legge fino a 150 tag UHF al secondo con lettori ThingMagic.

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `UHF` |
| **Percorso SD** | `/ext/apps/GPIO/UHF/simultaneous_rfid_reader.fap` |
| **Autore** | @RileyHaffner |
| **Versione** | `1.1.2` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/simultaneous_rfid_reader) |

## Come usarla

- Collega un lettore UHF ThingMagic M6E Nano, M7E Hecto o YRM1000 alla UART di Flipper (`TX` 13 / `RX` 14) e a 5V (pin 1).
- Apri `Apps → GPIO → UHF → Simultaneous UHF RFID Reader`, regola le impostazioni in `Configure` e seleziona `Read` per l'inventario dei tag.
- Usa `Saved` per ispezionare `Tag Data` o usare `Write`, `Lock`, `Kill`, `Rename` o `Delete` sui tag; gli EPC salvati risiedono in `/ext/apps_data/simultaneous_rfid_reader/`.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/haffnerriley/Simultaneous-UHF-RFID-FlipperZero)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/simultaneous_rfid_reader)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/simultaneous_rfid_reader)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
