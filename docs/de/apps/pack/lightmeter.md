---
title: "Lightmeter"
description: "Belichtungsmesser-App für die Fotografie."
pack: base
category: "GPIO"
appid: "lightmeter"
lastUpdated: false
original: ["https://github.com/oleksiikutuzov/flipperzero-lightmeter", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/lightmeter"]
---
# Lightmeter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/lightmeter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Belichtungsmesser-App für die Fotografie.

![Lightmeter-Screenshot auf dem Flipper Zero](/pack/screens/lightmeter.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Sensors` |
| **SD-Pfad** | `/ext/apps/GPIO/Sensors/lightmeter.fap` |
| **Autor** | Oleksii Kutuzov |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/lightmeter) |

## Verwendung

- Verbinde einen BH1750- oder MAX44009-I2C-Lichtsensor mit `3.3V`, `GND`, `C0` (`SCL`) und `C1` (`SDA`) (Details unter `Help and Pinout`).
- Öffne `Apps → GPIO → Sensors → Lightmeter` und wähle `Sensor`, `I2C address` und `Resolution`.
- Stelle `ISO`, `ND factor` und `Diffusion dome` für Belichtungswerte ein oder aktiviere `Lux meter only` für reine Lux-Messungen.

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/oleksiikutuzov/flipperzero-lightmeter)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/lightmeter)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/lightmeter)
- [← Alle Pack-Apps](/de/apps/pack/)
