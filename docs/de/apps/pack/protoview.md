---
title: "ProtoView"
description: "Werkzeug zum Erkennen, Visualisieren, Bearbeiten und Wiedergeben digitaler Signale."
pack: base
category: "Sub-GHz"
appid: "protoview"
lastUpdated: false
original: ["https://github.com/antirez/protoview", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/protoview"]
---
# ProtoView

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/protoview.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Analyzers</span>
</div>

Werkzeug zum Erkennen, Visualisieren, Bearbeiten und Wiedergeben digitaler Signale.

![ProtoView-Screenshot auf dem Flipper Zero](/pack/screens/protoview.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | Sub-GHz |
| **Unterordner** | `Analyzers` |
| **SD-Pfad** | `/ext/apps/Sub-GHz/Analyzers/protoview.fap` |
| **Autor** | @antirez & (fixes by @xMasterX) |
| **Version** | `1.3` |
| **Offizieller Katalog** | [Veröffentlicht von UFW](https://lab.flipper.net/apps/protoview) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/antirez/protoview" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Sub-GHz → Analyzers → ProtoView`, um rohe Sub-GHz-Impulsfolgen aufzuzeichnen und darzustellen.
- Wechsle mit `Left` und `Right` zwischen Wellenformansicht, Frequenz-/Modulationseinstellungen, Protokolldekodern und Bearbeitungs-/Wiedergabeansichten; `Back` kehrt zum längsten zusammenhängenden Signal zurück.
- Integrierte Dekoder erkennen TPMS-Sensoren (Renault, Toyota, Schrader, Citroën, Ford), Microchip HCS200/300/301 KeeLoq, Oregon-Thermometer v2 und PT2262/SC5262-Fernbedienungen.
- Dekodierte Signale lassen sich in saubere theoretische Pulsbreiten neu berechnen und erneut senden.

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/antirez/protoview)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/protoview)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/protoview)
- [← Alle Pack-Apps](/de/apps/pack/)
