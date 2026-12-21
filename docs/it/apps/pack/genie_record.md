---
title: "Genie Door Recorder"
description: "Estrae i codici da un telecomando per garage Genie in un file .GNE e riproduce file .GNE verso un apriporta Genie."
pack: extra
category: "Sub-GHz"
appid: "genie_record"
lastUpdated: false
original: ["https://github.com/jamisonderek/flipper-zero-tutorials", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/genie-recorder"]
---
# Genie Door Recorder

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/genie_record.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Estrae i codici da un telecomando per garage Genie in un file .GNE e riproduce file .GNE verso un apriporta Genie.

![Screenshot di Genie Door Recorder su Flipper Zero](/pack/screens/genie_record.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Sub-GHz |
| **Percorso SD** | `/ext/apps/Sub-GHz/genie_record.fap` |
| **Autore** | jamisonderek |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/genie_record) |

## Come usarla

- Apri `Apps → Sub-GHz → Genie Door Recorder` e imposta `Frequency` e `Genie File` in `Config`.
- Seleziona `Learn` per estrarre i codici di un telecomando garage Genie in un file `.GNE`, poi scegli `Send` per ritrasmetterli all'apriporta.
- I file si salvano in `/ext/apps_data` (`.txt` / `.GNE`), con GPIO `A7 (pin 2)` supportato per I/O di segnale.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/jamisonderek/flipper-zero-tutorials)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/genie-recorder)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/genie_record)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
