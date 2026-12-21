---
title: "IR Remote"
description: "Belegt jede Taste des Flipper-Steuerkreuzes mit einer beliebigen Taste einer Infrarot-Fernbedienung – eine alternative Art, den Flipper als Infrarot-Fernbedienung zu nutzen."
pack: extra
category: "Infrared"
appid: "ir_remote"
lastUpdated: false
original: ["https://github.com/Hong5489/ir_remote", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ir_remote"]
---
# IR Remote

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ir_remote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Infrarot</span>
</div>

Belegt jede Taste des Flipper-Steuerkreuzes mit einer beliebigen Taste einer Infrarot-Fernbedienung – eine alternative Art, den Flipper als Infrarot-Fernbedienung zu nutzen.

![IR Remote-Screenshot auf dem Flipper Zero](/pack/screens/ir_remote.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Infrarot |
| **SD-Pfad** | `/ext/apps/Infrared/ir_remote.fap` |
| **Autor** | @Hong5489 & @friebel & @d4ve10 |
| **Version** | `1.0` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/Hong5489/ir_remote" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Lege `.txt`-Zuordnungen in `/ext/infrared/remote` (oder `/ext/ir_remote`) ab: `REMOTE: /ext/infrared/<file>.ir` mit Kurz- (`UP`/`DOWN`/`LEFT`/`RIGHT`/`OK`/`BACK`) und Halte-Signalnamen (`UPHOLD`..`OKHOLD`).
- Ergänze `REPEATSIGNAL: false`, um Wiederholungen beim Halten zu deaktivieren, trenne bis zu 11 Fernbedienungen in einer Datei durch Leerzeilen und wähle optional internes oder externes IR (`5V` Pin 1 unterstützt).
- Öffne `Apps → Infrared → IR Remote`, wähle eine `.txt`-Konfiguration, drücke/halte Tasten zum Senden und halte `Back` zum Beenden gedrückt.

## Pack-Hinweise

Verbesserungen von friebel – Haltefunktion (Hold) und RAW-Unterstützung von d4ve10.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/Hong5489/ir_remote)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ir_remote)
- [← Alle Pack-Apps](/de/apps/pack/)
