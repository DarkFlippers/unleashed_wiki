---
title: "ProtoView"
description: "Strumento di rilevamento, visualizzazione, modifica e ritrasmissione di segnali digitali."
pack: base
category: "Sub-GHz"
appid: "protoview"
lastUpdated: false
original: ["https://github.com/antirez/protoview", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/protoview"]
---
# ProtoView

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/protoview.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Analyzers</span>
</div>

Strumento di rilevamento, visualizzazione, modifica e ritrasmissione di segnali digitali.

![Screenshot di ProtoView su Flipper Zero](/pack/screens/protoview.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | Sub-GHz |
| **Sottocartella** | `Analyzers` |
| **Percorso SD** | `/ext/apps/Sub-GHz/Analyzers/protoview.fap` |
| **Autore** | @antirez & (fixes by @xMasterX) |
| **Versione** | `1.3` |
| **Catalogo ufficiale** | [Pubblicata da UFW](https://lab.flipper.net/apps/protoview) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/antirez/protoview" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Sub-GHz → Analyzers → ProtoView` per catturare e visualizzare treni di impulsi Sub-GHz grezzi.
- Premi `Left` e `Right` per passare tra vista forma d'onda, impostazioni frequenza/modulazione, decoder di protocollo e schermate di modifica/replay; premi `Back` per tornare al segnale coerente più lungo.
- I decoder integrati riconoscono sensori TPMS (Renault, Toyota, Schrader, Citroen, Ford), Microchip HCS200/300/301 KeeLoq, termometri Oregon v2 e telecomandi PT2262/SC5262.
- I segnali decodificati possono essere ricampionati con durate d'impulso teoriche pulite e ritrasmessi.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/antirez/protoview)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/protoview)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/protoview)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
