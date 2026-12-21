---
title: "FZReader"
description: "Lettore di e-book per file EPUB."
pack: extra
category: "Tools"
appid: "fzreader"
lastUpdated: false
original: ["https://github.com/Leptopt1los/fzreader", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fzreader"]
---
# FZReader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fzreader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">Strumenti</span>
</div>

Lettore di e-book per file EPUB.

![Screenshot di FZReader su Flipper Zero](/pack/screens/fzreader.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Strumenti |
| **Percorso SD** | `/ext/apps/Tools/fzreader.fap` |
| **Autore** | @leptopt1los |
| **Versione** | `1.0` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/fzreader) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/Leptopt1los/fzreader" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Copia libri `.epub` non cifrati sulla scheda SD, poi apri `Apps → Tools → FZReader` e scegli un libro (supporta alfabeto latino e cirillico; niente ZIP64, immagini o layout a tabelle).
- Controlli di lettura: `Left`/`Right` gira pagina, tieni premuto `Up`/`Down` cambia la dimensione del font, `OK` apre info libro e salto pagina, `Back` sceglie un altro libro e tieni `Back` salva la posizione ed esce.
- Nella schermata info/salto tocca `Left`/`Right` per spostarti di 1 pagina o tieni premuto per accelerare (`1`→`2`→`4`→...→`64` pagine), premi `OK` per saltare, `Back` per annullare o tieni `Back` per salvare e uscire.
- Posizione di lettura e dimensione del font vengono salvate in `/ext/apps_data/fzreader/state.txt` e riaprono automaticamente l'ultimo libro se percorso e dimensione coincidono.

## Note del pacchetto

Lettore di libri EPUB: supporto cirillico e latino, dimensione font regolabile, salto a capitolo/pagina, salvataggio e ripristino della posizione di lettura.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/Leptopt1los/fzreader)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fzreader)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/fzreader)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
