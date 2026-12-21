---
title: "NFC Login"
description: "NFC-basierte Desktop-Anmeldung über USB-HID oder BLE-HID."
pack: extra
category: "NFC"
appid: "nfc_login"
lastUpdated: false
original: ["https://github.com/Play2BReal/NFC-Login", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_login"]
---
# NFC Login

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_login.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

NFC-basierte Desktop-Anmeldung über USB-HID oder BLE-HID.

![NFC Login-Screenshot auf dem Flipper Zero](/pack/screens/nfc_login.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | NFC |
| **SD-Pfad** | `/ext/apps/NFC/nfc_login.fap` |
| **Autor** | Play2BReal |
| **Version** | `1.1.3` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/Play2BReal/NFC-Login" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde den Flipper per USB-HID oder BLE-HID mit deinem Computer und öffne `Apps → NFC → NFC Login` (beim ersten Start wird optional eine AES-256-CBC-PIN abgefragt, die an die Secure Enclave deines Flippers gebunden ist).
- Wähle `Add NFC Card` (oder importiere aus `.nfc`), benenne sie, halte den Tag an und vergib ein Passwort; verwalte gespeicherte Einträge unter `List Cards` (gespeichert in `/ext/apps_data/nfc_login`).
- Wähle `Start Scan` und halte einen registrierten Tag an, um das Passwort automatisch einzutippen; drücke `Back` zum Beenden des Scans.
- Wechsle unter `Settings` USB/BLE-Modus, Verzögerungen, Enter-Verhalten, `.kl`-Layouts (`/ext/badusb/assets/layouts`) oder `Active Scan` (`ON` hält das Feld aktiv; `OFF` erfordert `OK` pro Scan).

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/Play2BReal/NFC-Login)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_login)
- [← Alle Pack-Apps](/de/apps/pack/)
