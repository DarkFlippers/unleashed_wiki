---
title: "RC2014 ColecoVision"
description: "Schnittstelle zu einem RC2014-ColecoVision-Retrocomputer über den GPIO-Header des Flipper Zero."
pack: extra
category: "GPIO"
appid: "coleco"
lastUpdated: false
original: ["https://github.com/ezod/flipperzero-rc2014-coleco", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/rc2014_coleco"]
---
# RC2014 ColecoVision

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/coleco.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Schnittstelle zu einem RC2014-ColecoVision-Retrocomputer über den GPIO-Header des Flipper Zero.

![RC2014 ColecoVision-Screenshot auf dem Flipper Zero](/pack/screens/coleco.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **SD-Pfad** | `/ext/apps/GPIO/coleco.fap` |
| **Autor** | ezod |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/ezod/flipperzero-rc2014-coleco" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Erfordert ein RC2014 mit `TMS9918A`-Grafikkarte, `SN76489`-Soundkarte, einem ColecoVision-Controller-Port-RC2014-Modul (8 Datenleitungen + Moduswahl) und einem Flipper-GPIO-Multiplexer-Board.
- Verbinde das GPIO-Multiplexer-Interface mit der GPIO-Leiste des Flipper Zero (nutzt konfigurierbare GPIO-Pins und `5V` an Pin 1); Standard-ROM-Module mit Paging müssen auf ColecoVision-Portadressen angepasst werden.
- Öffne `Apps → GPIO → RC2014 ColecoVision`, um den Flipper Zero als ColecoVision-Gamecontroller am RC2014 zu nutzen.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/ezod/flipperzero-rc2014-coleco)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/rc2014_coleco)
- [← Alle Pack-Apps](/de/apps/pack/)
