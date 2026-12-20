---
title: "Specter"
description: "Gegenüberwachungs-Scan: erkennt passiv aktive 13,56-MHz-NFC-Leser- und Skimmer-Felder in der Nähe (versteckte POS-Skimmer, manipulierte Türleser) mithilfe des integrierten NFC-Chips."
pack: extra
category: "NFC"
appid: "specter"
lastUpdated: false
original: ["https://github.com/at0m-b0mb/Specter-FlipperZero", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/specter"]
---
# Specter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/specter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Gegenüberwachungs-Scan: erkennt passiv aktive 13,56-MHz-NFC-Leser- und Skimmer-Felder in der Nähe (versteckte POS-Skimmer, manipulierte Türleser) mithilfe des integrierten NFC-Chips.

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | NFC |
| **SD-Pfad** | `/ext/apps/NFC/specter.fap` |
| **Autor** | at0m-b0mb |
| **Version** | `3.1.1` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/specter) |

## Verwendung

- Öffne `Apps → NFC → Specter` und starte `Sweep - find it` zur passiven Erkennung aktiver 13,56-MHz-Felder oder `Fingerprint - type` zur Leser-Klassifizierung.
- Passe `Sensitivity`, `Survey time`, `Meter scale` und Alarmmodi (`Sound`, `Vibrate`, `LED`, `Stealth`) für deinen Scan an.
- Aktiviere `Save findings`, um Funde in `/ext/apps_data/specter/logbook.csv` und `logbook.txt` zu speichern, oder lösche den Verlauf mit `Clear logbook...`.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/at0m-b0mb/Specter-FlipperZero)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/specter)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/specter)
- [← Alle Pack-Apps](/de/apps/pack/)
