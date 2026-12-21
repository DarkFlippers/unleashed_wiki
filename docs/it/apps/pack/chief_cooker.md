---
title: "Chief Cooker"
description: "Utilità Sub-GHz per interagire con dispositivi RF wireless compatibili da cucina / sous-vide."
pack: extra
category: "Sub-GHz"
appid: "chief_cooker"
lastUpdated: false
original: ["https://github.com/denr01/FZ-ChiefCooker", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/chief_cooker"]
---
# Chief Cooker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/chief_cooker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Utilità Sub-GHz per interagire con dispositivi RF wireless compatibili da cucina / sous-vide.

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Sub-GHz |
| **Percorso SD** | `/ext/apps/Sub-GHz/chief_cooker.fap` |
| **Autore** | Denr01 |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/denr01/FZ-ChiefCooker" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Sub-GHz → Chief Cooker` per ricevere, decodificare, modificare e trasmettere segnali di cercapersone da ristorante (es. Retekess T111, iBells ZJ-68).
- I segnali catturati decodificano numero di stazione, numero del cercapersone e azione (`Ring`/`Mute`/ecc.); cambia codifica in tempo reale se il rilevamento automatico fallisce.
- Modifica il numero del cercapersone o l'azione per reinviare a un singolo dispositivo o far suonare tutti insieme, e salva le stazioni con nome in categorie di food court.
- Stazioni e impostazioni risiedono in `/ext/apps_data/chief_cooker/stations` e `config.fff`; supporta un modulo `CC1101` esterno (`5V GPIO` pin 1) per una portata maggiore.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/denr01/FZ-ChiefCooker)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/chief_cooker)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
