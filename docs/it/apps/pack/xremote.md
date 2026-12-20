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

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Infrarossi |
| **Percorso SD** | `/ext/apps/Infrared/xremote.fap` |
| **Autore** | Leedave |
| **Versione** | `3.5` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

- Apri `Apps → Infrared → Cross Remote` e seleziona `New Command Chain` per creare una macro multi-passo.
- Aggiungi passaggi `Infrared` (`.ir` da `/ext/infrared`), `SubGhz` (`.sub`) e `Pause`, regola `Set Timing` e fai `Save`.
- Usa `Run Saved Command` o `Edit / Delete Command` per rieseguire o gestire le macro in `/ext/apps_data/xremote`.
- Supporta l'alimentazione 5V GPIO (`pin 1`) quando trasmetti con moduli IR o Sub-GHz esterni.

## Note del pacchetto

Telecomando macro a un clic: invia più comandi IR/Sub-GHz.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/leedave/flipper-zero-cross-remote)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cross_remote)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
