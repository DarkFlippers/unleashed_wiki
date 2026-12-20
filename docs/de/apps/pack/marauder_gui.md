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

- Verbinde ein mit Marauder-Firmware geflashtes ESP32-Board über UART (`TX` 13 / `RX` 14) und 5V (Pin 1).
- Öffne `Apps → GPIO → ESP32 → Marauder GUI` für WLAN-/BT-Angriffe, Detektoren, PMKID, Recon, GPS und Tools.
- Speichere `.pcap`-Mitschnitte auf der SD-Karte und prüfe sie im integrierten `.pcap`-Viewer; App-Daten liegen in `/ext/apps_data/marauder_gui`.

## Pack-Hinweise

Menügeführte ESP32-Marauder-Begleit-App – PCAP-Aufzeichnung auf SD-Karte mit integriertem .pcap-Viewer, PMKID-Optionen, GPS-, Recon- und Tools-Menüs.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/mel4mi/Marauder-GUI-Flipper)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/marauder_gui)
- [← Alle Pack-Apps](/de/apps/pack/)
