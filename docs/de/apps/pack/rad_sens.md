---
title: "Radiation Sensor"
description: "Arbeitet mit dem externen RadSens-Modul."
pack: extra
category: "GPIO"
appid: "rad_sens"
lastUpdated: false
original: ["https://github.com/sionyx/flipper_radsens", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_radsens"]
---
# Radiation Sensor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/rad_sens.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Arbeitet mit dem externen RadSens-Modul.

![Radiation Sensor-Screenshot auf dem Flipper Zero](/pack/screens/rad_sens.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Sensors` |
| **SD-Pfad** | `/ext/apps/GPIO/Sensors/rad_sens.fap` |
| **Autor** | @sionyx |
| **Version** | `1.0` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/radsens) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/sionyx/flipper_radsens" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde ein RadSens-Geigerzählrohr-Dosimeter-Modul mit den Flipper-I2C-Pins (`C0` SCL / `C1` SDA) und öffne `Apps → GPIO → Sensors → Radiation Sensor`.
- Drücke `Up`, um einen Vibrationsimpuls pro erkanntem Teilchen umzuschalten, `Right` für den Plot-Modus und `Left` zurück zum Messmodus.
- RadSens zählt Teilchen weiter, solange es mit Strom versorgt ist, und die App behält kumulierte Zählwerte über Neustarts hinweg bei.

## Pack-Hinweise

Funktioniert mit dem RadSens-Modul.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/sionyx/flipper_radsens)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_radsens)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/radsens)
- [← Alle Pack-Apps](/de/apps/pack/)
