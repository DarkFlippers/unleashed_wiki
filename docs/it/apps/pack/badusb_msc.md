---
title: "BadUSB MSC"
description: "Script BadUSB e archiviazione di massa USB isolata."
pack: extra
category: "USB"
appid: "badusb_msc"
lastUpdated: false
original: ["https://github.com/ZombieDolphin/BadUSB_MSC", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/badusb_msc"]
---
# BadUSB MSC

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/badusb_msc.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Script BadUSB e archiviazione di massa USB isolata.

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | USB |
| **Percorso SD** | `/ext/apps/USB/badusb_msc.fap` |
| **Autore** | ZombieDolphin |
| **Versione** | `0.1` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

- Metti gli script Ducky `.txt` in `/ext/badusb` e apri `Apps → USB → BadUSB MSC` per eseguire BadUSB insieme a un'unità USB Mass Storage FAT16 isolata.
- Imposta `Connection`, `Keyboard Layout (global)` (`.kl`), `Storage Name`, i descrittori USB (`Set Manufacturer/Product Name`) o le opzioni BLE nelle impostazioni.
- Gestisci i file sull'unità FAT16 isolata tramite il file manager integrato; i dati dell'app risiedono in `/ext/apps_data/badusb_msc`.

## Note del pacchetto

Dispositivo composito USB HID BadUSB + unità USB Mass Storage FAT16 isolata con file manager su dispositivo. Correzioni RAM/OOM, stabilità USB HID/MSC, rimontaggio FAT16, `assets/layouts` e nome storage configurabile di @xMasterX.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/ZombieDolphin/BadUSB_MSC)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/badusb_msc)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
