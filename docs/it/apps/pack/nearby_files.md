---
title: "Nearby Files"
description: "File browser con supporto GPS che mostra i file ordinati per distanza dalla posizione attuale."
pack: base
category: "GPIO"
appid: "nearby_files"
lastUpdated: false
original: ["https://github.com/Stichoza/flipper-nearby-files", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nearby_files"]
---
# Nearby Files

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nearby_files.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">GPIO / GPS</span>
</div>

File browser con supporto GPS che mostra i file ordinati per distanza dalla posizione attuale.

![Screenshot di Nearby Files su Flipper Zero](/pack/screens/nearby_files.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | GPIO |
| **Sottocartella** | `GPS` |
| **Percorso SD** | `/ext/apps/GPIO/GPS/nearby_files.fap` |
| **Autore** | Stichoza |
| **Versione** | `1.8` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/nearby_files) |

## Come usarla

- Apri `Apps → GPIO → GPS → Nearby Files` e scegli `UART module (NMEA)` o `Companion app (RPC)` con il baud rate corrispondente.
- Per il GPS UART, collega `3.3V` (pin 9), `GND` (pin 11), `TX 13` a GPS RX e `RX 14` a GPS TX (imposta `Listen UART` su `None` se instabile).
- Sfoglia i file `.sub`, `.nfc`, `.rfid` e `.ibtn` geolocalizzati ordinati per distanza e clicca su una voce per avviare la relativa app nativa.

## Note del pacchetto

Con opzione di aggiunta al file e impostazioni del baudrate GPS.

## Guida dettagliata

- [Leggi la guida wiki completa per questa app](/it/apps/nearby-files)

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/Stichoza/flipper-nearby-files)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nearby_files)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/nearby_files)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
