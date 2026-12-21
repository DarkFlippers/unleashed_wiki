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

![Fake Chip Detector-Screenshot auf dem Flipper Zero](/pack/screens/fake_chip_detector.png)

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

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/hleserg/flipper-fake-chip-detector" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde deinen I2C-Sensor (nur `3.3V`, Masse zuerst): Pin 8 → `GND`, Pin 9 → `3V3`, Pin 15 → `SDA`, Pin 16 → `SCL`; `How to wire` zeigt Live-Verbindungslinien und erkennt falsch angeschlossene `SDA`-Pull-ups an anderen Pins.
- Öffne `Apps → GPIO → Programmers → Fake Chip Detector` und starte `Scan I2C bus` oder `Scan 1-Wire`, um 82 unterstützte Bauteile anhand von Register-ID und Klartext-Funktion zu erkennen (z. B. BMP280 vs. BME280, MPU6500 vs. MPU9250).
- Starte `Live tests` (inkl. eigener Tests von der SD-Karte), um die tatsächliche Funktion des Sensors zu prüfen und einen Prüfbericht auf dem Display zu erzeugen.
- Nutze `UART self-test` und `Settings`, um Abtastgeschwindigkeit, Benachrichtigungen und automatisches Logging einzustellen.

## Pack-Hinweise

Liest das werkseitige ID-Register eines I2C-Sensors aus, um festzustellen, ob es sich wirklich um den angegebenen Chip handelt.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/hleserg/flipper-fake-chip-detector)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fake_chip_detector)
- [← Alle Pack-Apps](/de/apps/pack/)
