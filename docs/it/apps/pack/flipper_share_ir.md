---
title: "Flipper Share IR"
description: "Trasferimento diretto di file tra Flipper Zero via infrarossi (IR)."
pack: base
category: "Infrared"
appid: "flipper_share_ir"
lastUpdated: false
original: ["https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_ir", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share_ir"]
---
# Flipper Share IR

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_share_ir.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">Infrarossi</span>
</div>

Trasferimento diretto di file tra Flipper Zero via infrarossi (IR).

![Screenshot di Flipper Share IR su Flipper Zero](/pack/screens/flipper_share_ir.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | Infrarossi |
| **Percorso SD** | `/ext/apps/Infrared/flipper_share_ir.fap` |
| **Autore** | @lomalkin |
| **Versione** | `1.5` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/flipper_share_ir) |

## Come usarla

- Sul Flipper ricevente, apri `Apps → Infrared → Flipper Share IR` e scegli `Receive via IR`.
- Sul Flipper mittente, scegli `Send via IR`, seleziona un file e premi `OK`.
- Mantieni le finestre IR sul bordo superiore puntate l'una verso l'altra fino al termine della verifica MD5; i file ricevuti vengono salvati in `/ext/inbox/`.

## Come ottenerla

Preinstallata nella build predefinita di Unleashed e nella build e. Per installarla separatamente, scarica il pacchetto Base dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_ir)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share_ir)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/flipper_share_ir)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
