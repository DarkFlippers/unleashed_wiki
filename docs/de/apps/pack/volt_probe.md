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

- Öffne `Apps → GPIO → Testers → Volt Probe` und lies zuerst `Wiring & Safety` (ADC unterstützt direkt 0–2,048V oder x6/x11 über externen Spannungsteiler).
- Wähle `Voltmeter` zur Spannungsmessung, `Fuse Tester` zur Spannungsprüfung (kein Ohmmeter) oder `Power Probe` für 5V/3.3V/PB2-Ausgabe.

## Pack-Hinweise

GPIO-Voltmeter (0–2,048 V direkt, x6/x11-Teiler), Sicherungstester & 5V/3,3V/PB2-Spannungsprüfer + Beenden-, ADC/GPIO- & UI-Fixes.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/Leeak82/Volt-Probe)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/volt_probe)
- [← Alle Pack-Apps](/de/apps/pack/)
