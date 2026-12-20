---
title: "Scope"
description: "Oszilloskop-App – Signal mit einer Spannung von 0 V bis 2,5 V an Pin 16/PC0 und Masse an Pin 18/GND anlegen."
pack: extra
category: "GPIO"
appid: "flipperscope"
lastUpdated: false
original: ["https://github.com/anfractuosity/flipperscope", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperscope"]
---
# Scope

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipperscope.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Oszilloskop-App – Signal mit einer Spannung von 0 V bis 2,5 V an Pin 16/PC0 und Masse an Pin 18/GND anlegen.

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Testers` |
| **SD-Pfad** | `/ext/apps/GPIO/Testers/flipperscope.fap` |
| **Autor** | anfractuosity |
| **Version** | `0.4` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/flipperscope) |

## Verwendung

- Lege das Eingangssignal (0V bis max. 2,5V) an Pin 16 (`PC0`) an und verbinde Masse mit Pin 18 (`GND`).
- Öffne `Apps → GPIO → Testers → Scope`, stelle `Time period`, `Scale`, `FFT window` und `Measurement` unter `Setup` ein und wähle dann `Run`.

## Pack-Hinweise

furi_bus-Probleme behoben von @xMasterX.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/anfractuosity/flipperscope)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperscope)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/flipperscope)
- [← Alle Pack-Apps](/de/apps/pack/)
