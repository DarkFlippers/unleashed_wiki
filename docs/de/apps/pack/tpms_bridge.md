---
title: "TPMS Bridge"
description: "Liest Reifendrucksensoren (RDKS/TPMS) von Fahrzeugen: 39 Protokolle, Druck, Temperatur, Signal."
pack: extra
category: "Sub-GHz"
appid: "tpms_bridge"
lastUpdated: false
original: ["https://github.com/VishovVladimir/flipper-zero-tpms", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/tpms_bridge"]
---
# TPMS Bridge

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tpms_bridge.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Sensors</span>
</div>

Liest Reifendrucksensoren (RDKS/TPMS) von Fahrzeugen: 39 Protokolle, Druck, Temperatur, Signal.

![TPMS Bridge-Screenshot auf dem Flipper Zero](/pack/screens/tpms_bridge.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Sub-GHz |
| **Unterordner** | `Sensors` |
| **SD-Pfad** | `/ext/apps/Sub-GHz/Sensors/tpms_bridge.fap` |
| **Autor** | Vishov Vladimir |
| **Version** | `1.1` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/tpms_bridge) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/VishovVladimir/flipper-zero-tpms" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Sub-GHz → Sensors → TPMS Bridge`, um 39 Kfz-TPMS-Protokolle gleichzeitig über den CC1101 zu scannen.
- Betrachte erkannte Sensoren samt Signalstärke auf dem Display und öffne jeden Eintrag für Druck, Temperatur und Detailwerte.
- Dekodierte Frames werden zusätzlich als zeilengetrenntes JSON über das USB-CLI für optionale Desktop-Diagramme und CSV-Export gestreamt.
- Hinweis: Jeep/Citroën sowie Schrader 3039/Subaru SMD3MA4 nutzen überlappende Frame-Formate, was den angezeigten Druck skalieren kann.

## Pack-Hinweise

Liest TPMS-Reifendrucksensoren aus.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/VishovVladimir/flipper-zero-tpms)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/tpms_bridge)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/tpms_bridge)
- [← Alle Pack-Apps](/de/apps/pack/)
