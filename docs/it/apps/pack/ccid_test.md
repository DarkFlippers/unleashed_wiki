---
title: "CCID Emu"
description: "Emula un lettore di smart card USB (CCID) con una carta ISO7816 T=0."
pack: extra
category: "USB"
appid: "ccid_test"
lastUpdated: false
original: ["https://github.com/kidbomb/flipper-ccid-app", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_ccid_app"]
---
# CCID Emu

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ccid_test.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Emula un lettore di smart card USB (CCID) con una carta ISO7816 T=0.

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | USB |
| **Percorso SD** | `/ext/apps/USB/ccid_test.fap` |
| **Autore** | Filipe Rodrigues |
| **Versione** | `1.0` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/ccid_test) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/kidbomb/flipper-ccid-app" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega Flipper tramite USB-C e apri `Apps → USB → CCID Emu`: viene rilevato come lettore smart card USB CCID (`VID 0x076B`, `PID 0x3A21`) con una scheda virtuale ISO7816 `T=0` (`ATR 3B 00`) inserita automaticamente.
- Interagisci da un client PC/SC sull'host come `pcsc_scan` o `opensc-tool` (su Linux serve `pcscd` attivo; APDU brevi fino a 255 byte).
- Seleziona `Insert smartcard` o `Remove smartcard` per simulare inserimento ed estrazione, e premi `Back` per uscire ripristinando la normale modalità USB di Flipper.
- Solo emulatore di sviluppo/test: risponde ad APDU di prova, non legge né clona smart card fisiche e la console seriale USB non è disponibile durante l'esecuzione.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/kidbomb/flipper-ccid-app)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_ccid_app)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/ccid_test)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
