---
title: "[ESP32] WiFi Marauder"
description: "Richiede una scheda di sviluppo collegata con firmware Marauder. Vedi le istruzioni di installazione di UberGuidoZ."
pack: base
category: "GPIO"
appid: "esp32_wifi_marauder"
lastUpdated: false
original: ["https://github.com/0xchocolate/flipperzero-wifi-marauder", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_marauder_companion"]
---
# [ESP32] WiFi Marauder

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esp32_wifi_marauder.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Richiede una scheda di sviluppo collegata con firmware Marauder. Vedi le istruzioni di installazione di UberGuidoZ.

![Screenshot di [ESP32] WiFi Marauder su Flipper Zero](/pack/screens/esp32_wifi_marauder.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | GPIO |
| **Sottocartella** | `ESP32` |
| **Percorso SD** | `/ext/apps/GPIO/ESP32/esp32_wifi_marauder.fap` |
| **Autore** | 0xchocolate |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/esp32_wifi_marauder) |

## Come usarla

- Collega una scheda ESP32 con firmware Marauder via UART (`TX 13` / `RX 14`) e `5V` GPIO (pin 1).
- Apri `Apps → GPIO → ESP32 → [ESP32] WiFi Marauder`, esegui `Scan` e `Select`, quindi avvia le attività `Sniff`, `Deauth`, `Probe` o `Beacon`.
- Salva i log della console o le catture `.pcap` direttamente sulla scheda SD se usi una build Marauder compilata con `WRITE_PACKETS_SERIAL`.

## Note del pacchetto

Salvataggio .pcap su microSD di Flipper a cura di tcpassos -> Solo con build Marauder personalizzata (è necessario decommentare "#define WRITE_PACKETS_SERIAL" in configs.h nel firmware Marauder e compilare il firmware per la scheda Wi-Fi) oppure scarica la build precompilata -> Scarica esp32_marauder_ver_flipper_sd_serial.bin.

## Guida dettagliata

- [Leggi la guida wiki completa per questa app](/it/gpio/esp32)

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/0xchocolate/flipperzero-wifi-marauder)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_marauder_companion)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/esp32_wifi_marauder)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
