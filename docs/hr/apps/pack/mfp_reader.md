---
title: "MFP Reader"
description: "Čitač, dumper i emulator kartica MIFARE Plus SL3."
pack: extra
category: "NFC"
appid: "mfp_reader"
lastUpdated: false
original: ["https://github.com/Defensor7/flipperzero-mfp-reader", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_mfp_reader"]
---
# MFP Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mfp_reader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Čitač, dumper i emulator kartica MIFARE Plus SL3.

![Snimka zaslona aplikacije MFP Reader na Flipper Zero](/pack/screens/mfp_reader.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | NFC |
| **Podmapa** | `MIFARE` |
| **Putanja na SD kartici** | `/ext/apps/NFC/MIFARE/mfp_reader.fap` |
| **Autor** | Defensor7 |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/mfp_reader) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/Defensor7/flipperzero-mfp-reader" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → NFC → MIFARE → MFP Reader`, odaberite `Read card` i prislonite MIFARE Plus SL3 karticu na stražnju stranu Flippera za prikaz `Card Info` (UID, SAK, ATQA, ATS, BCC).
- Pritisnite `Right` (`Dump`) za pokretanje rječničkog napada pomoću ugrađenih zadanih vrijednosti i dodatnih `.dic` datoteka na SD kartici; mreža uživo označava sektore s pronađenim `KeyA` i `KeyB`.
- Pregledajte blokove u `View dump`, spremite verzionirane `.mfp` kopije u `/ext/apps_data/mfp_reader` ili otvorite `Saved cards` za `Emulate` ili `Delete`.
- Odaberite `Writable` (sprema zapise čitača) ili `Read-only (discard)` za potpunu SL3 emulaciju; kopije namijenjene samo emulaciji mogu se smjestiti i u `/ext/mfp_emuonly`.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/Defensor7/flipperzero-mfp-reader)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_mfp_reader)
- [Flipper Lab katalog](https://lab.flipper.net/apps/mfp_reader)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
