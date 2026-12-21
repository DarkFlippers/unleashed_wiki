---
title: "Flame RNG"
description: "Generatore di numeri casuali (RNG) basato su fiamme e altre sorgenti IR."
pack: extra
category: "Infrared"
appid: "flame_rng"
lastUpdated: false
original: ["https://github.com/OrionW06/Flame-RNG", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flame_rng"]
---
# Flame RNG

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flame_rng.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">Infrarossi</span>
</div>

Generatore di numeri casuali (RNG) basato su fiamme e altre sorgenti IR.

![Screenshot di Flame RNG su Flipper Zero](/pack/screens/flame_rng.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Infrarossi |
| **Percorso SD** | `/ext/apps/Infrared/flame_rng.fap` |
| **Autore** | OrionW06 |
| **Versione** | `0.3` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/flame_rng) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/OrionW06/Flame-RNG" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Infrared → Flame RNG` e punta il ricevitore IR di Flipper verso una fiamma (come un accendino) o un'altra sorgente IR variabile.
- Campiona le fluttuazioni IR con i controlli su schermo per generare valori casuali salvati in `/ext/random_gen`.
- Solo strumento dimostrativo: l'entropia IR raccolta da una fiamma è troppo limitata per scopi crittografici o di sicurezza.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/OrionW06/Flame-RNG)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flame_rng)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/flame_rng)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
