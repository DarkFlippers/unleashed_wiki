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

![Screenshot di Restaurant Pager Trigger su Flipper Zero](/pack/screens/meal_pager.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Sub-GHz |
| **Percorso SD** | `/ext/apps/Sub-GHz/meal_pager.fap` |
| **Autore** | leedave |
| **Versione** | `1.3` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/leedave/flipper-zero-meal-pager" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Sub-GHz → Restaurant Pager Trigger`; in `Settings` imposta `Pager Type:`, `Signal Repeat` (`1`–`10`; `0` non invia nulla), `First/Last Station` (consigliato ≤10) e `First/Last Pager` (tipicamente `0`–`31`).
- Scegli `Send Data` per trasmettere gli impulsi nell'intervallo scelto (`5V` GPIO pin 1 supportato per moduli RF esterni); LED giallo lampeggiante = generazione codici, LED viola lampeggiante = trasmissione.
- Mantieni ristretti gli intervalli stazione/cercapersone per non esaurire la RAM con i segnali generati; dati app e file `.sub` vengono salvati in `/ext/apps_data/meal_pager` e `/ext/subghz`.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/leedave/flipper-zero-meal-pager)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/meal_pager)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
