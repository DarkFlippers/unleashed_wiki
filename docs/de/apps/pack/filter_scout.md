---
title: "Filter Scout"
description: "Emuliert einen Schlüssel aus einem .nfc-Dump und zeigt an, welche Anti-Klon-Filter der Leser prüft sowie welche Tags diese bestehen. Unterstützt Leser von Vizit (Ultralight EV1) und Iron Logic (MIFARE Classic). „Test tag“ führt die Filter eines Vizit- oder Iron-Logic-Lesers direkt auf einem Tag aus."
pack: base
category: "NFC"
appid: "filter_scout"
lastUpdated: false
original: ["https://github.com/DarkFlippers/filter-scout", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/filter-scout"]
---
# Filter Scout

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/filter_scout.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">NFC / Access</span>
</div>

Emuliert einen Schlüssel aus einem .nfc-Dump und zeigt an, welche Anti-Klon-Filter der Leser prüft sowie welche Tags diese bestehen. Unterstützt Leser von Vizit (Ultralight EV1) und Iron Logic (MIFARE Classic). „Test tag“ führt die Filter eines Vizit- oder Iron-Logic-Lesers direkt auf einem Tag aus.

![Filter Scout-Screenshot auf dem Flipper Zero](/pack/screens/filter_scout.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | NFC |
| **Unterordner** | `Access` |
| **SD-Pfad** | `/ext/apps/NFC/Access/filter_scout.fap` |
| **Autor** | mishamyte |
| **Version** | `1.7` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/DarkFlippers/filter-scout" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → NFC → Access → Filter Scout` und wähle `Scan reader` (mitgelieferter Schlüssel) oder `Advanced scan` (eigener `.nfc`-Dump aus `/ext/nfc`; Ultralight wählt automatisch Vizit, MIFARE Classic wählt Iron Logic).
- Halte den Flipper an einen Vizit- (MIFARE Ultralight EV1) oder Iron-Logic-Gegensprechanlagen-Leser (MIFARE Classic), um zu sehen, welche Anti-Klon-Prüfungen laufen.
- Erkennt Filter wie Vizit `Gen1 backdoor` (`40`), `GET_VERSION` (`60`) Hersteller-Byte-Prüfungen (`34` Mikron vs. `04` NXP) und Page-3-`OTP write test`; drücke `OK` für Details oder `Right` für kompatible Rohlinge.
- Nutze `Test tag`, um Vizit oder Iron Logic auszuwählen und die Filter dieses Lesers gegen einen physischen Tag an der Flipper-Rückseite zu testen.

## Pack-Hinweise

Emuliert einen Schlüssel aus einem .nfc-Dump und zeigt an, welche Anti-Klon-Filter ein Vizit- oder Iron-Logic-Leser darauf anwendet und welche Tags sie bestehen. „Test tag“ prüft ein Tag gegen die Filter eines Vizit- oder Iron-Logic-Lesers.

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/DarkFlippers/filter-scout)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/filter-scout)
- [← Alle Pack-Apps](/de/apps/pack/)
