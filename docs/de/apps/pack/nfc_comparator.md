---
title: "NFC Comparator"
description: "Werkzeug zum Prüfen, ob eine physische NFC-Karte mit einer gespeicherten digitalen Karte übereinstimmt."
pack: extra
category: "NFC"
appid: "nfc_comparator"
lastUpdated: false
original: ["https://github.com/acegoal07/FlipperZero_NFC_Comparator", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_comparator"]
---
# NFC Comparator

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_comparator.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Werkzeug zum Prüfen, ob eine physische NFC-Karte mit einer gespeicherten digitalen Karte übereinstimmt.

![NFC Comparator-Screenshot auf dem Flipper Zero](/pack/screens/nfc_comparator.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | NFC |
| **SD-Pfad** | `/ext/apps/NFC/nfc_comparator.fap` |
| **Autor** | acegoal07 |
| **Version** | `2.3` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/acegoal07/FlipperZero_NFC_Comparator" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → NFC → NFC Comparator` und wähle `Compare Tools` oder `Finder Tools`.
- Wähle mit `Select NFC Card` eine `.nfc`-Datei aus `/ext/nfc` und starte dann `Start Physical` (prüft UID, UID-Länge, Protokoll) oder `Start Digital` (vergleicht zusätzlich NFC-Daten).
- Nutze `Finder Tools`, um passende gespeicherte `.nfc`-Dateien für eine gescannte physische Karte oder digitale Duplikate zu finden (inkl. Teilübereinstimmungen bei gleicher UID und >80 % Datenübereinstimmung).
- Öffne `Settings`, um `Recursive Search` (standardmäßig aktiv) zum Durchsuchen von Unterordnern unter `/ext/nfc` umzuschalten.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/acegoal07/FlipperZero_NFC_Comparator)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_comparator)
- [← Alle Pack-Apps](/de/apps/pack/)
