---
title: "Text processor"
description: "Crea, visualizza e modifica file fino a 2 GB direttamente su Flipper Zero come testo UTF-8 (latino e cirillico) o HEX, con tastiera su schermo integrata."
pack: base
category: "Tools"
appid: "text_processor"
lastUpdated: false
original: ["https://github.com/Rodov/FlipperZero-Text_Processor", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/text_processor"]
---
# Text processor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/text_processor.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">Strumenti / Editors</span>
</div>

Crea, visualizza e modifica file fino a 2 GB direttamente su Flipper Zero come testo UTF-8 (latino e cirillico) o HEX, con tastiera su schermo integrata.

![Screenshot di Text processor su Flipper Zero](/pack/screens/text_processor.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | Strumenti |
| **Sottocartella** | `Editors` |
| **Percorso SD** | `/ext/apps/Tools/Editors/text_processor.fap` |
| **Autore** | @Fortunate |
| **Versione** | `2.5` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/Rodov/FlipperZero-Text_Processor" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Tools → Editors → Text processor`: nella schermata iniziale `Left` apre la guida, `OK` apre l'elenco file e `Right` crea un nuovo file (l'ultima cartella usata viene ricordata tra gli avvii).
- Nuovo file: scegli una cartella (`Up`/`Down` seleziona, `Right` entra, `Left` sale di livello), premi `OK`, digita il nome (`.txt` è già dopo il cursore; premi `DEL` per cambiare estensione) e premi `OK` sulla tastiera.
- Visualizza e modifica: `Up`/`Down` per riga, `Left`/`Right` per pagina (tieni premuto per velocizzare), `OK` passa a modifica/scrittura, `Back` torna indietro, `OK` lungo alterna Testo e HEX, `Back` lungo esce chiedendo se salvare.
- Scrittura: `OK` breve per minuscole, `OK` lungo per maiuscole; `DEL` cancella dopo il cursore (tieni premuto per cancellare prima); il tasto in alto a destra cicla `ABC` (inglese), `123` (cifre/simboli) e `АБВ` (russo). In HEX `Up`/`Down` cambia cifra, `Left`/`Right` la seleziona e `++` a fine file aggiunge un byte.
- Limiti: legge file fino a `2 GB` a blocchi; fino a `8 KB` di nuovo testo tra un salvataggio e l'altro; il cirillico è supportato nel contenuto UTF-8 (non nei nomi dei nuovi file); cambiare dimensione richiede spazio libero su SD almeno pari al file.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/Rodov/FlipperZero-Text_Processor)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/text_processor)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
