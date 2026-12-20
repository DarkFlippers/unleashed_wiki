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

- Öffne `Apps → Tools → Flipper Wedge`, wechsle zu `Settings` und wähle `Output:` (USB oder Bluetooth über `Pair Bluetooth...`) sowie `KB Layout:`.
- Wähle einen der 5 Scan-Modi (`Start Mode:`) und halte einen NFC- oder RFID-Tag an den Flipper, um dessen UID oder NDEF-Text als HID-Tastatureingabe einzutippen.
- Passe `Byte Delimiter:`, `Append Enter:`, `NDEF Max Len:` und `Log to SD:` an (Logs liegen in `/ext/apps_data/flipper_wedge/scan_log.txt`, Layouts in `layouts/`).

## Pack-Hinweise

NFC-/RFID-Tags lesen und UIDs als HID-Tastatur über USB oder BT eingeben.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/DangerousThings/flipper-wedge)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_wedge)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/flipper_wedge)
- [← Alle Pack-Apps](/de/apps/pack/)
