---
title: "USB CD-ROM"
description: "Emula un'unità CD/DVD-ROM USB a partire da immagini .iso sulla scheda SD."
pack: extra
category: "USB"
appid: "usb_cdrom"
lastUpdated: false
original: ["https://github.com/piersroberts/flippercd", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/usb_cdrom"]
---
# USB CD-ROM

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/usb_cdrom.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Emula un'unità CD/DVD-ROM USB a partire da immagini .iso sulla scheda SD.

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | USB |
| **Percorso SD** | `/ext/apps/USB/usb_cdrom.fap` |
| **Autore** | piersroberts |
| **Versione** | `0.1.2` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/piersroberts/flippercd" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Copia immagini `.iso` standard con settori da 2048 byte sotto i 4 GB sulla scheda SD (`.bin`/`.cue`, `.nrg`, `.mdf` e CD audio non sono supportati).
- Apri `Apps → USB → USB CD-ROM`, imposta opzionalmente `Disc type` (le immagini >912 MB usano DVD-ROM di default), scegli `Insert disc` e collega via USB.
- Premi `OK` per espellere (o tieni `OK` per espulsione forzata se `Locked` da BIOS/DOS), premi di nuovo `OK` per cambiare `.iso` al volo e `Back` per disconnettere.
- Per avviare un PC, seleziona prima la `.iso`, collega direttamente a una porta USB posteriore (senza hub) e scegli `USB CDROM` o `USB CD/DVD` nel menu di boot.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/piersroberts/flippercd)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/usb_cdrom)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
