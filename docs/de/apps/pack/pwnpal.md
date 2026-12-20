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

- Verbinde ein kompatibles ESP32-Board über UART (`TX` 13 / `RX` 14) und 5V (Pin 1).
- Öffne `Apps → GPIO → ESP32 → Pwnpal`, um Access Points zu scannen, mit pwngrid-Peers zu interagieren und GPS-Wardriving-Sitzungen zu protokollieren.
- Handshake-/PMKID-Mitschnitt und Deauth bleiben hinter einer Zustimmungsabfrage deaktiviert (nur für autorisierte Nutzung); `.pcap`- und CSV-Logs werden in `/ext/apps_data/pwnpal/` gespeichert.

## Pack-Hinweise

Ein vollwertiges Pwnagotchi auf Flipper + ESP32 – befreundet sich mit anderen Pwnagotchis über pwngrid, fängt WPA/WPA2-Handshakes & PMKIDs ab, deckt versteckte SSIDs auf und unterstützt GPS-Wardriving.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/mrq1911/pwnpal)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pwnpal)
- [← Alle Pack-Apps](/de/apps/pack/)
