---
title: "Pinball0"
description: "Spielbarer Tisch-Flipper mit Flipperfingern, Bumpern und Highscore-Anzeige."
pack: extra
category: "Games"
appid: "pinball0"
lastUpdated: false
original: ["https://github.com/rdefeo/pinball0", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pinball0"]
---
# Pinball0

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pinball0.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Spiele / Arcade</span>
</div>

Spielbarer Tisch-Flipper mit Flipperfingern, Bumpern und Highscore-Anzeige.

![Pinball0-Screenshot auf dem Flipper Zero](/pack/screens/pinball0.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Spiele |
| **Unterordner** | `Arcade` |
| **SD-Pfad** | `/ext/apps/Games/Arcade/pinball0.fap` |
| **Autor** | Roberto De Feo |
| **Version** | `0.5.2` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/pinball0) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/rdefeo/pinball0" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Games → Arcade → Pinball0` und wähle einen Tisch (Standard- und eigene JSON-Tische liegen in `/apps_assets/pinball0/tables`).
- Steuerung: `OK` schießt die Kugel ab, `Left`/`Right` betätigen die Flipperfinger, `Back` geht ins Menü oder beendet, und `Up` stößt den Tisch an (max. 1×/Sek.; der 3. Stoß löst bei aktivem `tilt_detect` Tilt und Kugelverlust aus).
- Wähle `SETTINGS` (letzter Eintrag in der Tischliste), um Sound, LED, Vibration und Debug-Modus umzuschalten (`Up`/`Down` navigieren, `OK` umschalten; gespeichert in `/data/.pinball0.conf`).
- Das Menü beendet sich nach ca. 2 Minuten Inaktivität automatisch zum Stromsparen.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/rdefeo/pinball0)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pinball0)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/pinball0)
- [← Alle Pack-Apps](/de/apps/pack/)
