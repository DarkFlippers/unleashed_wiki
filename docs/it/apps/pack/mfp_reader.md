---
title: "MFP Reader"
description: "Lettore, dumper ed emulatore MIFARE Plus SL3."
pack: extra
category: "NFC"
appid: "mfp_reader"
lastUpdated: false
original: ["https://github.com/Defensor7/flipperzero-mfp-reader", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_mfp_reader"]
---
# MFP Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mfp_reader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Lettore, dumper ed emulatore MIFARE Plus SL3.

![Screenshot di MFP Reader su Flipper Zero](/pack/screens/mfp_reader.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | NFC |
| **Sottocartella** | `MIFARE` |
| **Percorso SD** | `/ext/apps/NFC/MIFARE/mfp_reader.fap` |
| **Autore** | Defensor7 |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/mfp_reader) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/Defensor7/flipperzero-mfp-reader" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → NFC → MIFARE → MFP Reader`, seleziona `Read card` e appoggia una carta MIFARE Plus SL3 sul retro di Flipper per vedere `Card Info` (UID, SAK, ATQA, ATS, BCC).
- Premi `Right` (`Dump`) per avviare un attacco a dizionario usando i dizionari integrati più eventuali `.dic` sulla scheda SD; una griglia live evidenzia i settori con `KeyA` e `KeyB` recuperate.
- Ispeziona i blocchi in `View dump`, salva dump `.mfp` versionati in `/ext/apps_data/mfp_reader` oppure apri `Saved cards` per fare `Emulate` o `Delete`.
- Scegli `Writable` (mantiene le scritture del lettore) o `Read-only (discard)` per l'emulazione SL3 completa; i dump solo per emulazione possono anche essere copiati in `/ext/mfp_emuonly`.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/Defensor7/flipperzero-mfp-reader)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_mfp_reader)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/mfp_reader)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
