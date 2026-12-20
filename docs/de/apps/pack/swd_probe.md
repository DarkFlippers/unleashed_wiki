---
title: "SWD Probe"
description: "ARM-SWD-Probe (Single Wire Debug)."
pack: base
category: "GPIO"
appid: "swd_probe"
lastUpdated: false
original: ["https://github.com/g3gg0/flipper-swd_probe", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/swd_probe"]
---
# SWD Probe

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/swd_probe.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

ARM-SWD-Probe (Single Wire Debug).

![SWD Probe-Screenshot auf dem Flipper Zero](/pack/screens/swd_probe.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Programmers` |
| **SD-Pfad** | `/ext/apps/GPIO/Programmers/swd_probe.fap` |
| **Autor** | @g3gg0 & (fixes by @xMasterX) |
| **Version** | `1.4` |
| **Offizieller Katalog** | [Veröffentlicht von UFW](https://lab.flipper.net/apps/swd_probe) |

## Verwendung

- Verbinde Flipper `GND` mit der Zielplatine und schließe zwei Prüfspitzen an zwei beliebige Flipper-GPIO-Pins an.
- Öffne `Apps → GPIO → Programmers → SWD Probe` und taste Testpads ab, bis der Flipper bei einer gültigen SWD-Antwort piept.
- Lies die erkannte SWD-Pinbelegung und das Chip-ID-Register direkt auf dem Display ab.

## Bezug & Installation

Im Standard-Build und im e-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/g3gg0/flipper-swd_probe)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/swd_probe)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/swd_probe)
- [← Alle Pack-Apps](/de/apps/pack/)
