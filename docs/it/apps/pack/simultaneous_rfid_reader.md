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

![Screenshot di Simultaneous UHF RFID Reader su Flipper Zero](/pack/screens/simultaneous_rfid_reader.png)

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

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/haffnerriley/Simultaneous-UHF-RFID-FlipperZero" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega un lettore UHF M6E Nano, M7E Hecto o YRM1000 alla UART di Flipper (`TX` pin 13 / `RX` pin 14) e a `5V` (`pin 1`).
- Apri `Apps → GPIO → UHF → Simultaneous UHF RFID Reader`, regola `Configure` e avvia `Read` (M6E/M7E leggono fino a 150 tag/s e scorrono più tag).
- Ispeziona in scorrimento i banchi EPC, TID, User e Reserved, oppure gestisci i tag in `Saved` (`Tag Data`, `Write`, `Lock`, `Kill`, `Rename`, `Delete`).
- I tag salvati risiedono in `/ext/apps_data/simultaneous_rfid_reader/`; la scrittura TID fallisce sui tag bloccati e lock/kill sono limitati su M6E/M7E.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/haffnerriley/Simultaneous-UHF-RFID-FlipperZero)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/simultaneous_rfid_reader)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/simultaneous_rfid_reader)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
