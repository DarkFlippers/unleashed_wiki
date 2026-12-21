---
title: "FlipNote"
description: "Un vero editor di testo per Flipper Zero. Apri, modifica e salva file direttamente sul dispositivo."
pack: base
category: "Tools"
appid: "flipnote"
lastUpdated: false
original: ["https://github.com/morty517/flipnote", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipnote"]
---
# FlipNote

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipnote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">Strumenti / Editors</span>
</div>

Un vero editor di testo per Flipper Zero. Apri, modifica e salva file direttamente sul dispositivo.

![Screenshot di FlipNote su Flipper Zero](/pack/screens/flipnote.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | Strumenti |
| **Sottocartella** | `Editors` |
| **Percorso SD** | `/ext/apps/Tools/Editors/flipnote.fap` |
| **Autore** | morty517 |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/flipnote) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/morty517/flipnote" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Tools → Editors → FlipNote`: gestisce file grandi da scheda SD tramite un buffer virtuale di ~80 righe con numeri di riga attivabili e 8 livelli di zoom (`0.25×`–`2.00×`).
- Editor: `Up`/`Down` sposta tra le righe, `Left`/`Right` scorre in orizzontale, `OK` breve aggiunge una riga vuota, `OK` lungo modifica (simboli `: " / \ | ? *`), `Back` breve apre il menu, `Back` lungo esce.
- Menu: `Left`/`Right` cambia le schede `F` (File), `E` (Edit) e `V` (View), `Up`/`Down` seleziona, `OK` esegue e `Back` chiude.
- Usa `Save As` con un percorso completo (es. `/ext/notes/todo.txt`) o un nome file, ed `E` per `Find` (`Up`/`Down` salta tra i risultati, `Back` esce), `Find+Replace`, `Copy Line`, `Paste Line`, `Delete row` e `Goto Row`.

## Note del pacchetto

+ aggiunta tastiera personalizzata con simboli extra.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/morty517/flipnote)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipnote)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/flipnote)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
