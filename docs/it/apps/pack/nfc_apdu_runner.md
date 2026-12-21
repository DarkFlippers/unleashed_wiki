---
title: "NFC APDU Runner"
description: "Esegue comandi APDU a partire da file di script."
pack: extra
category: "NFC"
appid: "nfc_apdu_runner"
lastUpdated: false
original: ["https://github.com/SpenserCai/nfc_apdu_runner", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/nfc_apdu_runner"]
---
# NFC APDU Runner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_apdu_runner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Esegue comandi APDU a partire da file di script.

![Screenshot di NFC APDU Runner su Flipper Zero](/pack/screens/nfc_apdu_runner.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | NFC |
| **Percorso SD** | `/ext/apps/NFC/nfc_apdu_runner.fap` |
| **Autore** | SpenserCai |
| **Versione** | `0.3` |
| **Catalogo ufficiale** | [Pubblicata da UFW](https://lab.flipper.net/apps/nfc_apdu_runner) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/SpenserCai/nfc_apdu_runner" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Salva gli script `.apduscr` in `/ext/apps_data/nfc_apdu_runner` con `Filetype: APDU Script`, `Version: 1`, `CardType: iso14443_4a` (o `iso14443_4b`) e `Data: ["<HEX>", ...]`.
- Apri `Apps → NFC → NFC APDU Runner`, seleziona `Load Script` e appoggia la carta ISO14443-4A/4B target al retro di Flipper per eseguire i comandi.
- Visualizza le risposte APDU live sullo schermo e salva i risultati di esecuzione in file `.apdures` per la decodifica template/TLV sulla piattaforma web companion NARD.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/SpenserCai/nfc_apdu_runner)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/nfc_apdu_runner)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/nfc_apdu_runner)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
