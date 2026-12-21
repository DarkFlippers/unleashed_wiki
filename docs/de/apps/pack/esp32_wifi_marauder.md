---
title: "[ESP32] WiFi Marauder"
description: "Erfordert ein angeschlossenes Dev-Board mit Marauder-Firmware. Installationsanleitung von UberGuidoZ siehe dort."
pack: base
category: "GPIO"
appid: "esp32_wifi_marauder"
lastUpdated: false
original: ["https://github.com/0xchocolate/flipperzero-wifi-marauder", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_marauder_companion"]
---
# [ESP32] WiFi Marauder

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esp32_wifi_marauder.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Erfordert ein angeschlossenes Dev-Board mit Marauder-Firmware. Installationsanleitung von UberGuidoZ siehe dort.

![[ESP32] WiFi Marauder-Screenshot auf dem Flipper Zero](/pack/screens/esp32_wifi_marauder.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `ESP32` |
| **SD-Pfad** | `/ext/apps/GPIO/ESP32/esp32_wifi_marauder.fap` |
| **Autor** | 0xchocolate |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/esp32_wifi_marauder) |

## Verwendung

- Verbinde ein ESP32-Board mit Marauder-Firmware über UART (`TX 13` / `RX 14`) und `5V` GPIO (Pin 1).
- Öffne `Apps → GPIO → ESP32 → [ESP32] WiFi Marauder`, führe `Scan` und `Select` aus und starte anschließend `Sniff`, `Deauth`, `Probe` oder `Beacon`.
- Speichere Konsolen-Logs oder `.pcap`-Mitschnitte direkt auf der SD-Karte, sofern dein Marauder-Build mit `WRITE_PACKETS_SERIAL` kompiliert wurde.

## Pack-Hinweise

Speichern von .pcap auf der Flipper-microSD von tcpassos -> Nur mit angepasstem Marauder-Build (in der Marauder-Firmware muss "#define WRITE_PACKETS_SERIAL" in configs.h auskommentiert und die Firmware für das Wi-Fi-Board kompiliert werden.) Oder vorkompilierten Build herunterladen -> esp32_marauder_ver_flipper_sd_serial.bin herunterladen.

## Ausführliche Anleitung

- [Vollständige Wiki-Anleitung für diese App lesen](/de/gpio/esp32)

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/0xchocolate/flipperzero-wifi-marauder)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_marauder_companion)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/esp32_wifi_marauder)
- [← Alle Pack-Apps](/de/apps/pack/)
