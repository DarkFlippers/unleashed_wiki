---
title: "BarCode ScannerE"
description: "Emula uno scanner di codici a barre per testare registratori di cassa. Perché comprare uno scanner quando hai un Flipper?"
pack: extra
category: "USB"
appid: "bc_scanner"
lastUpdated: false
original: ["https://github.com/polarikus/flipper-zero_bc_scanner_emulator", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/bc_scanner_emulator"]
---
# BarCode ScannerE

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/bc_scanner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Emula uno scanner di codici a barre per testare registratori di cassa. Perché comprare uno scanner quando hai un Flipper?

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | USB |
| **Percorso SD** | `/ext/apps/USB/bc_scanner.fap` |
| **Autore** | Igor Danilov |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/bc_scanner) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/polarikus/flipper-zero_bc_scanner_emulator" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega Flipper via USB (emula una porta COM a `19200` baud) o `UART (TX 13 / RX 14)`, poi apri `Apps → USB → BarCode ScannerE`.
- Per la modalità file, salva codici a barre in testo semplice (inclusi caratteri di controllo GS1/GS) con estensione `.bc` in `/ext/bcscanner`.
- Seleziona un file `.bc` e premi `Run` per trasmettere fino al raggiungimento di `100%` sullo schermo; premi di nuovo `Run` per reinviare o `Back` per uscire.
- Supporta anche l'app companion Android (`flipper-zero_bc_scanner_emulator-Android-app`) che scansiona barcode/QR dalla fotocamera del telefono e li inoltra via BLE RPC senza file `.bc`.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/polarikus/flipper-zero_bc_scanner_emulator)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/bc_scanner_emulator)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/bc_scanner)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
