---
title: "CAN Commander"
description: "CAN-Bus-Diagnose- und Analyse-Toolkit für externe MCP2515-/CAN-Module: Frames mitschneiden, Nachrichten senden und Busverkehr untersuchen."
pack: extra
category: "GPIO"
appid: "can_commander"
lastUpdated: false
original: ["https://github.com/MatthewKuKanich/CAN_Commander", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/can_commander"]
---
# CAN Commander

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/can_commander.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

CAN-Bus-Diagnose- und Analyse-Toolkit für externe MCP2515-/CAN-Module: Frames mitschneiden, Nachrichten senden und Busverkehr untersuchen.

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **SD-Pfad** | `/ext/apps/GPIO/can_commander.fap` |
| **Autor** | MatthewKuKanich |
| **Version** | `2.3` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

- Verbinde ein externes MCP2515-/CAN-Modul über UART (`TX` 13 / `RX` 14) und bei Bedarf 5V (Pin 1) mit dem Flipper.
- Öffne `Apps → GPIO → CAN Commander`, um `CAN0`/`CAN1`-Einstellungen und Filter festzulegen, Bus-Daten mitzulesen oder eigene Bytes zu senden.
- Verwalte `.cfg`-Profile, DBC-Konfigurationen und Slot-Sets unter `/ext/apps_data/can_commander/`.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/MatthewKuKanich/CAN_Commander)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/can_commander)
- [← Alle Pack-Apps](/de/apps/pack/)
