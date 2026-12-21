---
title: "[J305] Geiger Counter"
description: "Funktioniert mit einer J305-Geigerzählröhre auf einer externen Platine."
pack: extra
category: "GPIO"
appid: "flipper_geiger"
lastUpdated: false
original: ["https://github.com/nmrr/flipperzero-geigercounter", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper_geiger"]
---
# [J305] Geiger Counter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_geiger.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Funktioniert mit einer J305-Geigerzählröhre auf einer externen Platine.

![[J305] Geiger Counter-Screenshot auf dem Flipper Zero](/pack/screens/flipper_geiger.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Sensors` |
| **SD-Pfad** | `/ext/apps/GPIO/Sensors/flipper_geiger.fap` |
| **Autor** | @nmrr |
| **Version** | `1.5` |
| **Offizieller Katalog** | [Veröffentlicht von UFW](https://lab.flipper.net/apps/flipper_geiger) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/nmrr/flipperzero-geigercounter" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde ein externes J305-Geigerzähler-Board mit `5V` (Pin 1), `GND` und Impulseingang `A7` (Pin 2); brücke `A4` mit `A7`, um die App ohne Geiger-Board zu testen.
- Öffne `Apps → GPIO → Sensors → [J305] Geiger Counter` für Live-Zählwerte, automatisch skalierte Graphen und mehrere Zoomstufen; Zeitstempel-Logs werden als `/ext/geiger-*.csv` gespeichert.
- Das J305-Rohr erkennt nur Beta- und Gammastrahlung (keine Alphastrahlung); `Sv`/`Rad`-Werte nutzen einen Gamma-Umrechnungsfaktor von `0.0081` und sind Näherungswerte.

## Pack-Hinweise

Funktioniert mit externem Modul!

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/nmrr/flipperzero-geigercounter)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper_geiger)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/flipper_geiger)
- [← Alle Pack-Apps](/de/apps/pack/)
