---
title: "FDX-B Maker"
description: "Erstellt Dateien im FDX-B-Format für Tier-Mikrochips."
pack: extra
category: "RFID"
appid: "fdxb_maker"
lastUpdated: false
original: ["https://github.com/snowsign/fdxb-maker", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fdxb-maker"]
---
# FDX-B Maker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fdxb_maker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Erstellt Dateien im FDX-B-Format für Tier-Mikrochips.

![FDX-B Maker-Screenshot auf dem Flipper Zero](/pack/screens/fdxb_maker.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | RFID |
| **SD-Pfad** | `/ext/apps/RFID/fdxb_maker.fap` |
| **Autor** | Skye Gibbs |
| **Version** | `1.0` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/fdxb_maker) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/snowsign/fdxb-maker" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → RFID → FDX-B Maker` und wähle `New` oder `Edit`, um ISO-konforme FDX-B-`.rfid`-Dateien in `/ext/lfrfid` zu erstellen oder zu bearbeiten (fertig zum Schreiben auf `T5577`- oder `EM4305`-Chips).
- Stelle `Country Code` (`0`–`999` ISO 3166; `900`–`998` Hersteller, `999` Test; `1000`–`1023` nicht-standard) und den 12-stelligen `National Identification Code` (`0`–`274877906943`) ein.
- Konfiguriere `Animal bit`, `Retagging` (`0`–`7`), `User info` (`0`–`31`), `Visual start digit` (`0`–`7`) und `RUDI bit` (für Standard-FDX-B auf `No` lassen).
- Nutze den 3-Byte-`Data block` für eigene Bytes, `Off` oder den `Temp`-Modus zur Kodierung von Temperaturen von `74°F` bis `125°F`.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/snowsign/fdxb-maker)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fdxb-maker)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/fdxb_maker)
- [← Alle Pack-Apps](/de/apps/pack/)
