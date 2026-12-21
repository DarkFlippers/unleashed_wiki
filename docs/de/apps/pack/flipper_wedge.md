---
title: "Flipper Wedge"
description: "Liest RFID-/NFC-Tags aus und tippt deren UIDs per USB oder Bluetooth als HID-Tastatureingabe ein. Unterstützt 5 Scan-Modi und NDEF-Textdatensätze."
pack: extra
category: "Tools"
appid: "flipper_wedge"
lastUpdated: false
original: ["https://github.com/DangerousThings/flipper-wedge", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_wedge"]
---
# Flipper Wedge

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_wedge.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Werkzeuge</span>
</div>

Liest RFID-/NFC-Tags aus und tippt deren UIDs per USB oder Bluetooth als HID-Tastatureingabe ein. Unterstützt 5 Scan-Modi und NDEF-Textdatensätze.

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Werkzeuge |
| **SD-Pfad** | `/ext/apps/Tools/flipper_wedge.fap` |
| **Autor** | Dangerous Things |
| **Version** | `1.1` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/flipper_wedge) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/DangerousThings/flipper-wedge" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Tools → Flipper Wedge`, gehe in `Settings` und wähle `Output:` (USB-HID, Bluetooth via `Pair Bluetooth...` oder gleichzeitige Dual-Ausgabe) sowie das internationale `KB Layout:` (aus `layouts/`).
- Wähle eine der 5 `Start Mode:`-Optionen (`NFC Only`, `RFID Only`, `NDEF Mode`, `NFC + RFID` oder `RFID + NFC`) und halte einen Tag an, um dessen UID oder NDEF-Textdatensatz einzutippen.
- Unterstützt `125 kHz` RFID (EM4100, HID Prox, Indala) und `13.56 MHz` NFC (ISO14443A/B, MIFARE Classic/Ultralight, NTAG, NDEF Typ 2/4/5).
- Konfiguriere `Byte Delimiter:` (Leerzeichen, Doppelpunkt, Bindestrich, keiner), `Append Enter:`, `NDEF Max Len:` (`250`/`500`/`1000`), Vibrationsstärke und `Log to SD:` (`/ext/apps_data/flipper_wedge/scan_log.txt`).

## Pack-Hinweise

NFC-/RFID-Tags lesen und UIDs als HID-Tastatur über USB oder BT eingeben.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/DangerousThings/flipper-wedge)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_wedge)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/flipper_wedge)
- [← Alle Pack-Apps](/de/apps/pack/)
