---
title: "[MH-Z19] CO2 sensor"
description: "Liest die CO2-Konzentration in Echtzeit (ppm) von einem MH-Z19- / MH-Z19B-Infrarot-Gassensor über UART aus."
pack: extra
category: "GPIO"
appid: "mh_z19"
lastUpdated: false
original: ["https://github.com/meshchaninov/flipper-zero-mh-z19", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mh_z19"]
---
# [MH-Z19] CO2 sensor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mh_z19.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Liest die CO2-Konzentration in Echtzeit (ppm) von einem MH-Z19- / MH-Z19B-Infrarot-Gassensor über UART aus.

![[MH-Z19] CO2 sensor-Screenshot auf dem Flipper Zero](/pack/screens/mh_z19.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Sensors` |
| **SD-Pfad** | `/ext/apps/GPIO/Sensors/mh_z19.fap` |
| **Autor** | meshchaninov |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/mh_z19) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/meshchaninov/flipper-zero-mh-z19" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde einen MH-Z19- oder MH-Z19B-CO2-Sensor mit Flipper-GPIO: `5V` (Pin 1) → `5V`, `GND` (Pin 8) → `GND` und `A6` (Pin 3) → `PWM`.
- Öffne `Apps → GPIO → Sensors → [MH-Z19] CO2 sensor`, um die CO2-Konzentration in Echtzeit in ppm auf dem Display abzulesen.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/meshchaninov/flipper-zero-mh-z19)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mh_z19)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/mh_z19)
- [← Alle Pack-Apps](/de/apps/pack/)
