---
title: "DTMF Dolphin"
description: "DTMF-Wähler (Dual-Tone Multi-Frequency), Bluebox und Redbox."
pack: base
category: "Tools"
appid: "dtmf_dolphin"
lastUpdated: false
original: ["https://github.com/litui/dtmf_dolphin", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/dtmf_dolphin"]
---
# DTMF Dolphin

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dtmf_dolphin.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">Werkzeuge</span>
</div>

DTMF-Wähler (Dual-Tone Multi-Frequency), Bluebox und Redbox.

![DTMF Dolphin-Screenshot auf dem Flipper Zero](/pack/screens/dtmf_dolphin.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | Werkzeuge |
| **SD-Pfad** | `/ext/apps/Tools/dtmf_dolphin.fap` |
| **Autor** | @litui & @xMasterX |
| **Version** | `1.4` |
| **Offizieller Katalog** | [Veröffentlicht von UFW](https://lab.flipper.net/apps/dtmf_dolphin) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/litui/dtmf_dolphin" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Tools → DTMF Dolphin` und wähle `Dialer`, `Bluebox`, `Redbox (US)`/`(UK)`/`(CA)` oder `Misc`.
- Nutze Steuerkreuz und `OK`, um Tonfolgen über den Flipper-Lautsprecher oder GPIO `A6` (Pin 3) abzuspielen.
- Hardware-Hinweis: Der `2600 Hz`-Ton liegt aufgrund von Abtastraten-Grenzen ca. `33 Hz` zu hoch, und der PWM-Summer des Flippers verschlechtert die Sinusreinheit, sodass strenge DTMF-Dekoder Lautsprecherton eventuell nicht erkennen.

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/litui/dtmf_dolphin)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/dtmf_dolphin)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/dtmf_dolphin)
- [← Alle Pack-Apps](/de/apps/pack/)
