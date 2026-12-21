---
title: "MIFARE Classic Editor"
description: "Applicazione per visualizzare e modificare file .nfc MIFARE Classic."
pack: base
category: "NFC"
appid: "mfc_editor"
lastUpdated: false
original: ["https://github.com/TollyH/flipper-apps/tree/main/mfc-editor", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/mfc_editor"]
---
# MIFARE Classic Editor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mfc_editor.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Applicazione per visualizzare e modificare file .nfc MIFARE Classic.

![Screenshot di MIFARE Classic Editor su Flipper Zero](/pack/screens/mfc_editor.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | NFC |
| **Sottocartella** | `MIFARE` |
| **Percorso SD** | `/ext/apps/NFC/MIFARE/mfc_editor.fap` |
| **Autore** | TollyH |
| **Versione** | `1.0` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/mfc_editor) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/TollyH/flipper-apps/tree/main/mfc-editor" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → NFC → MIFARE → MIFARE Classic Editor` e carica un dump `.nfc` MIFARE Classic Mini (0.3K), 1K o 4K salvato (UID da 4 o 7 byte).
- Naviga i dati per settore e blocco per modificare blocchi grezzi o campi dedicati (`UID`, `BCC`, `Manufacturer Bytes`, `Key A`, `Key B`, `Access Bits`, `User Byte`).
- Sulle carte con UID a 4 byte usa il controllo `BCC` integrato per rilevare e correggere byte BCC non validi; se esiste un file shadow `.shd` di emulazione, scegli se modificare il file `.nfc` o `.shd`.
- I valori tra parentesi degli access bit mostrano i bit di controllo attesi e si correggono automaticamente in modifica; bit di controllo errati bloccano un intero settore sulle carte reali e una `Key B` leggibile non può autenticare.

## Note del pacchetto

modifica i dump direttamente su Flipper.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/TollyH/flipper-apps/tree/main/mfc-editor)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/mfc_editor)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/mfc_editor)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
