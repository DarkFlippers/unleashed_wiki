---
title: "Sub-GHz Bruteforcer"
description: "Sub-GHz BruteForcer del firmware Unleashed."
pack: base
category: "Sub-GHz"
appid: "subghz_bruteforcer"
lastUpdated: false
original: ["https://github.com/derskythe/flipperzero-subbrute", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subbrute"]
---
# Sub-GHz Bruteforcer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_bruteforcer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Sub-GHz BruteForcer del firmware Unleashed.

![Screenshot di Sub-GHz Bruteforcer su Flipper Zero](/pack/screens/subghz_bruteforcer.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | Sub-GHz |
| **Percorso SD** | `/ext/apps/Sub-GHz/subghz_bruteforcer.fap` |
| **Autore** | @derskythe & xMasterX |
| **Versione** | `4.3` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/derskythe/flipperzero-subbrute" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Sub-GHz → Sub-GHz Bruteforcer`, scegli protocollo/frequenza con `Up`/`Down` (predefinito CAME 12-bit 433 MHz) e premi `OK` per iniziare.
- Regola le ripetizioni di invio con `Left`/`Right` (predefinite 3 per codice; valori più alti aiutano sui ricevitori ostinati ma rallentano la scansione).
- Supporta CAME, NICE, Ansonic, Holtek HT12X, Chamberlain, Linear e UNILARM (combinazioni DIP), oltre a `TimeDelay`, `Repeats`, `Te`, `PT2262Code` e `Show Extra`.
- Salva i codici trovati come file `.sub` in `/ext/subghz`; premi `Back` per uscire.

## Note del pacchetto

originale di Ganapati & xMasterX.

## Guida dettagliata

- [Leggi la guida wiki completa per questa app](/it/subghz/bruteforce)

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/derskythe/flipperzero-subbrute)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subbrute)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
