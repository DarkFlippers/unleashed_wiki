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

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/ZombieDolphin/BadUSB_MSC" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Posiziona i payload DuckyScript `.txt` in `/ext/badusb` e apri `Apps → USB → BadUSB MSC` per usare una tastiera HID insieme a un disco virtuale FAT16 persistente da 8 MiB (`drive.img`, etichettato `BADUSBMSC` su Windows).
- Usa `BadUSB` per scegliere uno script e configurare layout tastiera (55 layout `.kl` autoinstallati senza sovrascrivere quelli personalizzati), identità USB o trasporto HID USB/BLE (il disco MSC funziona solo via USB).
- Usa `Files` per sfogliare e gestire i file locali sul volume FAT16 isolato; i dati dell'app risiedono in `/ext/apps_data/badusb_msc`.
- Espelli in sicurezza `BADUSBMSC` sull'host prima di chiudere l'app o scollegare il cavo USB per evitare di corrompere il disco virtuale.

## Note del pacchetto

Dispositivo composito USB HID BadUSB + unità USB Mass Storage FAT16 isolata con file manager su dispositivo. Correzioni RAM/OOM, stabilità USB HID/MSC, rimontaggio FAT16, `assets/layouts` e nome storage configurabile di @xMasterX.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/ZombieDolphin/BadUSB_MSC)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/badusb_msc)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
