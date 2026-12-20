---
title: "[BMI/LSM] Air Mouse"
description: "Steuere einen Computer-Mauszeiger durch Neigen des Flipper Zero mit einem externen BMI160- oder LSM6DS3-IMU-Sensor über GPIO."
pack: extra
category: "GPIO"
appid: "air_mouse"
lastUpdated: false
original: ["https://github.com/ginkage/FlippAirMouse/", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/airmouse"]
---
# [BMI/LSM] Air Mouse

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/air_mouse.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / VGM</span>
</div>

Steuere einen Computer-Mauszeiger durch Neigen des Flipper Zero mit einem externen BMI160- oder LSM6DS3-IMU-Sensor über GPIO.

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `VGM` |
| **SD-Pfad** | `/ext/apps/GPIO/VGM/air_mouse.fap` |
| **Autor** | ginkage |
| **Version** | `1.4` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/air_mouse) |

## Verwendung

- Verbinde einen externen BMI160- oder LSM6DS3-IMU-Sensor über I2C (`C0` SCL, `C1` SDA, `3.3V`, `GND`) und öffne `Apps → GPIO → VGM → [BMI/LSM] Air Mouse`.
- Führe zuerst `Calibration` aus (gespeichert in `/ext/apps_data/air_mouse/calibration.data`) und wähle dann `Bluetooth` oder `USB`, um den Mauszeiger durch Neigen zu steuern.
- Nutze `Clear Bluetooth Pairings`, wenn du den Flipper mit einem neuen Host koppelst.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/ginkage/FlippAirMouse/)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/airmouse)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/air_mouse)
- [← Alle Pack-Apps](/de/apps/pack/)
