---
title: "ATM player"
description: "ATM-Musikplayer aus Arduventure."
pack: extra
category: "Media"
appid: "atm"
lastUpdated: false
original: ["https://github.com/apfxtech/FlipperATM", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/FlipperATM"]
---
# ATM player

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/atm.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Medien / Players</span>
</div>

ATM-Musikplayer aus Arduventure.

![ATM player-Screenshot auf dem Flipper Zero](/pack/screens/atm.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Medien |
| **Unterordner** | `Players` |
| **SD-Pfad** | `/ext/apps/Media/Players/atm.fap` |
| **Autor** | @apfxtech |
| **Version** | `1.0` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/apfxtech/FlipperATM" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Media → Players → ATM player`, um 4-Kanal-ATMsynth-Chiptune-Tracks abzuspielen.
- Lege `.atm`-Text-DSL-Tracks in `/ext/apps_assets/ATM/` ab; der Player kompiliert sie beim Laden in ATM-Bytecode.
- Die Track-Syntax nutzt `ATM1`, optional `NAME`, `ENTRY a b c d`, `TRACK ... ENDTRACK` und `END` (mit `#`-Kommentaren, `NOTE 0..63`, `DELAY`, Schleifen, Tempo/Lautstärke/Vibrato und rohen `DB`-Bytes).
- Steuere die Wiedergabe mit Steuerkreuz und `OK` und drücke `Back` zum Beenden.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/apfxtech/FlipperATM)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/FlipperATM)
- [← Alle Pack-Apps](/de/apps/pack/)
