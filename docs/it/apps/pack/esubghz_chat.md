---
title: "Enhanced Sub-Ghz Chat"
description: "Invia messaggi di testo via radio Sub-GHz verso altri Flipper Zero."
pack: extra
category: "Sub-GHz"
appid: "esubghz_chat"
lastUpdated: false
original: ["https://github.com/twisted-pear/esubghz_chat", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/esubghz_chat"]
---
# Enhanced Sub-Ghz Chat

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esubghz_chat.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Invia messaggi di testo via radio Sub-GHz verso altri Flipper Zero.

![Screenshot di Enhanced Sub-Ghz Chat su Flipper Zero](/pack/screens/esubghz_chat.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Sub-GHz |
| **Percorso SD** | `/ext/apps/Sub-GHz/esubghz_chat.fap` |
| **Autore** | @twisted-pear & @xMasterX & more in ReadMe |
| **Versione** | `1.6` |
| **Catalogo ufficiale** | [Pubblicata da UFW](https://lab.flipper.net/apps/esubghz_chat) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/twisted-pear/esubghz_chat" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Sub-GHz → Enhanced Sub-Ghz Chat`, scegli la modalità chiave (`No encryption`, `Password`, `Hex Key`, `Generate Key` o `Read Key from NFC`) e inserisci la frequenza in `Hz`.
- Scrivi un messaggio (o lascia vuoto per aprire subito la vista chat); premi `Back` per scrivere di nuovo e `Right` per mostrare la chiave hex o condividerla via NFC per associare un altro Flipper.
- Nella vista chat tieni premuto `OK` per bloccare la tastiera e premi `Back` tre volte rapidamente per sbloccarla (`5V GPIO` pin 1 supportato per moduli RF esterni).
- In modalità `No encryption` è compatibile con la chat Sub-GHz CLI integrata di Flipper (nella chat compariranno le sequenze di escape CLI grezze).

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/twisted-pear/esubghz_chat)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/esubghz_chat)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/esubghz_chat)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
