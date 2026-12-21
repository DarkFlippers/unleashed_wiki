---
title: "HID File Transfer"
description: "Preuzmite klijentsku aplikaciju u izvornom repozitoriju."
pack: extra
category: "USB"
appid: "hidtransfer"
lastUpdated: false
original: ["https://github.com/Kavakuo/HID-File-Transfer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/hid_file_transfer"]
---
# HID File Transfer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/hidtransfer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Preuzmite klijentsku aplikaciju u izvornom repozitoriju.

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | USB |
| **Putanja na SD kartici** | `/ext/apps/USB/hidtransfer.fap` |
| **Autor** | Kavakuo |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/Kavakuo/HID-File-Transfer" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Prenosi datoteke putem USB HID-a (~260 KB/s kroz 6 krajnjih točaka) bez pristupa USB masovnoj pohrani; zahtijeva Windows (PowerShell, dovoljne su osnovne ovlasti) ili Linux (potreban root).
- Faza 1: Otvorite uređivač teksta na računalu, pokrenite BadUSB payload `HIDMinimalClient` (~3 min), spremite i pokrenite dobivenu PowerShell/Bash skriptu, zatim raspakirajte i pokrenite stvoreni `.zip`.
- Faza 2: Otvorite `Apps → USB → HID File Transfer`, odaberite `Send Client` za slanje `HIDFullClient.zip`/`HIDFullClient.exe.zip` (~60 KB/s), zatim pokrenite `HIDFullClient` na računalu.
- Koristite `Send File` ili `Receive File` (ili `Debug Send`/`Debug Receive`) za razmjenu datoteka s računalom.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/Kavakuo/HID-File-Transfer)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/hid_file_transfer)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
