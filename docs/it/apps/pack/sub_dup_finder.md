---
title: "Sub Duplicate Finder"
description: "Identifica ed elimina i file .sub duplicati nella memoria."
pack: extra
category: "Sub-GHz"
appid: "sub_dup_finder"
lastUpdated: false
original: ["https://github.com/Endika/flipper-sub-dup", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_sub_dup"]
---
# Sub Duplicate Finder

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/sub_dup_finder.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Files</span>
</div>

Identifica ed elimina i file .sub duplicati nella memoria.

![Screenshot di Sub Duplicate Finder su Flipper Zero](/pack/screens/sub_dup_finder.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Sub-GHz |
| **Sottocartella** | `Files` |
| **Percorso SD** | `/ext/apps/Sub-GHz/Files/sub_dup_finder.fap` |
| **Autore** | Endika |
| **Versione** | `1.3.1` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/sub_dup_finder) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/Endika/flipper-sub-dup" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Sub-GHz → Files → Sub Duplicate Finder`, scegli `Folder:` (`..` sale di livello) e seleziona `[Use this folder]` (salvata tra gli avvii, predefinita `/ext/subghz`).
- Avvia `Find Duplicates` per scansionare i file `*.sub` a un solo livello nella cartella scelta (le sottocartelle non vengono scansionate; max 128 file per scansione).
- I candidati vengono confrontati per CRC32 e dimensione, poi verificati byte per byte prima che `Delete` rimuova il file `.sub` selezionato dalla scheda SD.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/Endika/flipper-sub-dup)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_sub_dup)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/sub_dup_finder)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
