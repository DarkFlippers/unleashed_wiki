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

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/MatthewKuKanich/CAN_Commander" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde ein ESP32-CAN-Commander-Board (Rabbit Labs Dual-Bus oder DIY ESP32-S3 + `SN65HVD230` für `CAN0` und optional `MCP2517FD`/`MCP2518FD`/`MCP2515` für `CAN1`) über UART (`TX` 13 / `RX` 14) und `5V` (Pin 1).
- Öffne `Apps → GPIO → CAN Commander`, um `CAN0`/`CAN1`-Busse und Filter zu konfigurieren, Live-Dashboards anzuzeigen, OBD-II-Anfragen zu senden oder CAN-Frames wiederzugeben/einzuschleusen (ein aktives Tool gleichzeitig).
- Speichere `.cfg`-Einstellungen, DBC-Dekodierprofile (`.dbcprof`) und Smart-Injection-Profile (`.injprof`) unter `/ext/apps_data/can_commander/`.
- Die ESP32-Firmware stellt dieselben Tools auch über USB-Serial oder ein optionales WLAN-TCP-CLI (standardmäßig aus) bereit.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/MatthewKuKanich/CAN_Commander)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/can_commander)
- [← Alle Pack-Apps](/de/apps/pack/)
