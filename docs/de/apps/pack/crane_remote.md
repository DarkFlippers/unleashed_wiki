---
title: "Telecrane Control"
description: "Sendet gefälschte Frames an 2FSK-Kranfernsteuerungen im Telecrane-Stil (848,93 / 850,92 MHz)."
pack: extra
category: "Sub-GHz"
appid: "crane_remote"
lastUpdated: false
original: ["https://github.com/nmatt0/telecrane-contol", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/crane_remote"]
---
# Telecrane Control

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/crane_remote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Sendet gefälschte Frames an 2FSK-Kranfernsteuerungen im Telecrane-Stil (848,93 / 850,92 MHz).

![Telecrane Control-Screenshot auf dem Flipper Zero](/pack/screens/crane_remote.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Sub-GHz |
| **SD-Pfad** | `/ext/apps/Sub-GHz/crane_remote.fap` |
| **Autor** | nmatt0 |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/nmatt0/telecrane-contol" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Sub-GHz → Telecrane Control` und wähle `Sniff RC` (wechselt Kanäle zum Erfassen der Seriennummer einer Live-Fernbedienung), `New RC from Serial` oder `My RCs`.
- Das Seriennummernformat ist `C` + Kanal-Hex-Nibble (`C0`–`CF`) + 6 Dezimalziffern für 3 ID-Bytes (z. B. `C8123456` = ch8); `ch8` (`848.934 MHz`) und `ch9` (`850.918 MHz`) sind per Funk verifiziert (`1.9843 MHz`-Schritte).
- Halte unter `My RCs` `OK` auf einem Befehl (`start`, `stop`, `up`, `down`, `north`, `south`, `east`, `west`, `aux 1-4`) für Hold-to-Talk-2FSK-Sendung gedrückt; beim Loslassen folgt ein kurzer Leerlauf-Nachlauf (außer bei `STOP`).
- Gespeicherte Fernbedienungen liegen in `/ext/apps_data/crane_remote` samt sitzungsbezogenen `debug.log`-Traces; `5V GPIO` (Pin 1) wird für externe RF-Module unterstützt.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/nmatt0/telecrane-contol)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/crane_remote)
- [← Alle Pack-Apps](/de/apps/pack/)
