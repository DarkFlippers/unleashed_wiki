---
title: "NFC Maker"
description: "Erstellt NFC-Dateien für Bluetooth-MAC-Adressen, Kontakte, Links, E-Mails, Telefonnummern, Text und WLANs."
pack: base
category: "NFC"
appid: "nfc_maker"
lastUpdated: false
original: ["https://github.com/Next-Flip/Momentum-Apps/tree/dev/nfc_maker", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nfc_maker"]
---
# NFC Maker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_maker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Erstellt NFC-Dateien für Bluetooth-MAC-Adressen, Kontakte, Links, E-Mails, Telefonnummern, Text und WLANs.

![NFC Maker-Screenshot auf dem Flipper Zero](/pack/screens/nfc_maker.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | NFC |
| **SD-Pfad** | `/ext/apps/NFC/nfc_maker.fap` |
| **Autor** | @WillyJL |
| **Version** | `2.1` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/Next-Flip/Momentum-Apps/tree/dev/nfc_maker" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → NFC → NFC Maker` und wähle eine NDEF-Vorlage (`HTTPS Link`, `Plain URL`, `WiFi Login`, `Contact Vcard`, `Bluetooth MAC`, `Mail Address`, `Text Note` oder `Empty`).
- Wähle einen Ziel-Tag-Typ: `NTAG 203/213/215/216`, `NTAG I2C 1K/2K`, `MIFARE Classic 0.3K/1K/4K` oder `SLIX`/`SLIX-S`/`SLIX-L`/`SLIX2`.
- Fülle die Felder aus (`Open`, `WPA 2 Personal` oder `WPA 2 Enterprise` für WLAN) und speichere die erzeugte `.nfc`-Datei in `/ext/nfc`.
- Emuliere oder schreibe die gespeicherte Datei über `NFC → Saved`; beachte, dass iOS/iPhones einige NDEF-Typen wie `Contact Vcard` und `WiFi Login` nicht unterstützen.

## Pack-Hinweise

Tags mit URLs, WLAN und weiteren Inhalten erstellen.

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/Next-Flip/Momentum-Apps/tree/dev/nfc_maker)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nfc_maker)
- [← Alle Pack-Apps](/de/apps/pack/)
