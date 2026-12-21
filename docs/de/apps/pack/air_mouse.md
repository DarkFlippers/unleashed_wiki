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

![[BMI/LSM] Air Mouse-Screenshot auf dem Flipper Zero](/pack/screens/air_mouse.png)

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

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/ginkage/FlippAirMouse" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde eine unterstützte I2C-IMU (`BMI160` an `0x69`, `LSM6DS3` an `0x6A` oder `LSM6DSO` an `0x6B`) mit `C0` (`SCL`), `C1` (`SDA`), `3.3V` und `GND` und öffne `Apps → GPIO → VGM → [BMI/LSM] Air Mouse`.
- Lege den Flipper flach und ruhig hin, starte `Calibration` (2 Sekunden, gespeichert in `/ext/apps_data/air_mouse/calibration.data`) und wähle `USB` oder `Bluetooth` (`Clear Bluetooth Pairings` zum erneuten Koppeln).
- Halte den Flipper mit den Tasten zum Bildschirm gerichtet und bewege ihn in der Luft, um den Mauszeiger zu steuern.
- Steuerung: `Up` für Linksklick, `Down` für Rechtsklick, `OK` für Mittelklick und `Left`/`Right` zum Scrollen.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/ginkage/FlippAirMouse/)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/airmouse)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/air_mouse)
- [← Alle Pack-Apps](/de/apps/pack/)
