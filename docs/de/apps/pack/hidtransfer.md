---
title: "HID File Transfer"
description: "Client-App im Original-Repository herunterladen."
pack: extra
category: "USB"
appid: "hidtransfer"
lastUpdated: false
original: ["https://github.com/Kavakuo/HID-File-Transfer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/hid_file_transfer"]
---
# HID File Transfer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/hidtransfer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Client-App im Original-Repository herunterladen.

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | USB |
| **SD-Pfad** | `/ext/apps/USB/hidtransfer.fap` |
| **Autor** | Kavakuo |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/Kavakuo/HID-File-Transfer" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Überträgt Dateien über USB-HID (~260 KB/s über 6 Endpunkte) ohne USB-Massenspeicherzugriff; erfordert Windows (PowerShell, niedrige Rechte reichen) oder Linux (Root erforderlich).
- Stufe 1: Öffne einen Texteditor am Host, starte das BadUSB-Payload `HIDMinimalClient` (~3 Min.), speichere und starte das erzeugte PowerShell-/Bash-Skript, entpacke dann die erzeugte `.zip` und führe sie aus.
- Stufe 2: Öffne `Apps → USB → HID File Transfer`, wähle `Send Client`, um `HIDFullClient.zip`/`HIDFullClient.exe.zip` zu übertragen (~60 KB/s), und starte `HIDFullClient` am PC.
- Nutze `Send File` oder `Receive File` (bzw. `Debug Send`/`Debug Receive`), um Dateien mit dem Host auszutauschen.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/Kavakuo/HID-File-Transfer)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/hid_file_transfer)
- [← Alle Pack-Apps](/de/apps/pack/)
