---
title: "Wii EC Analyser"
description: "Anwendung zum Testen von Wii-Erweiterungscontrollern."
pack: extra
category: "GPIO"
appid: "wii_ec_anal"
lastUpdated: false
original: ["https://github.com/csBlueChip/FlipperZero_WiiEC", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wii_ec_anal"]
---
# Wii EC Analyser

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wii_ec_anal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Anwendung zum Testen von Wii-Erweiterungscontrollern.

![Wii EC Analyser-Screenshot auf dem Flipper Zero](/pack/screens/wii_ec_anal.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Testers` |
| **SD-Pfad** | `/ext/apps/GPIO/Testers/wii_ec_anal.fap` |
| **Autor** | @csBlueChip |
| **Version** | `1.0` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/csBlueChip/FlipperZero_WiiEC" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde einen Wii Extension Controller (über WiiChuck/Nunchucky) mit Flipper-I2C: `+3V3`→`pin 9`, `SCL`→`C0` (`pin 16`), `SDA`→`C1` (`pin 15`), `GND`→`pin 18`.
- Warnung: WiiChuck/Nunchucky-Adapter haben keinen Verpolungsschutz – prüfe die Pin-Ausrichtung vor dem Anschließen doppelt, um Verpolung zu vermeiden.
- Öffne `Apps → GPIO → Testers → Wii EC Analyser` (Startbildschirm verschwindet per beliebiger Taste oder nach 3,5 s), um offizielle Nunchucks und Classic Controller zu testen und zu kalibrieren.
- Es funktionieren nur Controller mit Encryption-Bypass-Init; drücke im Wartebildschirm `Left` für den Startbildschirm oder `Back` zum Beenden.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/csBlueChip/FlipperZero_WiiEC)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wii_ec_anal)
- [← Alle Pack-Apps](/de/apps/pack/)
