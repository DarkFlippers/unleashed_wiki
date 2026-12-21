---
title: "ProtoPirate"
description: "Decodifica segnali Sub-GHz dei telecomandi auto."
pack: base
category: "Sub-GHz"
appid: "proto_pirate"
lastUpdated: false
original: ["https://github.com/RocketGod-git/ProtoPirate", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/protopirate"]
---
# ProtoPirate

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/proto_pirate.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Decodifica segnali Sub-GHz dei telecomandi auto.

![Screenshot di ProtoPirate su Flipper Zero](/pack/screens/proto_pirate.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | Sub-GHz |
| **Percorso SD** | `/ext/apps/Sub-GHz/proto_pirate.fap` |
| **Autore** | RocketGod |
| **Versione** | `4.1` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/RocketGod-git/ProtoPirate" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Sub-GHz → ProtoPirate` e scegli un preset ricevitore AM o FM adatto al telecomando auto target (supporta Chrysler, Fiat, Ford, Honda, Kia, Mazda, PSA, Renault, Subaru, Suzuki, VW e altri).
- Premi il pulsante del telecomando vicino a Flipper (CC1101 interno o esterno) per decodificare e analizzare i frame rolling-code su 315 / 433.92 / 434.25 MHz.
- La trasmissione è disattivata di default per evitare di desincronizzare accidentalmente il telecomando; le catture salvate si trovano in `/ext/apps_data/proto_pirate/saved`.

## Note del pacchetto

Toolkit di analisi per telecomandi auto in grado di decodificare e decifrare le chiavi (senza emulazione).

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/RocketGod-git/ProtoPirate)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/protopirate)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
