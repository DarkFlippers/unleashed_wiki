---
title: "MagSpoof"
description: "Ermöglicht die drahtlose Übertragung von Magnetstreifendaten."
pack: extra
category: "GPIO"
appid: "magspoof"
lastUpdated: false
original: ["https://github.com/zacharyweiss/magspoof_flipper", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/magspoof_flipper"]
---
# MagSpoof

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/magspoof.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Ermöglicht die drahtlose Übertragung von Magnetstreifendaten.

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **SD-Pfad** | `/ext/apps/GPIO/magspoof.fap` |
| **Autor** | Zachary Weiss |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/magspoof) |

## Verwendung

- Verbinde deine MagSpoof-Sendespule/Treiberstufe (oder einen Leser) mit konfigurierbaren Flipper-GPIO-Pins und bei Bedarf 5V (Pin 1).
- Lege Magnetstreifen-Spurdateien in `/ext/mag` oder `/ext/magspoof` ab und öffne `Apps → GPIO → MagSpoof`.
- Konfiguriere `Input pin`, `Output pin`, `TX via`, `Clock`, `Track`, `Reverse`, `Repeat` und `Interpacket` und wähle `Emulate`.

## Pack-Hinweise

Lesemodus von hummusec – + GPIO- & Stromversorgungs-Fixes.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/zacharyweiss/magspoof_flipper)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/magspoof_flipper)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/magspoof)
- [← Alle Pack-Apps](/de/apps/pack/)
