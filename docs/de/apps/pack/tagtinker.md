---
title: "TagTinker"
description: "Lern- und Analysewerkzeug für elektronische Regaletiketten (ESL) auf eigener Hardware."
pack: extra
category: "Infrared"
appid: "tagtinker"
lastUpdated: false
original: ["https://github.com/i12bp8/TagTinker", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/TagTinker"]
---
# TagTinker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tagtinker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Infrarot</span>
</div>

Lern- und Analysewerkzeug für elektronische Regaletiketten (ESL) auf eigener Hardware.

![TagTinker-Screenshot auf dem Flipper Zero](/pack/screens/tagtinker.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Infrarot |
| **SD-Pfad** | `/ext/apps/Infrared/tagtinker.fap` |
| **Autor** | i12bp8 |
| **Version** | `2.1` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/i12bp8/TagTinker" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Infrared → TagTinker`, um IR-Befehle (`Change Page`, `Diagnostic Page`) oder geditherte `.bmp`-Bilder (über den Web-Image-Preparer) an eigene IR-ESLs zu senden.
- Stelle `Page`, `Duration`/`Forever` und `Repeats` ein und wähle `>> Transmit <<`; konfiguriere `Width`, `Height` und `Color` (`>> Save <<`, gespeichert in `/ext/apps_data/tagtinker`).
- Es funktionieren nur Infrarot-ESLs, die zu den Stellen 13–16 des 17-stelligen Barcodes passen (2,4-GHz-RF-Tags wie VUSION/Hanshow werden nicht unterstützt; `+ Scan NFC` erkennt IR vs. RF nicht).
- Warnung: Viele IR-ESLs speichern Firmware und Adresse im flüchtigen RAM – das Entfernen oder Entladen der Batterie kann den Tag dauerhaft löschen.
- Optional lässt sich ein UART-Companion an `TX` (`pin 13`) / `RX` (`pin 14`) anschließen.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/i12bp8/TagTinker)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/TagTinker)
- [← Alle Pack-Apps](/de/apps/pack/)
