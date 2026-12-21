---
title: "Mine Sweeper"
description: "Implementazione di Campo Minato per Flipper Zero."
pack: base
category: "Games"
appid: "minesweeper_redux"
lastUpdated: false
original: ["https://github.com/squee72564/F0_Minesweeper_Fap", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/minesweeper"]
---
# Mine Sweeper

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/minesweeper_redux.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">Giochi / Puzzle</span>
</div>

Implementazione di Campo Minato per Flipper Zero.

![Screenshot di Mine Sweeper su Flipper Zero](/pack/screens/minesweeper_redux.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | Giochi |
| **Sottocartella** | `Puzzle` |
| **Percorso SD** | `/ext/apps/Games/Puzzle/minesweeper_redux.fap` |
| **Autore** | Alexander Rodriguez |
| **Versione** | `1.6` |
| **Catalogo ufficiale** | [Pubblicata da UFW](https://lab.flipper.net/apps/minesweeper) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/squee72564/F0_Minesweeper_Fap" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Games → Puzzle → Mine Sweeper` per giocare: gli angoli sono partenze sicure e con `Ensure Solvable` attivo la casella `(0,0)` è garantita risolvibile senza tirare a indovinare.
- Usa il D-pad (tieni premuto per muoverti in continuo) per spostarti, premi `OK` per scoprire una casella e tieni premuto `OK` su un numero scoperto con bandiere corrispondenti per aprire le caselle adiacenti.
- Tieni premuto `Back` su una casella coperta per mettere/togliere una bandiera, oppure tieni premuto `Back` su una casella scoperta per saltare verso le caselle coperte vicine.
- Premi `Back` per aprire le impostazioni e regolare `Difficulty`, `Board Width`, `Board Height`, `Ensure Solvable`, `Wrap`, `Feedback` e `Right For Info`.

## Note del pacchetto

La vecchia versione di @panki27 è pubblicata nel catalogo ufficiale e sarà sostituita dalla versione redux di @squee72564.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/squee72564/F0_Minesweeper_Fap)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/minesweeper)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/minesweeper)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
