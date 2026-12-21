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

![Specter-Screenshot auf dem Flipper Zero](/pack/screens/specter.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | NFC |
| **SD-Pfad** | `/ext/apps/NFC/specter.fap` |
| **Autor** | at0m-b0mb |
| **Version** | `3.1.1` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/specter) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/at0m-b0mb/Specter-FlipperZero" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → NFC → Specter`, um aktive 13,56-MHz-NFC-Felder passiv ohne eigenes Senden zu erkennen.
- Wähle `Sweep` zum Orten eines Lesers, `Fingerprint` zur Klassifizierung seines Verhaltens, `Site Survey` für einen Raumcheck oder `Watch Mode` zur unbeaufsichtigten Überwachung.
- Passe `Sensitivity`, `Survey time`, `Meter scale` und Alarme (`Sound`, `Vibrate`, `LED`, `Stealth`) an deine Umgebung an.
- Aktiviere `Save findings`, um Funde in `/ext/apps_data/specter/logbook.csv` und `logbook.txt` zu protokollieren, oder leere sie mit `Clear logbook...`.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/at0m-b0mb/Specter-FlipperZero)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/specter)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/specter)
- [← Alle Pack-Apps](/de/apps/pack/)
