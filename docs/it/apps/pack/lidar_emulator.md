---
title: "LIDAR Emulator"
description: "Emette sequenze di impulsi infrarossi che emulano i segnali LIDAR / pistole laser autovelox tramite il trasmettitore IR."
pack: extra
category: "Infrared"
appid: "lidar_emulator"
lastUpdated: false
original: ["https://github.com/regaly/flipperzero-lidar_emulator", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/lidar_emulator"]
---
# LIDAR Emulator

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/lidar_emulator.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">Infrarossi</span>
</div>

Emette sequenze di impulsi infrarossi che emulano i segnali LIDAR / pistole laser autovelox tramite il trasmettitore IR.

![Screenshot di LIDAR Emulator su Flipper Zero](/pack/screens/lidar_emulator.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Infrarossi |
| **Percorso SD** | `/ext/apps/Infrared/lidar_emulator.fap` |
| **Autore** | regaly |
| **Versione** | `0.3` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/lidar_emulator) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/regaly/flipperzero-lidar_emulator" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Infrared → LIDAR Emulator`, scegli un pattern in `Predefined GUNs` oppure apri `Settings` per selezionare `IR Output` (LED IR interno o GPIO esterno `A7`, pin 2) e `5V on GPIO`.
- Punta verso il bersaglio di test e tieni premuto `OK` per trasmettere in continuo (il LED blu si accende durante l'emissione); premi `Back` per uscire.
- Progettato per testare la reattività dei jammer LIDAR (non può disturbare i LIDAR della polizia: l'impulso IR interno minimo è ~`2 µs` contro i `10–30 ns` dei LIDAR reali).

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/regaly/flipperzero-lidar_emulator)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/lidar_emulator)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/lidar_emulator)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
