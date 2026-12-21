---
title: "Marauder GUI"
description: "ESP32-Marauder-Begleit-App – WLAN-/BT-Angriffe, Detektoren und Netzwerk-Tools über UART."
pack: extra
category: "GPIO"
appid: "marauder_gui"
lastUpdated: false
original: ["https://github.com/mel4mi/Marauder-GUI-Flipper", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/marauder_gui"]
---
# Marauder GUI

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/marauder_gui.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

ESP32-Marauder-Begleit-App – WLAN-/BT-Angriffe, Detektoren und Netzwerk-Tools über UART.

![Marauder GUI-Screenshot auf dem Flipper Zero](/pack/screens/marauder_gui.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `ESP32` |
| **SD-Pfad** | `/ext/apps/GPIO/ESP32/marauder_gui.fap` |
| **Autor** | mel4mi |
| **Version** | `1.1` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/mel4mi/Marauder-GUI-Flipper" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde ein ESP32-Marauder-Board mit Flipper-UART (`TX` Pin 13 → Marauder `RX`, `RX` Pin 14 → Marauder `TX`, gemeinsames `GND`; `3.3V`-Logik bei `115200` Baud ohne Pegelwandler; `5V` Pin 1 bei Versorgung über den Flipper).
- Öffne `Apps → GPIO → ESP32 → Marauder GUI`, um das serielle CLI von Marauder ohne Tippen über Flipper-Menüs zu steuern.
- Starte AP-Scans mit Mehrfachauswahl (`Select APs`), WLAN-Angriffe (Deauth, Probe Flood, AP Clone, SAE Flood, CSA, Assoc Sleep), Wi-Fi Spam, serielles Evil Portal/Karma, 7 BLE-Spam-Modi sowie AirTag-Finder/Spoof.
- Nutze 10 Live-Detektoren (Pineapple, Deauth, MAC Monitor, Flipper, Pwnagotchi, Meta-Brillen, BLE-Skimmer, Flock-Kamera) und den integrierten `.pcap`-Viewer; Daten liegen in `/ext/apps_data/marauder_gui`.

## Pack-Hinweise

Menügeführte ESP32-Marauder-Begleit-App – PCAP-Aufzeichnung auf SD-Karte mit integriertem .pcap-Viewer, PMKID-Optionen, GPS-, Recon- und Tools-Menüs.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/mel4mi/Marauder-GUI-Flipper)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/marauder_gui)
- [← Alle Pack-Apps](/de/apps/pack/)
