---
title: "ServoTester"
description: "Nutzt Pin A7 für die Servo-PWM-Ausgabe. Bietet verschiedene Modi: Manual, Center, Auto."
pack: extra
category: "GPIO"
appid: "servotester"
lastUpdated: false
original: ["https://github.com/spin7ion/flipper-servotester", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/servotester"]
---
# ServoTester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/servotester.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Nutzt Pin A7 für die Servo-PWM-Ausgabe. Bietet verschiedene Modi: Manual, Center, Auto.

![ServoTester-Screenshot auf dem Flipper Zero](/pack/screens/servotester.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Testers` |
| **SD-Pfad** | `/ext/apps/GPIO/Testers/servotester.fap` |
| **Autor** | Alexander Semion |
| **Version** | `1.2` |
| **Offizieller Katalog** | [Veröffentlicht von UFW](https://lab.flipper.net/apps/servotester) |

## Verwendung

- Verbinde die Servo-PWM-Signalleitung mit Flipper-Pin `A7` (und 5V an Pin 1 / GND, wenn ein stromsparender Servo direkt vom Flipper versorgt wird).
- Öffne `Apps → GPIO → Testers → ServoTester` und wechsle zwischen den Modi `Manual`, `Center` und `Auto`, um den Servo zu testen.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/spin7ion/flipper-servotester)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/servotester)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/servotester)
- [← Alle Pack-Apps](/de/apps/pack/)
