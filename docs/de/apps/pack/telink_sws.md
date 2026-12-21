---
title: "Telink SWS"
description: "Telink-SWire-(SWS)-Master: erkennen, RAM/Register auslesen, SPI-Flash dumpen."
pack: extra
category: "GPIO"
appid: "telink_sws"
lastUpdated: false
original: ["https://github.com/ngxson/flipper-telink", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/telink_sws"]
---
# Telink SWS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/telink_sws.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Telink-SWire-(SWS)-Master: erkennen, RAM/Register auslesen, SPI-Flash dumpen.

![Telink SWS-Screenshot auf dem Flipper Zero](/pack/screens/telink_sws.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Programmers` |
| **SD-Pfad** | `/ext/apps/GPIO/Programmers/telink_sws.fap` |
| **Autor** | ngxson |
| **Version** | `0.1` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/telink_sws) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/ngxson/flipper-telink" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde Ziel-`SWS` mit Flipper `C0` (`pin 16`), `C1` (`pin 15`) oder `C3` (`pin 7`), Ziel-`VCC` mit `3V3` (`pin 9`) und `GND` mit `GND`.
- Öffne `Apps → GPIO → Programmers → Telink SWS` und führe `sws help` über das Flipper-CLI aus, um Befehle sowie Pin-/Timing-Status anzuzeigen.
- Initialisiere einen TLSR-Chip mit `sws power on`, `sws pin c0` und `sws act` und identifiziere ihn anschließend mit `sws id` und `sws jedec`.
- Sichere verifizierten SPI-Flash auf die SD-Karte mit Befehlen wie `sws dump 0 0x80000 /ext/fw.bin`.

## Pack-Hinweise

SWire-(SWS)-Master für Telink-TLSR-Chips – erkennen, RAM/Register lesen und SPI-Flash per Bitbang dumpen, gesteuert über den `sws`-CLI-Befehl.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/ngxson/flipper-telink)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/telink_sws)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/telink_sws)
- [← Alle Pack-Apps](/de/apps/pack/)
