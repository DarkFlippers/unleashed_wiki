---
title: "BadUSB MSC"
description: "BadUSB skripte i izolirana USB masovna pohrana."
pack: extra
category: "USB"
appid: "badusb_msc"
lastUpdated: false
original: ["https://github.com/ZombieDolphin/BadUSB_MSC", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/badusb_msc"]
---
# BadUSB MSC

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/badusb_msc.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

BadUSB skripte i izolirana USB masovna pohrana.

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | USB |
| **Putanja na SD kartici** | `/ext/apps/USB/badusb_msc.fap` |
| **Autor** | ZombieDolphin |
| **Verzija** | `0.1` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/ZombieDolphin/BadUSB_MSC" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Postavite DuckyScript `.txt` skripte u `/ext/badusb` i otvorite `Apps → USB → BadUSB MSC` za pokretanje HID tipkovnice uz trajni virtualni FAT16 disk od 8 MiB (`drive.img`, na Windowsu označen kao `BADUSBMSC`).
- Koristite `BadUSB` za odabir skripte i konfiguraciju rasporeda tipkovnice (55 `.kl` rasporeda instalira se automatski bez prepisivanja prilagođenih), USB identiteta ili USB/BLE HID prijenosa (MSC pogon radi samo putem USB-a).
- Koristite `Files` za pregledavanje i upravljanje lokalnim datotekama na izoliranom FAT16 volumenu; podaci aplikacije spremaju se u `/ext/apps_data/badusb_msc`.
- Sigurno izbacite `BADUSBMSC` na računalu prije zatvaranja aplikacije ili odspajanja USB-a kako biste spriječili oštećenje virtualnog diska.

## Napomene paketa

Kompozitni USB HID BadUSB + izolirani FAT16 USB pogon za masovnu pohranu s upraviteljem datoteka na uređaju. Ispravci RAM/OOM, stabilnosti USB HID/MSC, ponovnog montiranja FAT16, `assets/layouts` i prilagodljivog naziva pohrane autora @xMasterX.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/ZombieDolphin/BadUSB_MSC)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/badusb_msc)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
