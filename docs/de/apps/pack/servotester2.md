---
title: "Servo Tester 2"
description: "Nutzt Pin A7 für die Servo-PWM-Ausgabe."
pack: extra
category: "GPIO"
appid: "servotester2"
lastUpdated: false
original: ["https://github.com/mhasbini/ServoTesterApp/tree/master", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ServoTesterApp"]
---
# Servo Tester 2

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/servotester2.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Nutzt Pin A7 für die Servo-PWM-Ausgabe.

![Servo Tester 2-Screenshot auf dem Flipper Zero](/pack/screens/servotester2.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Testers` |
| **SD-Pfad** | `/ext/apps/GPIO/Testers/servotester2.fap` |
| **Autor** | @mhasbini |
| **Version** | `1.0` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/mhasbini/ServoTesterApp/tree/master" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde den PWM-Signal-Pin des Servos mit Flipper `A7` und die Servo-Stromversorgung über gemeinsames `GND` mit dem Flipper.
- Öffne `Apps → GPIO → Testers → Servo Tester 2` und wechsle mit `Up`/`Down` zwischen den Modi `Manual`, `Center` und `Sweep`.
- Im `Manual`-Modus (0°–180°) erhöht `Left` den Winkel um 10° und `Right` verringert ihn um 10°.
- `Center` fährt den Servo auf 90°; `Sweep` wechselt jede Sekunde zwischen 0° und 180°.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/mhasbini/ServoTesterApp/tree/master)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ServoTesterApp)
- [← Alle Pack-Apps](/de/apps/pack/)
