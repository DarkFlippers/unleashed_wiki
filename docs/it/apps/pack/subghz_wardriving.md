---
title: "Sub-GHz WarDriving"
description: "Raccoglie e salva automaticamente segnali Sub-GHz con modulo GPS (NMEA-UART), basata sulle funzioni di Momentum FW (di @WillyJL)."
pack: base
category: "Sub-GHz"
appid: "subghz_wardriving"
lastUpdated: false
original: ["https://github.com/Dmitry422/subghz_wardriving", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz_wardriving"]
---
# Sub-GHz WarDriving

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_wardriving.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Raccoglie e salva automaticamente segnali Sub-GHz con modulo GPS (NMEA-UART), basata sulle funzioni di Momentum FW (di @WillyJL).

![Screenshot di Sub-GHz WarDriving su Flipper Zero](/pack/screens/subghz_wardriving.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | Sub-GHz |
| **Percorso SD** | `/ext/apps/Sub-GHz/subghz_wardriving.fap` |
| **Autore** | Dmitry422 |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

- Collega un modulo GPS NMEA via UART (`TX 13` / `RX 14` o LPUART `C0`/`C1`), poi apri `Apps → Sub-GHz → Sub-GHz WarDriving`.
- Configura `GPS source`, `GPS Baudrate`, `GPS Pins`, `Module`, `Frequency` e `Modulation` (oltre a `Bin RAW` o `Remove Duplicates`).
- Avvia la scansione per salvare automaticamente le catture Sub-GHz geolocalizzate in `/ext/subghz/wardriving`.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/Dmitry422/subghz_wardriving)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz_wardriving)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
