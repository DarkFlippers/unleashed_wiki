---
title: "TPMS Reader"
description: "Nutzt Sub-GHz und RFID zum Auslesen oder Aktivieren von TPMS-Sensoren."
pack: extra
category: "Sub-GHz"
appid: "tpms"
lastUpdated: false
original: ["https://github.com/wosk/flipperzero-tpms", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/tpms_receiver"]
---
# TPMS Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tpms.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Sensors</span>
</div>

Nutzt Sub-GHz und RFID zum Auslesen oder Aktivieren von TPMS-Sensoren.

![TPMS Reader-Screenshot auf dem Flipper Zero](/pack/screens/tpms.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Sub-GHz |
| **Unterordner** | `Sensors` |
| **SD-Pfad** | `/ext/apps/Sub-GHz/Sensors/tpms.fap` |
| **Autor** | @wosk |
| **Version** | `2.0` |
| **Offizieller Katalog** | [Veröffentlicht von UFW](https://lab.flipper.net/apps/tpms) |

## Verwendung

- Öffne `Apps → Sub-GHz → Sensors → TPMS Reader`, wähle `Read TPMS` und stelle `Frequency:`, `Hopping:` oder `Modulation:` (FSK/OOK) für den Empfang ein.
- Für ruhende Sensoren wähle `Relearn` (oder `Relearn 125kHz`), halte die Rückseite des Flipper Zero neben das Ventil und drücke `Right` für einen 1-Sekunden-125-kHz-Weckimpuls.
- Nutze `Lock Keyboard` während der Überwachung (`5V GPIO (pin 1)` wird für externe Sub-GHz-Module unterstützt).

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/wosk/flipperzero-tpms)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/tpms_receiver)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/tpms)
- [← Alle Pack-Apps](/de/apps/pack/)
