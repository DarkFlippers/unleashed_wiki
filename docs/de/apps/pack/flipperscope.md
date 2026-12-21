---
title: "Scope"
description: "Oszilloskop-App – Signal mit einer Spannung von 0 V bis 2,5 V an Pin 16/PC0 und Masse an Pin 18/GND anlegen."
pack: extra
category: "GPIO"
appid: "flipperscope"
lastUpdated: false
original: ["https://github.com/anfractuosity/flipperscope", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperscope"]
---
# Scope

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipperscope.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Oszilloskop-App – Signal mit einer Spannung von 0 V bis 2,5 V an Pin 16/PC0 und Masse an Pin 18/GND anlegen.

![Scope-Screenshot auf dem Flipper Zero](/pack/screens/flipperscope.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Testers` |
| **SD-Pfad** | `/ext/apps/GPIO/Testers/flipperscope.fap` |
| **Autor** | anfractuosity |
| **Version** | `0.4` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/flipperscope) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/anfractuosity/flipperscope" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde das Eingangssignal (`0V` bis max. `2.5V`) mit Pin 16 (`PC0`) und Masse mit Pin 18 (`GND`).
- Öffne `Apps → GPIO → Testers → Scope`, konfiguriere `Time period`, `Scale`, `FFT window` und `Measurement` unter `Setup` und wähle dann `Run`.
- Drücke `OK`, um die Live-Kurve zu pausieren/fortzusetzen; misst Frequenz (Hz), Min-/Max-/`Vpp`-Spannung und führt eine FFT-Spektrumanalyse durch.
- Gespeicherte `.dat`-Mitschnitte enthalten rohe vorzeichenlose 16-Bit-Little-Endian-ADC-Samples (`<H`), umrechenbar per `(raw / 2500) * 2.5 V`.

## Pack-Hinweise

furi_bus-Probleme behoben von @xMasterX.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/anfractuosity/flipperscope)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperscope)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/flipperscope)
- [← Alle Pack-Apps](/de/apps/pack/)
