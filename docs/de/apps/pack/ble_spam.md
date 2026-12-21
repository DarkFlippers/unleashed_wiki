---
title: "BLE Spam"
description: "Sendet massenhaft BLE-Advertisements, um störende Pop-ups und Benachrichtigungen auszulösen."
pack: base
category: "Bluetooth"
appid: "ble_spam"
lastUpdated: false
original: ["https://github.com/Next-Flip/Momentum-Apps/tree/dev/ble_spam", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/ble_spam"]
---
# BLE Spam

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ble_spam.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">Bluetooth</span>
</div>

Sendet massenhaft BLE-Advertisements, um störende Pop-ups und Benachrichtigungen auszulösen.

![BLE Spam-Screenshot auf dem Flipper Zero](/pack/screens/ble_spam.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | Bluetooth |
| **SD-Pfad** | `/ext/apps/Bluetooth/ble_spam.fap` |
| **Autor** | @WillyJL @ECTO-1A @Spooks4576 |
| **Version** | `6.6` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

- Öffne `Apps → Bluetooth → BLE Spam` und wähle einen Advertisement-Modus (`Random`, `Custom`, `Bruteforce` oder `Automatic`).
- Passe vor dem Senden Payload-Felder wie `Model Code`, `Device Color`, `Prefix`, `Action Type` und `Flags` an.
- Bearbeite `/ext/apps_data/ble_spam/nameflood.txt` oder `/ext/apps_data/ble_spam/swiftpair.txt`, um eigene Broadcast-Texte festzulegen.

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/Next-Flip/Momentum-Apps/tree/dev/ble_spam)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/ble_spam)
- [← Alle Pack-Apps](/de/apps/pack/)
