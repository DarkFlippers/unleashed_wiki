---
title: "SSH Runner"
description: "Führt SSH-Befehle und Skripte von der SD-Karte über ein ESP32-S3 + W5500 (LAN/WiFi) Add-on-Board aus."
pack: extra
category: "GPIO"
appid: "ssh_runner"
lastUpdated: false
original: ["https://scx.tw/links", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssh_runner"]
---
# SSH Runner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ssh_runner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Führt SSH-Befehle und Skripte von der SD-Karte über ein ESP32-S3 + W5500 (LAN/WiFi) Add-on-Board aus.

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `ESP32` |
| **SD-Pfad** | `/ext/apps/GPIO/ESP32/ssh_runner.fap` |
| **Autor** | SeanChangX |
| **Version** | `0.3` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

- Verbinde ein ESP32-S3-+-W5500-Add-on-Board (LAN/Wi-Fi) über UART (`TX` 13 / `RX` 14).
- Öffne `Apps → GPIO → ESP32 → SSH Runner`, stelle `Transport`, `Protocol`, `Auth` sowie `Host Key` / `Trusted Keys` ein und wähle `Connect`.
- Speichere Host-`.conf`-Profile und SD-Karten-Skripte in `/ext/apps_data/ssh_runner` oder teste den Durchsatz mit `Link Test 1 MiB`.

## Pack-Hinweise

SSH-Client über LAN oder 2,4-GHz-WLAN mit einem ESP32-S3 + W5500 Add-on-Board – gespeicherte Hosts, Schlüssel-/Passwort-Authentifizierung, Host-Key-Pinning und Skripte auf der SD-Karte.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://scx.tw/links)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssh_runner)
- [← Alle Pack-Apps](/de/apps/pack/)
