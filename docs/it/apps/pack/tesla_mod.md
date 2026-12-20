---
title: "Tesla Mod"
description: "Toolkit bus CAN per Tesla: bypass del blocco regionale FSD, rimozione avvisi (nag killer), dashboard BMS e altro. Richiede modulo CAN Add-On."
pack: extra
category: "GPIO"
appid: "tesla_mod"
lastUpdated: false
original: ["https://github.com/hypery11/flipper-tesla-fsd", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_tesla_mod"]
---
# Tesla Mod

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tesla_mod.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Toolkit bus CAN per Tesla: bypass del blocco regionale FSD, rimozione avvisi (nag killer), dashboard BMS e altro. Richiede modulo CAN Add-On.

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Percorso SD** | `/ext/apps/GPIO/tesla_mod.fap` |
| **Autore** | hypery11 |
| **Versione** | `2.16.1` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

- Collega una scheda CAN Add-On ai GPIO di Flipper (`A4`, `A6`, `A7`, `B3`) e connettiti al bus CAN del veicolo.
- Apri `Apps → GPIO → Tesla Mod`, scegli `HW3` o `HW4 (FSD V14)` e usa la dashboard BMS o i comandi del veicolo (`Hazard Lights`, `Auto Wipers Off`, ecc.).
- Le catture (`.bin`, `.json`) vengono salvate in `/ext/apps_data/tesla_mod/captures`.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/hypery11/flipper-tesla-fsd)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_tesla_mod)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
