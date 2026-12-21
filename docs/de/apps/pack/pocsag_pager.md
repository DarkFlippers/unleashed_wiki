---
title: "POCSAG Pager"
description: "Empfängt und sendet POCSAG-Nachrichten (512/1200/2400) auf vom CC1101 unterstützten Frequenzen."
pack: base
category: "Sub-GHz"
appid: "pocsag_pager"
lastUpdated: false
original: ["https://github.com/xMasterX/flipper-pager", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/pocsag_pager"]
---
# POCSAG Pager

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pocsag_pager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Empfängt und sendet POCSAG-Nachrichten (512/1200/2400) auf vom CC1101 unterstützten Frequenzen.

![POCSAG Pager-Screenshot auf dem Flipper Zero](/pack/screens/pocsag_pager.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | Sub-GHz |
| **SD-Pfad** | `/ext/apps/Sub-GHz/pocsag_pager.fap` |
| **Autor** | @xMasterX & @Shmuma |
| **Version** | `2.0` |
| **Offizieller Katalog** | [Veröffentlicht von UFW](https://lab.flipper.net/apps/pocsag_pager) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/xMasterX/flipper-pager" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Sub-GHz → POCSAG Pager`, um POCSAG `512`/`1200`/`2400` Baud (2FSK, 9,5 kHz Hub; Standard DAPNET `439.9875 MHz`) zu dekodieren oder `Frequency` und `Hopping` (interner oder externer CC1101) anzupassen.
- Stelle zum Senden `Freq (OK:edit)`, `RIC`, `Speed (baud)`, `Type`, `Polarity` und `Text` ein und wähle `>> Send Message <<`.
- Speichere oder lade `.txt`-Vorlagen in `/ext/apps_data/pocsag_pager/presets` über `Presets (SD)` und `[+] Save Current`.
- Füge eigene RX-Frequenzen hinzu, indem du `/ext/pocsag/settings.txt` mit unkommentierten 9-stelligen Zeilen wie `Frequency: 433000000` anlegst (werden am Ende der Frequenzauswahl angehängt).

## Pack-Hinweise

Verbesserter Decoder von htotoo.

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/xMasterX/flipper-pager)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/pocsag_pager)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/pocsag_pager)
- [← Alle Pack-Apps](/de/apps/pack/)
