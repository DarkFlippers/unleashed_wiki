---
title: "Cross Remote"
description: "Invia più comandi con un solo clic."
pack: extra
category: "Infrared"
appid: "xremote"
lastUpdated: false
original: ["https://github.com/leedave/flipper-zero-cross-remote", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cross_remote"]
---
# Cross Remote

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/xremote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">Infrarossi</span>
</div>

Invia più comandi con un solo clic.

![Screenshot di Cross Remote su Flipper Zero](/pack/screens/xremote.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Infrarossi |
| **Percorso SD** | `/ext/apps/Infrared/xremote.fap` |
| **Autore** | Leedave |
| **Versione** | `3.5` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/leedave/flipper-zero-cross-remote" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Infrared → Cross Remote`, scegli `New Command Chain` e concatena passi `Infrared` (`.ir` da `/ext/infrared`), `SubGhz` (`.sub`) e `Pause`.
- Esegui o gestisci le catene salvate in `/ext/apps_data/xremote` tramite `Run Saved Command` o `Edit / Delete Command`.
- Configura `IR time ms`, `SubG. time ms` (solo segnali codificati; i RAW vengono riprodotti per intero), `Loop transmit`, `LED FX` ed `External IR & 5V on GPIO` (`pin 1`) nelle impostazioni.
- Attenzione: spostare, rinominare o eliminare i file `.sub` referenziati interrompe i passi Sub-GHz nelle catene di comandi esistenti.

## Note del pacchetto

Telecomando macro a un clic: invia più comandi IR/Sub-GHz.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/leedave/flipper-zero-cross-remote)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cross_remote)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
