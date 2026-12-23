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

- Öffne `Apps → Sub-GHz → Sub-GHz Bruteforcer`, wähle Protokoll/Frequenz mit `Up`/`Down` (Standard `CAME 12bit 433MHz`, oder ganz unten `BF existing dump`, um 1–2 Bytes deiner eigenen `.sub`-Datei zu durchlaufen), passe die Wiederholungen pro Protokoll mit `Left`/`Right` an und drücke `OK`.
- Auf dem Angriffsbildschirm (im pausierten Zustand): `OK` startet/stoppt, `Left`/`Right` schaltet `-1`/`+1` (halten für `-50`/`+50`), `Down` sendet den aktuellen Code erneut (`Resend`), kurzes `Up` (`Save`) speichert eine `.sub`-Datei in `/ext/subghz` und **halten von `Up`** öffnet das Menü **Extra Settings**.
- Ändere in **Extra Settings** (`Up` im pausierten Zustand halten) Werte mit `Left`/`Right` und drücke `OK` auf `Show Extra`, um alle protokollspezifischen Optionen einzublenden (beim Drücken von `Back` automatisch gespeichert in `/ext/apps_data/subghz_bruteforcer/bruteforcer.settings`):
- `TimeDelay` (`0`–`255` ms, Standard `6`): Pause zwischen gesendeten Codes (kürzer ist schneller, länger hilft bei trägen Empfängern); `Repeats` (`1`–`100`): Aussendungen pro Code (synchronisiert mit `Left`/`Right` in der Hauptliste).
- `Te` (`100`–`600` µs, sichtbar bei Protokollen mit `TE` wie Holtek HT12X, UNILARM, SMC5326, PT2260, PT2262 oder geladenen `.sub`-Dateien mit `TE`): überschreibt die Basis-Pulsdauer bei abweichenden Oszillatoren; `PT2262Code` (nur PT2262: `0001`, `0010`, `0100`, `1000`, `1100`, `0F00`, `00F0`, `F000`, `1001`): wählt den Tasten-/Öffnen-Code nach den 8 DIP-Schaltern.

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
