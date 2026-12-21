---
title: "Volt Probe"
description: "Voltmeter, Sicherungstester und Spannungsprüfer für den Flipper Zero GPIO. ADC 0–2,048 V direkt, x6/x11 mit externem Spannungsteiler. Der Sicherungstest prüft nur Spannungsanwesenheit, nicht Widerstand (Ohm). Auf echter Hardware getestet."
pack: extra
category: "GPIO"
appid: "volt_probe"
lastUpdated: false
original: ["https://github.com/Leeak82/Volt-Probe", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/volt_probe"]
---
# Volt Probe

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/volt_probe.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Voltmeter, Sicherungstester und Spannungsprüfer für den Flipper Zero GPIO. ADC 0–2,048 V direkt, x6/x11 mit externem Spannungsteiler. Der Sicherungstest prüft nur Spannungsanwesenheit, nicht Widerstand (Ohm). Auf echter Hardware getestet.

![Volt Probe-Screenshot auf dem Flipper Zero](/pack/screens/volt_probe.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Testers` |
| **SD-Pfad** | `/ext/apps/GPIO/Testers/volt_probe.fap` |
| **Autor** | Anthony Lee |
| **Version** | `1.0` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/Leeak82/Volt-Probe" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → GPIO → Testers → Volt Probe` und lies zuerst `Wiring & Safety`; teste an einer bekannten Quelle (z. B. 1,5-V-AA an `x1` `PA7`), bevor du am Fahrzeug misst.
- Wähle in `Voltmeter` mit `Up`/`Down` den Messpin (`PA7`/`2`, `PA6`/`3`, `PA4`/`4`, `PC3`/`7`, `PC1`/`15`, `PC0`/`16`), mit `Left`/`Right` den Messbereich und mit `OK` Hold.
- Messbereiche: `x1` direkt (`0`–`2.048 V`, niemals `3.3 V` an einem Pin überschreiten), `x6` (`10k`+`2k`-Teiler, ~`12.29 V`), `x11` (`10k`+`1k`, ~`22.53 V`).
- Für `Fuse Tester` (Strom AUS, Sicherung isoliert): verbinde `3V3` (`pin 9`) → `1k` → Sicherung → `PA7` (`pin 2`) mit `10k`-Pulldown gegen `GND` (Spannungsprüfung, keine Ohmmessung).
- Nutze `Power Probe` nur für Ausgänge mit geringem Strom (`5V`/`3.3V`/`PB2`; 3,3V-Pins max. 20 mA, nicht geeignet für Motoren/Lampen).

## Pack-Hinweise

GPIO-Voltmeter (0–2,048 V direkt, x6/x11-Teiler), Sicherungstester & 5V/3,3V/PB2-Spannungsprüfer + Beenden-, ADC/GPIO- & UI-Fixes.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/Leeak82/Volt-Probe)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/volt_probe)
- [← Alle Pack-Apps](/de/apps/pack/)
