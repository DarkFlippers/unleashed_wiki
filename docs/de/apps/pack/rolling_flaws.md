---
title: "Subghz Rolling Flaws"
description: "Rolling-Code-Empfänger (Version 1.5) zum Erlernen und Untersuchen von Schwachstellen in Rolling Codes."
pack: base
category: "Sub-GHz"
appid: "rolling_flaws"
lastUpdated: false
original: ["https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/subghz/apps/rolling-flaws", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/rolling_flaws"]
---
# Subghz Rolling Flaws

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/rolling_flaws.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Rolling-Code-Empfänger (Version 1.5) zum Erlernen und Untersuchen von Schwachstellen in Rolling Codes.

![Subghz Rolling Flaws-Screenshot auf dem Flipper Zero](/pack/screens/rolling_flaws.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | Sub-GHz |
| **SD-Pfad** | `/ext/apps/Sub-GHz/rolling_flaws.fap` |
| **Autor** | CodeAllNight & jamisonderek |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/subghz/apps/rolling-flaws" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Sub-GHz → Subghz Rolling Flaws` (Lern-Simulator für Rolling-Codes) und stelle unter `Config` `Frequency`, `Protocol`, `Replay attack`, `Window [next]` und `Window [future]` ein.
- Wähle `Sync Remote`, um eine Test-Fernbedienung zu koppeln, und teste über `Receive Signals` Replay-, Klon-, Window-Next-, Future- (2 benachbarte Codes), Rollback-, KGB- und ENC00-KeeLoq-Schwachstellen.
- Nutze `Transmit Signal` oder `Reset count to 0` zwischen den Lernszenarien.

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/subghz/apps/rolling-flaws)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/rolling_flaws)
- [← Alle Pack-Apps](/de/apps/pack/)
