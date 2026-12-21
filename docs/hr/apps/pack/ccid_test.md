---
title: "CCID Emu"
description: "Emulira USB čitač pametnih kartica (CCID) s ISO7816 T=0 karticom."
pack: extra
category: "USB"
appid: "ccid_test"
lastUpdated: false
original: ["https://github.com/kidbomb/flipper-ccid-app", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_ccid_app"]
---
# CCID Emu

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ccid_test.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Emulira USB čitač pametnih kartica (CCID) s ISO7816 T=0 karticom.

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | USB |
| **Putanja na SD kartici** | `/ext/apps/USB/ccid_test.fap` |
| **Autor** | Filipe Rodrigues |
| **Verzija** | `1.0` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/ccid_test) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/kidbomb/flipper-ccid-app" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite Flipper putem USB-C kabela i otvorite `Apps → USB → CCID Emu`; uređaj se prijavljuje kao USB CCID čitač pametnih kartica (`VID 0x076B`, `PID 0x3A21`) s automatski umetnutom virtualnom ISO7816 `T=0` karticom (`ATR 3B 00`).
- Komunicirajte s njim putem PC/SC klijenta na računalu kao što su `pcsc_scan` ili `opensc-tool` (na Linuxu mora raditi `pcscd`; podržani su kratki APDU-i do 255 bajtova).
- Odaberite `Insert smartcard` ili `Remove smartcard` za simulaciju događaja kartice te pritisnite `Back` za izlaz i povratak u normalni Flipper USB način rada.
- Emulator samo za razvoj i testiranje: odgovara na testne APDU naredbe i ne može čitati ni klonirati fizičke pametne kartice, a USB serijska konzola nije dostupna dok radi.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/kidbomb/flipper-ccid-app)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_ccid_app)
- [Flipper Lab katalog](https://lab.flipper.net/apps/ccid_test)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
