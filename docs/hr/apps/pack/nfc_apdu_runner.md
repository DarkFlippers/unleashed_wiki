---
title: "NFC APDU Runner"
description: "Izvršava APDU naredbe iz skriptnih datoteka."
pack: extra
category: "NFC"
appid: "nfc_apdu_runner"
lastUpdated: false
original: ["https://github.com/SpenserCai/nfc_apdu_runner", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/nfc_apdu_runner"]
---
# NFC APDU Runner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_apdu_runner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Izvršava APDU naredbe iz skriptnih datoteka.

![Snimka zaslona aplikacije NFC APDU Runner na Flipper Zero](/pack/screens/nfc_apdu_runner.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | NFC |
| **Putanja na SD kartici** | `/ext/apps/NFC/nfc_apdu_runner.fap` |
| **Autor** | SpenserCai |
| **Verzija** | `0.3` |
| **Službeni katalog** | [Objavio UFW](https://lab.flipper.net/apps/nfc_apdu_runner) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/SpenserCai/nfc_apdu_runner" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spremite `.apduscr` skriptne datoteke u `/ext/apps_data/nfc_apdu_runner` sa zaglavljem `Filetype: APDU Script`, `Version: 1`, `CardType: iso14443_4a` (ili `iso14443_4b`) i `Data: ["<HEX>", ...]`.
- Otvorite `Apps → NFC → NFC APDU Runner`, odaberite `Load Script` i prislonite ciljnu ISO14443-4A/4B karticu na stražnju stranu Flippera za izvršavanje naredbi.
- Pregledajte APDU odgovore uživo na zaslonu i spremite rezultate izvršavanja u `.apdures` datoteke za dekodiranje predložaka/TLV-a u pratećoj web platformi za analizu NARD.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/SpenserCai/nfc_apdu_runner)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/nfc_apdu_runner)
- [Flipper Lab katalog](https://lab.flipper.net/apps/nfc_apdu_runner)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
