---
title: "POCSAG Pager"
description: "Riceve e trasmette messaggi POCSAG 512/1200/2400 sulle frequenze supportate da CC1101."
pack: base
category: "Sub-GHz"
appid: "pocsag_pager"
lastUpdated: false
original: ["https://github.com/xMasterX/flipper-pager", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/pocsag_pager"]
---
# POCSAG Pager

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pocsag_pager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Riceve e trasmette messaggi POCSAG 512/1200/2400 sulle frequenze supportate da CC1101.

![Screenshot di POCSAG Pager su Flipper Zero](/pack/screens/pocsag_pager.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | Sub-GHz |
| **Percorso SD** | `/ext/apps/Sub-GHz/pocsag_pager.fap` |
| **Autore** | @xMasterX & @Shmuma |
| **Versione** | `2.0` |
| **Catalogo ufficiale** | [Pubblicata da UFW](https://lab.flipper.net/apps/pocsag_pager) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/xMasterX/flipper-pager" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Sub-GHz → POCSAG Pager` per decodificare POCSAG `512`/`1200`/`2400` baud (2FSK, deviazione 9.5 kHz; predefinito DAPNET `439.9875 MHz`) o regolare `Frequency` e `Hopping` (CC1101 interno o esterno).
- Per trasmettere imposta `Freq (OK:edit)`, `RIC`, `Speed (baud)`, `Type`, `Polarity` e `Text`, poi seleziona `>> Send Message <<`.
- Salva o richiama preset `.txt` in `/ext/apps_data/pocsag_pager/presets` tramite `Presets (SD)` e `[+] Save Current`.
- Aggiungi frequenze RX personalizzate creando `/ext/pocsag/settings.txt` con righe non commentate a 9 cifre come `Frequency: 433000000` (aggiunte in coda al selettore frequenze).

## Note del pacchetto

Decoder migliorato di htotoo.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/xMasterX/flipper-pager)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/pocsag_pager)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/pocsag_pager)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
