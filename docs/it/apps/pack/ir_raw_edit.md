---
title: "IR RAW Edit"
description: "Apre un segnale infrarossi .ir, mostra la forma d'onda, consente di scegliere inizio/fine con le frecce e salvare solo la parte ritagliata come segnale RAW."
pack: extra
category: "Infrared"
appid: "ir_raw_edit"
lastUpdated: false
original: ["https://github.com/Lechnio/IR-RAW-Edit", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ir_raw_edit"]
---
# IR RAW Edit

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ir_raw_edit.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">Infrarossi</span>
</div>

Apre un segnale infrarossi .ir, mostra la forma d'onda, consente di scegliere inizio/fine con le frecce e salvare solo la parte ritagliata come segnale RAW.

![Screenshot di IR RAW Edit su Flipper Zero](/pack/screens/ir_raw_edit.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Infrarossi |
| **Percorso SD** | `/ext/apps/Infrared/ir_raw_edit.fap` |
| **Autore** | Lechnio |
| **Versione** | `1.0` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/ir_raw_edit) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/Lechnio/IR-RAW-Edit" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Infrared → IR RAW Edit` e scegli `Select .ir file` da `/ext/infrared` oppure `Merge .ir signals` (solo analisi/modifica, non trasmette mai IR).
- Individua automaticamente il frame pulito più lungo con i marcatori `A`/`B`, passando dalla vista inviluppo (densità di fronti) all'onda quadra reale quando lo zoom supera ~`40 ms`, con una barra panoramica in alto.
- Tieni premuto `OK` per il menu azioni: `Save` del tratto A..B come nuovo `.ir`, `Decode` dei frame con i decoder del firmware, taglio di segmenti centrali o annulla.
- Configura `Normalize jitter`, `Merge gap` e `Repeat` in `Config`, oppure unisci pulsanti di più file `.ir` in un unico segnale RAW riproducibile.

## Note del pacchetto

Ritaglia, taglia, annulla e unisce segnali .ir salvati, normalizza il jitter, decodifica la selezione e la salva come RAW o decodificata.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/Lechnio/IR-RAW-Edit)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ir_raw_edit)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/ir_raw_edit)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
