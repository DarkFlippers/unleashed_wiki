---
title: "NFC Canary"
description: "Pasivni detektor NFC očitavanja (skimminga): oglašava alarm kada čitač pokuša očitati uređaj."
pack: extra
category: "NFC"
appid: "nfc_canary"
lastUpdated: false
original: ["https://github.com/antitree/nfc_canary", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_canary"]
---
# NFC Canary

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_canary.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Pasivni detektor NFC očitavanja (skimminga): oglašava alarm kada čitač pokuša očitati uređaj.

![Snimka zaslona aplikacije NFC Canary na Flipper Zero](/pack/screens/nfc_canary.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | NFC |
| **Putanja na SD kartici** | `/ext/apps/NFC/nfc_canary.fap` |
| **Autor** | antitree |
| **Verzija** | `0.2` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/antitree/nfc_canary" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → NFC → NFC Canary` za pasivno praćenje aktivnih 13.56 MHz NFC čitača (nikada ne odašilje; pasivne kartice/oznake neće ga aktivirati).
- Pri pokretanju pritisnite `OK` → `OK` za probu upozorenja, zatim pritisnite `Back` za aktivaciju i držite Flipper u džepu ili torbi.
- Testirajte detekciju tako da otključan telefon s uključenim NFC-om prislonite na stražnju stranu Flippera.
- Otkriveni događaji čitača automatski se zapisuju u `/ext/apps_data/nfc_canary/events.csv`.

## Napomene paketa

Pasivni detektor NFC očitavanja — oglašava alarm kada čitač pokuša očitati uređaj.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/antitree/nfc_canary)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_canary)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
