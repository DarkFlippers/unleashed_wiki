---
title: "Barcode App"
description: "Omogućuje prikaz različitih crtičnih kodova na zaslonu Flippera."
pack: base
category: "Tools"
appid: "barcode_app"
lastUpdated: false
original: ["https://github.com/Kingal1337/flipper-barcode-generator", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/barcode_gen"]
---
# Barcode App

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/barcode_app.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">Alati</span>
</div>

Omogućuje prikaz različitih crtičnih kodova na zaslonu Flippera.

![Snimka zaslona aplikacije Barcode App na Flipper Zero](/pack/screens/barcode_app.png)

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | Alati |
| **Putanja na SD kartici** | `/ext/apps/Tools/barcode_app.fap` |
| **Autor** | @Kingal1337, AzureSky |
| **Verzija** | `2.1` |
| **Službeni katalog** | [Objavio UFW](https://lab.flipper.net/apps/barcode_app) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/Kingal1337/flipper-barcode-generator" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → Tools → Barcode App` i odaberite `Create Barcode` (`Left`/`Right` bira format), `Load Barcode` ili `Edit Barcode` (pomaknite se na dno obrasca za uređivanje radi brisanja).
- Podržava `UPC-A` (11/12 znamenki), `EAN-8` (7/8), `EAN-13` (12/13), `Code 39`, `Codabar`, `Code 128` (Set B), `Code 128C` i `QR Code` verzije 1 (do 41 znamenke, 25 alfanumeričkih ili 17 ASCII znakova).
- Tipkovnice za unos ograničavaju tipke na valjane znakove formata; UPC/EAN automatski izračunavaju kontrolne znamenke pri kraćem unosu, Code 128C automatski nadopunjuje neparan broj znamenki, a razmaci i crtice se zanemaruju.
- Spremljeni `.txt` unosi nalaze se u `/ext/apps_data/barcodes`; provjerite `Error Codes Info` ako provjera valjanosti ne uspije.

## Detaljan vodič

- [Pročitajte potpuni wiki vodič za ovu aplikaciju](/hr/apps/barcode)

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/Kingal1337/flipper-barcode-generator)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/barcode_gen)
- [Flipper Lab katalog](https://lab.flipper.net/apps/barcode_app)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
