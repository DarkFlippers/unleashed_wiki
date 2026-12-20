---
title: "wM-Buster"
description: "EU-wM-Bus-Empfänger: T1/C1/T+C/S1, AES-128 Modus 5, OMS DIF/VIF, Herstellertreiber. Nur Empfang (RX-only)."
pack: extra
category: "Sub-GHz"
appid: "wmbuster"
lastUpdated: false
original: ["https://github.com/i12bp8/wmbuster", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wmbuster"]
---
# wM-Buster

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wmbuster.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Sensors</span>
</div>

EU-wM-Bus-Empfänger: T1/C1/T+C/S1, AES-128 Modus 5, OMS DIF/VIF, Herstellertreiber. Nur Empfang (RX-only).

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Sub-GHz |
| **Unterordner** | `Sensors` |
| **SD-Pfad** | `/ext/apps/Sub-GHz/Sensors/wmbuster.fap` |
| **Autor** | wm-buster |
| **Version** | `1.0` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

- Öffne `Apps → Sub-GHz → Sensors → wM-Buster`, stelle `Mode` (T1/C1/T+C/S1), `Filter`, `Sort by` und `Module` unter `Settings` ein und starte `Scan` (nur Empfang).
- Füge AES-128-Mode-5-Schlüssel unter `Keys` hinzu und aktiviere `Log to SD`, um Mitschnitte unter `/ext/apps_data/wmbuster` zu speichern.
- Optional kannst du ein externes Funkmodul über `SPI (A7 MOSI / A6 MISO / B3 SCK / A4 CS)` mit `5V GPIO (pin 1)` anschließen.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/i12bp8/wmbuster)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wmbuster)
- [← Alle Pack-Apps](/de/apps/pack/)
