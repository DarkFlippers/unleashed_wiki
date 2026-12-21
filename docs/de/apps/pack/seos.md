---
title: "Seos Compatible"
description: "Seos-kompatibler Leser und Emulator."
pack: extra
category: "NFC"
appid: "seos"
lastUpdated: false
original: ["https://github.com/bettse/seos_compatible", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/seos"]
---
# Seos Compatible

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/seos.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">NFC / Access</span>
</div>

Seos-kompatibler Leser und Emulator.

![Seos Compatible-Screenshot auf dem Flipper Zero](/pack/screens/seos.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | NFC |
| **Unterordner** | `Access` |
| **SD-Pfad** | `/ext/apps/NFC/Access/seos.fap` |
| **Autor** | bettse |
| **Version** | `1.4` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/seos) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/bettse/seos_compatible" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → NFC → Access → Seos Compatible` und wähle `Read NFC`, `Start BLE Reader`, `Saved` oder `Saved (Seader)`.
- Führe `NFC Emulate`, `BLE Emulate Central`, `BLE Emulate Peripheral`, `Write` oder `Inspect` auf einem geladenen Zugangsdatensatz aus.
- Nutzt standardmäßig Null-Schlüssel (`00`) und ADF-OID `030107090000000000`; lege `keys.txt` in `/ext/apps_data/seos/` ab, um eigene Schlüssel automatisch zu laden.
- Lege weitere `*_keys.txt`-Sätze in `/ext/apps_data/seos/` ab und wähle sie über den Key Switcher; Seader-`.txt`-Dateien werden aus `/ext/apps_data/seader` geladen.
- Verbinde für externe Hardware `UART` (`TX` Pin 13 / `RX` Pin 14) oder `LPUART` (`C0` / `C1`) mit `5V`-GPIO (`pin 1`).

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/bettse/seos_compatible)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/seos)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/seos)
- [← Alle Pack-Apps](/de/apps/pack/)
