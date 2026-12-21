---
title: "Sub-GHz Bruteforcer"
description: "Sub-GHz-BruteForcer aus der Unleashed-Firmware."
pack: base
category: "Sub-GHz"
appid: "subghz_bruteforcer"
lastUpdated: false
original: ["https://github.com/derskythe/flipperzero-subbrute", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subbrute"]
---
# Sub-GHz Bruteforcer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_bruteforcer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Sub-GHz-BruteForcer aus der Unleashed-Firmware.

![Sub-GHz Bruteforcer-Screenshot auf dem Flipper Zero](/pack/screens/subghz_bruteforcer.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | Sub-GHz |
| **SD-Pfad** | `/ext/apps/Sub-GHz/subghz_bruteforcer.fap` |
| **Autor** | @derskythe & xMasterX |
| **Version** | `4.3` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/derskythe/flipperzero-subbrute" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Sub-GHz → Sub-GHz Bruteforcer`, wähle Protokoll/Frequenz mit `Up`/`Down` (Standard CAME 12-Bit 433 MHz) und starte mit `OK`.
- Passe die Wiederholungen pro Code mit `Left`/`Right` an (Standard 3; höhere Werte helfen bei trägen Empfängern, verlangsamen aber den Durchlauf).
- Unterstützt CAME, NICE, Ansonic, Holtek HT12X, Chamberlain, Linear und UNILARM (DIP-Kombinationen) sowie `TimeDelay`, `Repeats`, `Te`, `PT2262Code` und `Show Extra`.
- Speichere gefundene Codes als `.sub`-Dateien in `/ext/subghz`; drücke `Back` zum Beenden.

## Pack-Hinweise

Original von Ganapati & xMasterX.

## Ausführliche Anleitung

- [Vollständige Wiki-Anleitung für diese App lesen](/de/subghz/bruteforce)

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/derskythe/flipperzero-subbrute)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subbrute)
- [← Alle Pack-Apps](/de/apps/pack/)
