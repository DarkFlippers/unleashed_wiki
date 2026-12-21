---
title: "Restaurant Pager Trigger"
description: "Löst Restaurant-Pager per Brute-Force aus – nützlich, um zu testen, ob die Geräte noch funktionieren."
pack: extra
category: "Sub-GHz"
appid: "meal_pager"
lastUpdated: false
original: ["https://github.com/leedave/flipper-zero-meal-pager", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/meal_pager"]
---
# Restaurant Pager Trigger

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/meal_pager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Löst Restaurant-Pager per Brute-Force aus – nützlich, um zu testen, ob die Geräte noch funktionieren.

![Restaurant Pager Trigger-Screenshot auf dem Flipper Zero](/pack/screens/meal_pager.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Sub-GHz |
| **SD-Pfad** | `/ext/apps/Sub-GHz/meal_pager.fap` |
| **Autor** | leedave |
| **Version** | `1.3` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/leedave/flipper-zero-meal-pager" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Sub-GHz → Restaurant Pager Trigger`; wähle unter `Settings` einen `Pager Type:`, `Signal Repeat` (`1`–`10`; `0` sendet nichts), `First/Last Station` (≤10 empfohlen) und `First/Last Pager` (typisch `0`–`31`).
- Wähle `Send Data`, um Auslösesignale über den Bereich zu senden (`5V`-GPIO Pin 1 für externe RF-Boards unterstützt); gelb blinkende LED = Codes werden erzeugt, lila blinkende LED = Sendevorgang.
- Halte Stations-/Pager-Bereiche klein, damit erzeugte Signale den RAM nicht erschöpfen; App-Daten und `.sub`-Dateien liegen in `/ext/apps_data/meal_pager` und `/ext/subghz`.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/leedave/flipper-zero-meal-pager)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/meal_pager)
- [← Alle Pack-Apps](/de/apps/pack/)
