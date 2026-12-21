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

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_ir" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Sul Flipper ricevente apri `Apps → Infrared → Flipper Share IR` e scegli `Receive via IR`; sul mittente scegli `Send via IR`, seleziona un file e premi `OK`.
- Mantieni allineate le due finestre IR sul bordo superiore; il trasferimento è half-duplex a ~130 B/s fino a ~30 m in linea d'aria senza interferenze IR ambientali.
- Usa un protocollo riprendibile con temporizzazioni pensate per non attivare TV o condizionatori; i file verificati via MD5 vengono salvati in `/ext/inbox/`.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_ir)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share_ir)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/flipper_share_ir)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
