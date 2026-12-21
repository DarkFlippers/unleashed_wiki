---
title: "T5577 Raw Writer"
description: "Scrive direttamente blocchi grezzi di configurazione e dati su tag RFID 125 kHz T5577."
pack: extra
category: "RFID"
appid: "t5577_writer"
lastUpdated: false
original: ["https://github.com/zinongli/T5577_Raw_Writer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/t5577_raw_writer"]
---
# T5577 Raw Writer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/t5577_writer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Scrive direttamente blocchi grezzi di configurazione e dati su tag RFID 125 kHz T5577.

![Screenshot di T5577 Raw Writer su Flipper Zero](/pack/screens/t5577_writer.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | RFID |
| **Percorso SD** | `/ext/apps/RFID/t5577_writer.fap` |
| **Autore** | Torron |
| **Versione** | `1.2` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/t5577_writer) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/zinongli/T5577_Raw_Writer" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → RFID → T5577 Raw Writer` e scegli `Config` per impostare modulazione, RF clock, numero di blocchi e dati dei blocchi, oppure `Load` per un file `.t5577`.
- Appoggia un tag T5577 a 125 kHz sul retro di Flipper e seleziona `Write`, oppure scegli `Save` per salvare la configurazione.
- Nota: la configurazione `.t5577` viene letta esclusivamente dai dati del Blocco 0 — modificare le etichette di testo (`Modulation`, `RF Clock`, `Number of User Blocks`) nel file non ha effetto.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/zinongli/T5577_Raw_Writer)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/t5577_raw_writer)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/t5577_writer)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
