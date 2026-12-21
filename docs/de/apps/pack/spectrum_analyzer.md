---
title: "Spectrum Analyzer"
description: "Zeigt ein Spektrogramm an, um HF-Signale in deiner Umgebung visuell darzustellen."
pack: base
category: "Sub-GHz"
appid: "spectrum_analyzer"
lastUpdated: false
original: ["https://github.com/jolcese/flipperzero-firmware/tree/spectrum/applications/spectrum_analyzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/spectrum_analyzer"]
---
# Spectrum Analyzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/spectrum_analyzer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Analyzers</span>
</div>

Zeigt ein Spektrogramm an, um HF-Signale in deiner Umgebung visuell darzustellen.

![Spectrum Analyzer-Screenshot auf dem Flipper Zero](/pack/screens/spectrum_analyzer.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | Sub-GHz |
| **Unterordner** | `Analyzers` |
| **SD-Pfad** | `/ext/apps/Sub-GHz/Analyzers/spectrum_analyzer.fap` |
| **Autor** | @xMasterX & @theY4Kman & @ALEEF02 & @LittleHelper00 (original by @jolcese) |
| **Version** | `1.6` |
| **Offizieller Katalog** | [Veröffentlicht von UFW](https://lab.flipper.net/apps/spectrum_analyzer) |

## Verwendung

- Öffne `Apps → Sub-GHz → Analyzers → Spectrum Analyzer`, um die Live-Amplitude von Sub-GHz-Signalen über die Frequenz darzustellen.
- Wechsle Bänder mit `Left`/`Right`, zoome mit `Up`/`Down`, ändere die Spanbreite mit `OK` und halte `OK` gedrückt, um zwischen `DEFAULT` und `NARROW` (58 kHz) umzuschalten.
- Kurze Bursts lassen sich an der stehenbleibenden `Last:`-Spitzenanzeige ablesen; deine Ansichtseinstellungen werden beim Beenden automatisch gespeichert.

## Pack-Hinweise

Ultra-Narrow-Modus & nicht-fortlaufendes Kanal-Scannen + viele Verbesserungen von @ALEEF02 & @LittleHelper00.

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/jolcese/flipperzero-firmware/tree/spectrum/applications/spectrum_analyzer)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/spectrum_analyzer)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/spectrum_analyzer)
- [← Alle Pack-Apps](/de/apps/pack/)
