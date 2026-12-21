---
title: "Flashlight"
description: "Aktiviert 3,3 V auf Pin 7/C3 beim Drücken von OK und lässt die Spannung beim Beenden der App eingeschaltet."
pack: extra
category: "GPIO"
appid: "flashlight"
lastUpdated: false
original: ["https://github.com/xMasterX/flipper-flashlight", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-flashlight"]
---
# Flashlight

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flashlight.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Aktiviert 3,3 V auf Pin 7/C3 beim Drücken von OK und lässt die Spannung beim Beenden der App eingeschaltet.

![Flashlight-Screenshot auf dem Flipper Zero](/pack/screens/flashlight.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **SD-Pfad** | `/ext/apps/GPIO/flashlight.fap` |
| **Autor** | @xMasterX |
| **Version** | `1.3` |
| **Offizieller Katalog** | [Veröffentlicht von UFW](https://lab.flipper.net/apps/flashlight) |

## Verwendung

- Schließe eine externe LED zwischen Flipper-Pin 7 (`C3`) für `+` und einem `GND`-Pin an.
- Öffne `Apps → GPIO → Flashlight` und drücke `OK`, um 3,3V auf Pin 7 (`C3`) auszugeben; die Spannung bleibt nach dem Beenden der App aktiv.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/xMasterX/flipper-flashlight)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-flashlight)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/flashlight)
- [← Alle Pack-Apps](/de/apps/pack/)
