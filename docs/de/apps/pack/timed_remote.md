---
title: "Timed Remote"
description: "Sendet Infrarot-Befehle nach Ablauf einer festgelegten Zeit."
pack: extra
category: "Infrared"
appid: "timed_remote"
lastUpdated: false
original: ["https://github.com/anders-dc/timed-remote", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/timed-remote"]
---
# Timed Remote

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/timed_remote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Infrarot</span>
</div>

Sendet Infrarot-Befehle nach Ablauf einer festgelegten Zeit.

![Timed Remote-Screenshot auf dem Flipper Zero](/pack/screens/timed_remote.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Infrarot |
| **SD-Pfad** | `/ext/apps/Infrared/timed_remote.fap` |
| **Autor** | A. Damsgaard |
| **Version** | `0.1` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/timed_remote) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/anders-dc/timed-remote" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Infrared → Timed Remote` und wähle eine gespeicherte `.ir`-Datei samt Signal aus `/ext/infrared/`.
- Wähle `Countdown` (`HH:MM:SS`-Verzögerung) oder `Scheduled` (bestimmte Uhrzeit) und stelle `Repeat` ein (`Off`, `Unlimited` oder `1`–`99` im Countdown-Modus).
- Wähle `>> Start Timer <<` und halte die IR-LED auf das Zielgerät gerichtet; `Back` bricht jederzeit ab.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/anders-dc/timed-remote)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/timed-remote)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/timed_remote)
- [← Alle Pack-Apps](/de/apps/pack/)
