---
title: "MQ-3 Alcometer"
description: "Alkoholtester mit MQ-3-Sensor, dynamischer Nullpunktkalibrierung und Alkoholpegel-Skala."
pack: extra
category: "GPIO"
appid: "alcohol_sensor"
lastUpdated: false
original: ["https://github.com/serjantlk/MQ-3-Alcometer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mq3_alcometer"]
---
# MQ-3 Alcometer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/alcohol_sensor.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Alkoholtester mit MQ-3-Sensor, dynamischer Nullpunktkalibrierung und Alkoholpegel-Skala.

![MQ-3 Alcometer-Screenshot auf dem Flipper Zero](/pack/screens/alcohol_sensor.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Sensors` |
| **SD-Pfad** | `/ext/apps/GPIO/Sensors/alcohol_sensor.fap` |
| **Autor** | Serjantlk |
| **Version** | `1.0.0` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/serjantlk/MQ-3-Alcometer" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde ein MQ-3-Modul: `VCC` → Pin 1 (`5V`), `GND` → Pin 8 (`GND`), `HEATER` → `A7` (Pin 2), `AOUT` → `C3` (Pin 7, ADC; nutze einen Spannungsteiler, damit `AOUT` niemals `2.048V` überschreitet).
- Öffne `Apps → GPIO → Sensors → MQ-3 Alcometer`, drücke `OK` für die 30-sekündige Aufwärmphase mit automatischer Nullkalibrierung, drücke erneut `OK` und puste während der 10-sekündigen Messung.
- Die Ergebnisse zeigen die Spitzenkonzentration, eine 5-stufige Skala (`Sober` bis `Critical`) und die geschätzte Ausnüchterungszeit; die Heizung schaltet nach 60 s Inaktivität automatisch ab.
- Steuerung: `OK` startet einen neuen Test, `Back` kehrt zurück/beendet, `Left` öffnet das Messprotokoll (`Up`/`Down` scrollen, `OK` löscht nach Bestätigung).
- Messwerte werden an `/ext/apps_data/alcohol_sensor/measuring.log` im Format `DD.MM.YY HH:MM - X.XXX mg/l` angehängt.

## Pack-Hinweise

Alkoholtester, funktioniert mit externem MQ-3-Alkoholsensormodul.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/serjantlk/MQ-3-Alcometer)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mq3_alcometer)
- [← Alle Pack-Apps](/de/apps/pack/)
