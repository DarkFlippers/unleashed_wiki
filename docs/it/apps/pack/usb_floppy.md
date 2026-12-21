---
title: "USB Floppy"
description: "Emula un'unità floppy USB (UFI) da un'immagine disco da 720K o 1.44M."
pack: extra
category: "USB"
appid: "usb_floppy"
lastUpdated: false
original: ["https://github.com/piersroberts/flipperfloppy", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/usb_floppy"]
---
# USB Floppy

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/usb_floppy.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Emula un'unità floppy USB (UFI) da un'immagine disco da 720K o 1.44M.

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | USB |
| **Percorso SD** | `/ext/apps/USB/usb_floppy.fap` |
| **Autore** | piersroberts |
| **Versione** | `0.1.3` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/piersroberts/flipperfloppy" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Copia sulla scheda SD immagini floppy `.img` di dimensione esatta (`1,474,560` byte per 1.44M o `737,280` byte per 720K).
- Apri `Apps → USB → USB Floppy`, imposta `Transport` (prima `CBI`, oppure `Bulk-Only` se il BIOS non lo vede) e `Write protect` (sola lettura), poi scegli `Select disk image`.
- Per avviare un PC datato, carica prima l'immagine, collega direttamente a una porta USB posteriore (senza hub), attiva il supporto USB legacy e avvia `USB-FDD` o `USB Floppy`.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/piersroberts/flipperfloppy)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/usb_floppy)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
