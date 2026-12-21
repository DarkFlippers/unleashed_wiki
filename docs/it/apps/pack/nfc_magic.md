---
title: "NFC Magic"
description: "Applicazione per scrivere su tag NFC con settore 0 modificabile."
pack: base
category: "NFC"
appid: "nfc_magic"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nfc_magic"]
---
# NFC Magic

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_magic.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Applicazione per scrivere su tag NFC con settore 0 modificabile.

![Screenshot di NFC Magic su Flipper Zero](/pack/screens/nfc_magic.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | NFC |
| **Sottocartella** | `MIFARE` |
| **Percorso SD** | `/ext/apps/NFC/MIFARE/nfc_magic.fap` |
| **Versione** | `2.4` |
| **Catalogo ufficiale** | [Ufficiale (OFW)](https://lab.flipper.net/apps/nfc_magic) |

## Come usarla

- Apri `Apps → NFC → MIFARE → NFC Magic` e avvicina un tag magic (settore 0 scrivibile) a Flipper per identificarlo.
- Usa `Write` (con un file `.nfc`), `Write UID`, `Dump` o `Wipe` per programmare o cancellare il tag.
- Esegui le opzioni specifiche del chip come `Auth With Password`, `Change password`, `Set Shadow Mode` e i toggle di Direct Write Mode secondo necessità.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nfc_magic)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/nfc_magic)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
