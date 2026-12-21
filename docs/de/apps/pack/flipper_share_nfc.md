---
title: "Flipper Share NFC"
description: "Direkte Dateiübertragung zwischen Flippern über NFC."
pack: base
category: "NFC"
appid: "flipper_share_nfc"
lastUpdated: false
original: ["https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_nfc", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share_nfc"]
---
# Flipper Share NFC

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_share_nfc.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Direkte Dateiübertragung zwischen Flippern über NFC.

![Flipper Share NFC-Screenshot auf dem Flipper Zero](/pack/screens/flipper_share_nfc.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | NFC |
| **SD-Pfad** | `/ext/apps/NFC/flipper_share_nfc.fap` |
| **Autor** | @lomalkin |
| **Version** | `1.5` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/flipper_share_nfc) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_nfc" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne auf dem empfangenden Flipper `Apps → NFC → Flipper Share NFC` und wähle `Receive via NFC`; wähle auf dem Sender `Send via NFC`, suche eine Datei aus und drücke `OK`.
- Halte die NFC-Antennen (Ober-/Rückseite) beider Flipper aneinander; überträgt mit ca. 7 KB/s über ISO14443-3A (der schnellste Flipper-Share-Transport).
- Unterbrochene Übertragungen werden automatisch fortgesetzt, sobald sich die Antennen wieder berühren; MD5-geprüfte Dateien landen in `/ext/inbox/`.

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_nfc)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share_nfc)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/flipper_share_nfc)
- [← Alle Pack-Apps](/de/apps/pack/)
