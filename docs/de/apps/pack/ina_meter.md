---
title: "[INA2xx] INA Meter"
description: "Anwendung zum Auslesen von TI-INAxxx-Sensoren."
pack: extra
category: "GPIO"
appid: "ina_meter"
lastUpdated: false
original: ["https://github.com/cepetr/flipper-tina", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper-tina"]
---
# [INA2xx] INA Meter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ina_meter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Anwendung zum Auslesen von TI-INAxxx-Sensoren.

![[INA2xx] INA Meter-Screenshot auf dem Flipper Zero](/pack/screens/ina_meter.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Sensors` |
| **SD-Pfad** | `/ext/apps/GPIO/Sensors/ina_meter.fap` |
| **Autor** | cepetr |
| **Version** | `0.8` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/ina_meter) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/cepetr/flipper-tina" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde einen TI-`INA219`-, `INA226`- oder `INA228`-I2C-Sensor mit `C0` (`SCL`, Pin 16) und `C1` (`SDA`, Pin 15) (Details unter `Wiring info` in der App).
- Öffne `Apps → GPIO → Sensors → [INA2xx] INA Meter`; drücke `Left` für Einstellungen (`Sensor Type`, `I2C Address`, `Shunt`, `V/I Precision`, `Averaging` in `/ext/apps_data/ina_meter/config.ini`) und `Back` für die Messanzeige.
- Halte auf der Messanzeige `Down` gedrückt, um schnell zwischen zwei Shunt-Widerstandswerten umzuschalten, ohne die Einstellungen erneut zu öffnen.
- Wähle die Präzisionsstufen `Low`/`Medium`/`High`/`Max` (`Averaging` `256`/`1024` auf INA226/INA228) und zeichne CSV-Logs mit Zeitstempel in `/ext/apps_data/ina_meter/logs/` auf.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/cepetr/flipper-tina)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper-tina)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/ina_meter)
- [← Alle Pack-Apps](/de/apps/pack/)
