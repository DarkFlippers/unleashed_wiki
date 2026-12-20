---
title: "Seos Compatible"
description: "Seos-kompatibler Leser und Emulator."
pack: extra
category: "NFC"
appid: "seos"
lastUpdated: false
original: ["https://github.com/bettse/seos_compatible", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/seos"]
---
# Seos Compatible

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/seos.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">NFC / Access</span>
</div>

Seos-kompatibler Leser und Emulator.

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | NFC |
| **Unterordner** | `Access` |
| **SD-Pfad** | `/ext/apps/NFC/Access/seos.fap` |
| **Autor** | bettse |
| **Version** | `1.4` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/seos) |

## Verwendung

- Öffne `Apps → NFC → Access → Seos Compatible` und wähle `Read NFC`, `Start BLE Reader`, `Saved` oder `Saved (Seader)`.
- Führe für einen geladenen Ausweis `NFC Emulate`, `BLE Emulate Central`, `BLE Emulate Peripheral`, `Write` oder `Inspect` aus.
- Für externe Hardware verbinde `UART (TX 13 / RX 14)` oder `LPUART (C0 / C1)` samt `5V GPIO (pin 1)`; Seader-`.txt`-Dateien werden aus `/ext/apps_data/seader` geladen.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/bettse/seos_compatible)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/seos)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/seos)
- [← Alle Pack-Apps](/de/apps/pack/)
