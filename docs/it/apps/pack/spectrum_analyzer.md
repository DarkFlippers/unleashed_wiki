---
title: "Spectrum Analyzer"
description: "Mostra uno spettrogramma per visualizzare i segnali RF circostanti."
pack: base
category: "Sub-GHz"
appid: "spectrum_analyzer"
lastUpdated: false
original: ["https://github.com/jolcese/flipperzero-firmware/tree/spectrum/applications/spectrum_analyzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/spectrum_analyzer"]
---
# Spectrum Analyzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/spectrum_analyzer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Analyzers</span>
</div>

Mostra uno spettrogramma per visualizzare i segnali RF circostanti.

![Screenshot di Spectrum Analyzer su Flipper Zero](/pack/screens/spectrum_analyzer.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | Sub-GHz |
| **Sottocartella** | `Analyzers` |
| **Percorso SD** | `/ext/apps/Sub-GHz/Analyzers/spectrum_analyzer.fap` |
| **Autore** | @xMasterX & @theY4Kman & @ALEEF02 & @LittleHelper00 (original by @jolcese) |
| **Versione** | `1.6` |
| **Catalogo ufficiale** | [Pubblicata da UFW](https://lab.flipper.net/apps/spectrum_analyzer) |

## Come usarla

- Apri `Apps → Sub-GHz → Analyzers → Spectrum Analyzer` per visualizzare in tempo reale l'ampiezza dei segnali Sub-GHz sulla frequenza.
- Usa `Left`/`Right` per cambiare banda, `Up`/`Down` per lo zoom, `OK` per regolare l'ampiezza di scansione e tieni premuto `OK` per alternare `DEFAULT`/`NARROW` (58 kHz).
- Leggi i brevi impulsi dall'etichetta persistente del picco `Last:`; le impostazioni della vista si salvano automaticamente all'uscita.

## Note del pacchetto

Modalità Ultra Narrow e scansione di canali non consecutivi + numerosi miglioramenti di @ALEEF02 & @LittleHelper00.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/jolcese/flipperzero-firmware/tree/spectrum/applications/spectrum_analyzer)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/spectrum_analyzer)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/spectrum_analyzer)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
