---
title: "Fake Chip Detector"
description: "Prüft vor dem Einlöten, ob ein I2C-Sensor wirklich der Chip ist, als der er verkauft wurde."
pack: extra
category: "GPIO"
appid: "fake_chip_detector"
lastUpdated: false
original: ["https://github.com/hleserg/flipper-fake-chip-detector", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fake_chip_detector"]
---
# Fake Chip Detector

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fake_chip_detector.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Prüft vor dem Einlöten, ob ein I2C-Sensor wirklich der Chip ist, als der er verkauft wurde.

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Programmers` |
| **SD-Pfad** | `/ext/apps/GPIO/Programmers/fake_chip_detector.fap` |
| **Autor** | hleserg |
| **Version** | `0.13` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

- Verdrahte deinen I2C-Sensor (zuerst Masse, nur 3,3V): Pin 8 → GND, Pin 9 → 3V3, Pin 15 → SDA, Pin 16 → SCL.
- Öffne `Apps → GPIO → Programmers → Fake Chip Detector` und wähle `Scan I2C bus` oder `Scan 1-Wire` (Anleitung unter `How to wire`).
- Nutze `Live tests`, `UART self-test` und `Settings`, um Sondierungsgeschwindigkeit, Benachrichtigungen und automatisches Logging einzustellen.

## Pack-Hinweise

Liest das werkseitige ID-Register eines I2C-Sensors aus, um festzustellen, ob es sich wirklich um den angegebenen Chip handelt.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/hleserg/flipper-fake-chip-detector)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fake_chip_detector)
- [← Alle Pack-Apps](/de/apps/pack/)
