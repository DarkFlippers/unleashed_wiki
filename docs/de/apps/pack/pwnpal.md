---
title: "Pwnpal"
description: "Ein vollwertiges Pwnagotchi auf Flipper + ESP32: schließt Freundschaften mit anderen Pwnagotchis über pwngrid, fängt WPA/WPA2-Handshakes & PMKIDs ab, deckt versteckte SSIDs auf, führt GPS-Wardriving durch und entwickelt eine eigene Persönlichkeit. Nur für autorisierte Nutzung; Capture/Deauth sind standardmäßig hinter einer Einwilligungssperre deaktiviert."
pack: extra
category: "GPIO"
appid: "pwnpal"
lastUpdated: false
original: ["https://github.com/mrq1911/pwnpal", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pwnpal"]
---
# Pwnpal

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pwnpal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Ein vollwertiges Pwnagotchi auf Flipper + ESP32: schließt Freundschaften mit anderen Pwnagotchis über pwngrid, fängt WPA/WPA2-Handshakes & PMKIDs ab, deckt versteckte SSIDs auf, führt GPS-Wardriving durch und entwickelt eine eigene Persönlichkeit. Nur für autorisierte Nutzung; Capture/Deauth sind standardmäßig hinter einer Einwilligungssperre deaktiviert.

![Pwnpal-Screenshot auf dem Flipper Zero](/pack/screens/pwnpal.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `ESP32` |
| **SD-Pfad** | `/ext/apps/GPIO/ESP32/pwnpal.fap` |
| **Autor** | mrq1911 |
| **Version** | `3.0.1` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/mrq1911/pwnpal" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde ein ESP32-WLAN-Board mit geflashtem pwnpal-Marauder-Fork (z. B. Feberis Pro oder kompatibler ESP32/S2/S3) über UART (`TX` 13 / `RX` 14) und `5V` (Pin 1).
- Öffne `Apps → GPIO → ESP32 → Pwnpal`, um pwngrid-Peers zu senden/mitzuschneiden, APs mit Signalbalken und Karten-QRs zu durchsuchen und `Wardrive` (nur PMKID), `Roam`, `Siege` oder `Auto` zu wählen.
- Opt-in-Assoziation (PMKID), gezieltes Deauth (Handshakes) und Enttarnen versteckter ESSIDs sind durch eine Zustimmungsabfrage geschützt (nur für autorisierte Nutzung); aktiviere bei Bedarf das stromsparende Duty-Cycling.
- Mitschnitte werden unter `/ext/apps_data/pwnpal/` als `.pcap`-Dateien pro BSSID (fertig für hashcat `-m 22000`) sowie WiGLE-kompatible `wardrive.csv`-GPS-Logs gespeichert.

## Pack-Hinweise

Ein vollwertiges Pwnagotchi auf Flipper + ESP32 – befreundet sich mit anderen Pwnagotchis über pwngrid, fängt WPA/WPA2-Handshakes & PMKIDs ab, deckt versteckte SSIDs auf und unterstützt GPS-Wardriving.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/mrq1911/pwnpal)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pwnpal)
- [← Alle Pack-Apps](/de/apps/pack/)
