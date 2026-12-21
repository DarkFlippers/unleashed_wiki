---
title: "FM TX"
description: "Experimentelle MP3-Audioübertragung per FM über den CC1101."
pack: extra
category: "Sub-GHz"
appid: "fmtx"
lastUpdated: false
original: ["https://github.com/yo3gnd/fmtx", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fmtx"]
---
# FM TX

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fmtx.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Experimentelle MP3-Audioübertragung per FM über den CC1101.

![FM TX-Screenshot auf dem Flipper Zero](/pack/screens/fmtx.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Sub-GHz |
| **SD-Pfad** | `/ext/apps/Sub-GHz/fmtx.fap` |
| **Autor** | @yo3gnd |
| **Version** | `0.0.10` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/fmtx) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/yo3gnd/fmtx" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Sub-GHz → FM TX`, wähle eine `.mp3`-Datei über `Choose file` oder verbinde per USB, um `48 kHz`-Mono-USB-Audio vom Host zu streamen.
- Stelle `Transmit frequency` unter `Settings` ein und wähle `Start`, um über den internen CC1101 oder einen externen Sender zu funken.
- Stelle ein Handfunkgerät oder Walkie-Talkie auf dieselbe Frequenz zum Mithören ein (Proof-of-Concept-FSK/PDM-FM-Modulation).

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/yo3gnd/fmtx)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fmtx)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/fmtx)
- [← Alle Pack-Apps](/de/apps/pack/)
