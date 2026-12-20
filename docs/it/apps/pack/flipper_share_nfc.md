---
title: "Flipper Share NFC"
description: "Trasferimento diretto di file tra Flipper Zero via NFC."
pack: base
category: "NFC"
appid: "flipper_share_nfc"
lastUpdated: false
original: ["https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_nfc", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share_nfc"]
---
# Flipper Share NFC

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_share_nfc.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Trasferimento diretto di file tra Flipper Zero via NFC.

![Screenshot di Flipper Share NFC su Flipper Zero](/pack/screens/flipper_share_nfc.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | NFC |
| **Percorso SD** | `/ext/apps/NFC/flipper_share_nfc.fap` |
| **Autore** | @lomalkin |
| **Versione** | `1.5` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/flipper_share_nfc) |

## Come usarla

- Sul Flipper ricevente, apri `Apps → NFC → Flipper Share NFC` e seleziona `Receive via NFC`.
- Sul Flipper mittente, seleziona `Send via NFC`, scegli un file e premi `OK`.
- Tieni unite le antenne NFC di entrambi i Flipper (bordo superiore/posteriore) fino al termine della verifica MD5; i file vengono salvati in `/ext/inbox/`.

## Come ottenerla

Preinstallata nella build predefinita di Unleashed e nella build e. Per installarla separatamente, scarica il pacchetto Base dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_nfc)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share_nfc)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/flipper_share_nfc)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
