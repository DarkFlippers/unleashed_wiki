---
title: "Pinball0"
description: "Flipper da tavolo giocabile con palette, bumper e tracciamento dei punteggi migliori."
pack: extra
category: "Games"
appid: "pinball0"
lastUpdated: false
original: ["https://github.com/rdefeo/pinball0", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pinball0"]
---
# Pinball0

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pinball0.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">Giochi / Arcade</span>
</div>

Flipper da tavolo giocabile con palette, bumper e tracciamento dei punteggi migliori.

![Screenshot di Pinball0 su Flipper Zero](/pack/screens/pinball0.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Giochi |
| **Sottocartella** | `Arcade` |
| **Percorso SD** | `/ext/apps/Games/Arcade/pinball0.fap` |
| **Autore** | Roberto De Feo |
| **Versione** | `0.5.2` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/pinball0) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/rdefeo/pinball0" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Games → Arcade → Pinball0` e scegli un tavolo (i tavoli predefiniti e JSON personalizzati risiedono in `/apps_assets/pinball0/tables`).
- Controlli: `OK` lancia la pallina, `Left`/`Right` azionano le alette, `Back` torna al menu o esce e `Up` dà uno scossone al tavolo (max 1/sec; il 3° scossone fa tilt e perde la pallina quando `tilt_detect` è attivo).
- Seleziona `SETTINGS` (ultima voce nella lista tavoli) per attivare/disattivare audio, LED, vibrazione e modalità Debug (`Up`/`Down` naviga, `OK` alterna; salvato in `/data/.pinball0.conf`).
- Il menu si chiude automaticamente dopo ~2 minuti di inattività per risparmiare batteria.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/rdefeo/pinball0)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pinball0)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/pinball0)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
