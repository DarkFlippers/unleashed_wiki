---
title: "I2C BMS Reader"
description: "SBS-Akku-Auslese- und Service-Tool für TI-BQ30/BQ40-Controller."
pack: extra
category: "GPIO"
appid: "battery_reader"
lastUpdated: false
original: ["https://github.com/gazirov/battery_reader", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/battery_reader"]
---
# I2C BMS Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/battery_reader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

SBS-Akku-Auslese- und Service-Tool für TI-BQ30/BQ40-Controller.

![I2C BMS Reader-Screenshot auf dem Flipper Zero](/pack/screens/battery_reader.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **SD-Pfad** | `/ext/apps/GPIO/battery_reader.fap` |
| **Autor** | gazirov |
| **Version** | `0.4.0` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/gazirov/battery_reader" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde eine Smart-Battery-SMBus/I2C-Schnittstelle (nur 3,3V-Logik) mit Flipper `C0` (Pin 16, `SCL`), `C1` (Pin 15, `SDA`) und `GND`; versorge den Akku aus seinem eigenen Pack, niemals über Flipper-GPIO.
- Öffne `Apps → GPIO → I2C BMS Reader`, um den Bus zu scannen, SBS-Messwerte (Spannung, Strom, Ladung, Kapazität, Zyklen, Einzelzellspannungen) auszulesen und datierte Berichte auf die SD-Karte zu exportieren.
- Erkennt automatisch DJI-`BQ40z307`/`BQ9003`- und `BQ30z55`/`BQ30z554`-Profile mit DJI/TI-`Unseal`- und `Full Access`-Presets, Halten-zum-Bestätigen für `Clear PF` sowie `Seal / Reset Access`.
- Sicherheit: Behebe physische Defekte vor dem Löschen von PF, versiegle nach dem Service immer wieder und meide beschädigte Akkus; BQ30-Schreibvorgänge werden blockiert, wenn eine Zelle `< 3600 mV`, `> 4400 mV` oder die Differenz `> 200 mV` beträgt.

## Pack-Hinweise

SBS-Akku-Auslese-/Service-Tool für TI-BQ30/BQ40-Controller (über I2C).

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/gazirov/battery_reader)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/battery_reader)
- [← Alle Pack-Apps](/de/apps/pack/)
