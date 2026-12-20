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

- Öffne auf dem empfangenden Flipper `Apps → NFC → Flipper Share NFC` und wähle `Receive via NFC`.
- Wähle auf dem sendenden Flipper `Send via NFC`, suche eine Datei aus und drücke `OK`.
- Halte die NFC-Antennen beider Flipper (Ober-/Rückseite) aneinander, bis die MD5-Prüfung abgeschlossen ist; Dateien werden in `/ext/inbox/` gespeichert.

## Bezug & Installation

Im Standard-Build und im e-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_nfc)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share_nfc)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/flipper_share_nfc)
- [← Alle Pack-Apps](/de/apps/pack/)
