---
title: "Frequency Analyzer"
description: "Sub-GHz-Frequenzanalysator aus der Unleashed-Firmware mit Unterstützung für externe CC1101-Module."
pack: extra
category: "Sub-GHz"
appid: "freq_analyzer_ext"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/freq_analyzer_ext"]
---
# Frequency Analyzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/freq_analyzer_ext.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Analyzers</span>
</div>

Sub-GHz-Frequenzanalysator aus der Unleashed-Firmware mit Unterstützung für externe CC1101-Module.

![Frequency Analyzer-Screenshot auf dem Flipper Zero](/pack/screens/freq_analyzer_ext.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Sub-GHz |
| **Unterordner** | `Analyzers` |
| **SD-Pfad** | `/ext/apps/Sub-GHz/Analyzers/freq_analyzer_ext.fap` |
| **Autor** | bolknote |
| **Version** | `1.3` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/hangman) |

## Verwendung

- Öffne `Apps → Sub-GHz → Analyzers → Frequency Analyzer` und aktiviere einen Sub-GHz-Sender in der Nähe, um Frequenz und Signalpegel zu messen.
- Optional lässt sich ein externer CC1101 über `SPI (A7 MOSI / A6 MISO / B3 SCK / A4 CS)` und `5V GPIO (pin 1)` anschließen; eigene Listen werden aus `/ext/subghz/assets/setting_user` geladen.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/freq_analyzer_ext)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/hangman)
- [← Alle Pack-Apps](/de/apps/pack/)
