---
title: "[W5500] Ethernet"
description: "Teste deine Ethernet-Verbindung mit einem W5500-Modul und dem Flipper."
pack: extra
category: "GPIO"
appid: "eth_troubleshooter"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/eth_troubleshooter"]
---
# [W5500] Ethernet

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/eth_troubleshooter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Teste deine Ethernet-Verbindung mit einem W5500-Modul und dem Flipper.

![[W5500] Ethernet-Screenshot auf dem Flipper Zero](/pack/screens/eth_troubleshooter.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Testers` |
| **SD-Pfad** | `/ext/apps/GPIO/Testers/eth_troubleshooter.fap` |
| **Autor** | @karasevia & @arag0re & @xMasterX |
| **Version** | `1.2` |
| **Offizieller Katalog** | [Veröffentlicht von UFW](https://lab.flipper.net/apps/eth_troubleshooter) |

## Verwendung

- Verbinde ein W5500-Lite-Modul mit GPIO: MOSI→`A7`(2), MISO→`A6`(3), CS→`A4`(4), SCK→`B3`(5), RST→`C3`(7), 3V3→Pin 9, GND→Pin 8/11.
- Stecke ein RJ45-Kabel ein und öffne `Apps → GPIO → Testers → [W5500] Ethernet`, um die MAC-Adresse zu setzen, eine DHCP-IP abzurufen und Hosts anzupingen.
- Konfiguration und Logs werden als `.txt`-Dateien in `/ext/apps_data/eth_troubleshooter/` gespeichert.

## Pack-Hinweise

mit Fixes von arag0re (weitere Details in der ReadMe) + SPI- und UI-Fixes von @xMasterX.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/xMasterX/all-the-plugins)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/eth_troubleshooter)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/eth_troubleshooter)
- [← Alle Pack-Apps](/de/apps/pack/)
