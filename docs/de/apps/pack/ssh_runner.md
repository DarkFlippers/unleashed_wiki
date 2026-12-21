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

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/SeanChangX/flipper-ssh-runner" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde ein ESP32-S3-+-W5500-Add-on (oder Waveshare ESP32-S3-ETH) mit SSH-Runner-Firmware über UART (`TX` Pin 13 / `RX` Pin 14).
- Öffne `Apps → GPIO → ESP32 → SSH Runner` und richte Ethernet oder 2,4-GHz-WLAN (`Transport`, DHCP/statisch), `Auth` und `Host Key`-Pinning (`prompt`/`strict`/`off`) ein.
- Authentifiziere dich per Passwort oder Ed25519-/ECDSA-/RSA-Schlüsseln (auf dem Gerät erzeugt oder von SD) und führe Einzeiler, gespeicherte Befehle oder SD-Skripte aus.
- Speichere Host-`.conf`-Profile und Skripte in `/ext/apps_data/ssh_runner` (oder bearbeite sie über den `sshrunner`-USB-Companion); teste den Durchsatz mit `Link Test 1 MiB`.

## Pack-Hinweise

SSH-Client über LAN oder 2,4-GHz-WLAN mit einem ESP32-S3 + W5500 Add-on-Board – gespeicherte Hosts, Schlüssel-/Passwort-Authentifizierung, Host-Key-Pinning und Skripte auf der SD-Karte.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://scx.tw/links)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssh_runner)
- [← Alle Pack-Apps](/de/apps/pack/)
