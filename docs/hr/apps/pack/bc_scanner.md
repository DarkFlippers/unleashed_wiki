---
title: "BarCode ScannerE"
description: "Emulira čitač crtičnih kodova za testiranje blagajni. Zašto kupovati skener kad imate Flipper?"
pack: extra
category: "USB"
appid: "bc_scanner"
lastUpdated: false
original: ["https://github.com/polarikus/flipper-zero_bc_scanner_emulator", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/bc_scanner_emulator"]
---
# BarCode ScannerE

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/bc_scanner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Emulira čitač crtičnih kodova za testiranje blagajni. Zašto kupovati skener kad imate Flipper?

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | USB |
| **Putanja na SD kartici** | `/ext/apps/USB/bc_scanner.fap` |
| **Autor** | Igor Danilov |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/bc_scanner) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/polarikus/flipper-zero_bc_scanner_emulator" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite Flipper putem USB-a (emulira COM priključak na `19200` bauda) ili `UART (TX 13 / RX 14)`, zatim otvorite `Apps → USB → BarCode ScannerE`.
- Za rad s datotekama spremite obične tekstualne barkodove (uključujući kontrolne znakove GS1/GS) s nastavkom `.bc` u `/ext/bcscanner`.
- Odaberite `.bc` datoteku i pritisnite `Run` za prijenos dok zaslon ne dosegne `100%`; ponovno pritisnite `Run` za ponovno slanje ili `Back` za izlaz.
- Podržava i prateću Android aplikaciju (`flipper-zero_bc_scanner_emulator-Android-app`) koja kamerom telefona skenira barkodove/QR kodove i prosljeđuje ih putem BLE RPC-a bez `.bc` datoteka.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/polarikus/flipper-zero_bc_scanner_emulator)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/bc_scanner_emulator)
- [Flipper Lab katalog](https://lab.flipper.net/apps/bc_scanner)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
