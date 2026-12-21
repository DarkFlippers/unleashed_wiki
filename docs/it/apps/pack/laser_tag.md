---
title: "Laser Tag"
description: "Gioco Laser Tag per Flipper Zero."
pack: extra
category: "Games"
appid: "laser_tag"
lastUpdated: false
original: ["https://github.com/RocketGod-Git/Flipper-Zero-Laser-Tag", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/laser_tag_game"]
---
# Laser Tag

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/laser_tag.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">Giochi / Arcade</span>
</div>

Gioco Laser Tag per Flipper Zero.

![Screenshot di Laser Tag su Flipper Zero](/pack/screens/laser_tag.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Giochi |
| **Sottocartella** | `Arcade` |
| **Percorso SD** | `/ext/apps/Games/Arcade/laser_tag.fap` |
| **Autore** | @RocketGod-git & @jamisonderek |
| **Versione** | `2.3` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/laser_tag) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/RocketGod-Git/Flipper-Zero-Laser-Tag" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Games → Arcade → Laser Tag` sui Flipper partecipanti e premi `Left`/`Right` per scegliere la squadra Rossa o Blu.
- Punta il ricetrasmettitore IR verso gli avversari e premi `OK` per sparare, premi `Down` per ricaricare a munizioni finite e `Back` per uscire.
- Collega a caldo un blaster IR GPIO esterno (es. Rabbit Labs Masta-Blasta su `5V` pin 1 / `A7` pin 2) in qualsiasi momento della partita per cambiare arma.
- Scansiona i power-up munizioni RFID `T5577`/`EM4100`: `13 37 00 FD 0A` (universale), `13 37 A1 FD 0A` (Rossa) o `13 37 B2 FD 0A` (Blu) — modifica l'ultimo byte per cambiare la quantità di ricarica.

## Note del pacchetto

Funziona via IR.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/RocketGod-Git/Flipper-Zero-Laser-Tag)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/laser_tag_game)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/laser_tag)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
