---
title: "Flipper Share"
description: "Trasferimento diretto di file tra Flipper Zero via Sub-GHz."
pack: base
category: "Sub-GHz"
appid: "flipper_share"
lastUpdated: false
original: ["https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share"]
---
# Flipper Share

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_share.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Trasferimento diretto di file tra Flipper Zero via Sub-GHz.

![Screenshot di Flipper Share su Flipper Zero](/pack/screens/flipper_share.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | Sub-GHz |
| **Percorso SD** | `/ext/apps/Sub-GHz/flipper_share.fap` |
| **Autore** | @lomalkin |
| **Versione** | `1.5` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/flipper_share) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Sul Flipper ricevente apri `Apps → Sub-GHz → Flipper Share` e seleziona `Receive`; sul mittente seleziona `Send`, scegli un file e premi `OK`.
- Trasferisce qualsiasi file senza hardware esterno tramite il CC1101 interno a ~700 B/s con protocollo riprendibile e controllo d'integrità; supporta il broadcast verso più ricevitori simultanei.
- Attendi il completamento della verifica MD5; i file ricevuti vengono salvati in `/ext/inbox/`.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/flipper_share)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
