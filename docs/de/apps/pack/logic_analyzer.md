---
title: "Logic Analyzer"
description: "Nutze den Flipper als Openbench-Logic-Sniffer-(OLS)-Logikanalysator in PulseView."
pack: extra
category: "GPIO"
appid: "logic_analyzer"
lastUpdated: false
original: ["https://github.com/g3gg0/flipper-logic_analyzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/logic_analyzer"]
---
# Logic Analyzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/logic_analyzer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Nutze den Flipper als Openbench-Logic-Sniffer-(OLS)-Logikanalysator in PulseView.

![Logic Analyzer-Screenshot auf dem Flipper Zero](/pack/screens/logic_analyzer.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Testers` |
| **SD-Pfad** | `/ext/apps/GPIO/Testers/logic_analyzer.fap` |
| **Autor** | @g3gg0 |
| **Version** | `1.0` |
| **Offizieller Katalog** | [Veröffentlicht von UFW](https://lab.flipper.net/apps/logic_analyzer) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/g3gg0/flipper-logic_analyzer" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde bis zu 8 digitale Kanäle (`C0` ch0, `C1` ch1, `C3` ch2, `B2` ch3, `B3` ch4, `A4` ch5, `A6` ch6, `A7` ch7) und schließe den Flipper per USB am PC an.
- Öffne `Apps → GPIO → Testers → Logic Analyzer` und füge in PulseView ein `Openbench Logic Sniffer (ols)`-Gerät am zweiten seriellen Port des Flippers hinzu (oder starte `pulseview -d ols:conn=/dev/ttyACM1`).
- Starte eine Einmalaufnahme (bis zu `16,384` Samples, ~100-kHz-Bereich; jeder definierte Trigger löst bei Signalwechsel aus) und schließe/öffne das PulseView-Aufnahmefenster zwischen Durchläufen erneut.

## Pack-Hinweise

Nutzungshinweise.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/g3gg0/flipper-logic_analyzer)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/logic_analyzer)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/logic_analyzer)
- [← Alle Pack-Apps](/de/apps/pack/)
