---
title: "USB CD-ROM"
description: "Emulira USB CD/DVD-ROM pogon iz .iso slika na SD kartici."
pack: extra
category: "USB"
appid: "usb_cdrom"
lastUpdated: false
original: ["https://github.com/piersroberts/flippercd", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/usb_cdrom"]
---
# USB CD-ROM

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/usb_cdrom.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Emulira USB CD/DVD-ROM pogon iz .iso slika na SD kartici.

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | USB |
| **Putanja na SD kartici** | `/ext/apps/USB/usb_cdrom.fap` |
| **Autor** | piersroberts |
| **Verzija** | `0.1.2` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/piersroberts/flippercd" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Postavite obične `.iso` slike s veličinom sektora 2048 bajtova manje od 4 GB na SD karticu (`.bin`/`.cue`, `.nrg`, `.mdf` i audio CD-ovi nisu podržani).
- Otvorite `Apps → USB → USB CD-ROM`, po želji promijenite `Disc type` (slike >912 MB zadano koriste DVD-ROM), odaberite `Insert disc` i spojite putem USB-a.
- Pritisnite `OK` za izbacivanje (ili držite `OK` za prisilno izbacivanje kada je `Locked` od BIOS-a/DOS-a), ponovno pritisnite `OK` za zamjenu `.iso` datoteka u hodu i pritisnite `Back` za odspajanje.
- Za pokretanje računala najprije odaberite `.iso`, spojite izravno na stražnji USB priključak (bez čvorišta) i u izborniku pokretanja izaberite `USB CDROM` ili `USB CD/DVD`.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/piersroberts/flippercd)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/usb_cdrom)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
