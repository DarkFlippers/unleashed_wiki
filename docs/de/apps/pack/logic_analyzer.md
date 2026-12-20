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

- Verbinde bis zu 8 Digitalkanäle (`C0` als Kanal 0, `C1` als Kanal 1 bis `A7` als Kanal 7) und schließe den Flipper per USB an deinen Computer an.
- Öffne `Apps → GPIO → Testers → Logic Analyzer` und füge in PulseView ein `Openbench Logic Sniffer (ols)`-Gerät am zweiten seriellen Flipper-Port hinzu.
- Starte eine Einmalaufnahme (bis zu 16.384 Samples) in PulseView; öffne das Aufnahmefenster bei Bedarf zwischen Durchläufen neu.

## Pack-Hinweise

Nutzungshinweise.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/g3gg0/flipper-logic_analyzer)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/logic_analyzer)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/logic_analyzer)
- [← Alle Pack-Apps](/de/apps/pack/)
