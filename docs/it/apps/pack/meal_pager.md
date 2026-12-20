---
title: "Restaurant Pager Trigger"
description: "Attiva i cerca-persone da ristorante in modalità brute-force, utile per verificare se i dispositivi sono ancora funzionanti."
pack: extra
category: "Sub-GHz"
appid: "meal_pager"
lastUpdated: false
original: ["https://github.com/leedave/flipper-zero-meal-pager", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/meal_pager"]
---
# Restaurant Pager Trigger

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/meal_pager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Attiva i cerca-persone da ristorante in modalità brute-force, utile per verificare se i dispositivi sono ancora funzionanti.

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Sub-GHz |
| **Percorso SD** | `/ext/apps/Sub-GHz/meal_pager.fap` |
| **Autore** | leedave |
| **Versione** | `1.3` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

- Apri `Apps → Sub-GHz → Restaurant Pager Trigger` e configura `Pager Type:`, `Signal Repeat`, `Set First/Last Station` e `Set First/Last Pager` in `Settings`.
- Scegli `Send Data` per trasmettere trigger di test nell'intervallo scelto (`5V GPIO (pin 1)` è supportato per schede RF esterne).
- I dati dell'app e i file `.sub` vengono salvati in `/ext/apps_data/meal_pager` e `/ext/subghz`.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/leedave/flipper-zero-meal-pager)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/meal_pager)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
