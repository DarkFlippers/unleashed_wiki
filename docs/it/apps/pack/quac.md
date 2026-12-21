---
title: "Quac!"
description: "Telecomando universale rapido: organizza e invia azioni Sub-GHz, Infrarossi, NFC, RFID e playlist da un unico menu."
pack: base
category: "Tools"
appid: "quac"
lastUpdated: false
original: ["https://github.com/rdefeo/quac", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/quac"]
---
# Quac!

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/quac.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">Strumenti</span>
</div>

Telecomando universale rapido: organizza e invia azioni Sub-GHz, Infrarossi, NFC, RFID e playlist da un unico menu.

![Screenshot di Quac! su Flipper Zero](/pack/screens/quac.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | Strumenti |
| **Percorso SD** | `/ext/apps/Tools/quac.fap` |
| **Autore** | Roberto De Feo |
| **Versione** | `0.10.0` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/quac) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/rdefeo/quac" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Registra prima i segnali nelle app native di Flipper, poi apri `Apps → Tools → Quac!` per avviare file `.sub`, `.ir`, `.nfc`, `.rfid`, `.ibtn`, `.picopass` e playlist da un unico menu.
- Premi `OK` per aprire una cartella o riprodurre un segnale (il LED blu lampeggia durante la trasmissione), `Up`/`Down` per navigare e `Back` per salire di cartella.
- Tieni premuto `Right` su una voce per `* IMPORT ALL *`, `Import Here`, `Import Link Here`, `Create Group`, `Rename` o `Delete`.
- Le durate predefinite di emulazione (`RFID` 2.5 s; `NFC`/`iButton`/`Picopass` 1 s) e il layout sono configurabili in `Settings`; i file `.sub` rolling-code salvano automaticamente lo stato del contatore dopo la riproduzione.

## Note del pacchetto

Varie correzioni di @WillyJL, correzioni a Last SubGHz e ai file Link di @xMasterX e prime correzioni Sub-GHz di Dmitry.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/rdefeo/quac)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/quac)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/quac)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
