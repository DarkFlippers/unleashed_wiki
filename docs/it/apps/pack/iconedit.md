---
title: "IconEdit"
description: "Disegna e modifica icone pixel art a 1 bit direttamente su Flipper Zero e le salva sulla scheda SD."
pack: extra
category: "Tools"
appid: "iconedit"
lastUpdated: false
original: ["https://github.com/rdefeo/iconedit", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iconedit"]
---
# IconEdit

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/iconedit.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">Strumenti / Editors</span>
</div>

Disegna e modifica icone pixel art a 1 bit direttamente su Flipper Zero e le salva sulla scheda SD.

![Screenshot di IconEdit su Flipper Zero](/pack/screens/iconedit.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Strumenti |
| **Sottocartella** | `Editors` |
| **Percorso SD** | `/ext/apps/Tools/Editors/iconedit.fap` |
| **Autore** | Roberto De Feo |
| **Versione** | `0.7.1` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/iconedit) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/rdefeo/iconedit" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Tools → Editors → IconEdit` per creare o modificare icone 1-bit statiche e animate fino a `128×64` (tela scorrevole oltre 32 px) con pixel, linee, cerchi e rettangoli.
- Gestisci i fotogrammi dell'animazione (inserisci, duplica, elimina, frame rate) e controlla l'anteprima con play/pausa, zoom e avanzamento fotogramma per fotogramma.
- Apri file `.png` o `.bmx` e salva come `.png`, `.c` multi-frame, `.bmx` o `.xbm` in `/ext/apps_data/iconedit/` (le animazioni esportano file `.png`/`.xbm` numerati in una sottocartella).
- Invia l'output `.c` dell'icona direttamente al PC via USB (oppure ricevi file binari `.png`/`.bmx` con lo script Python del repo) senza rimuovere la scheda SD.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/rdefeo/iconedit)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iconedit)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/iconedit)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
