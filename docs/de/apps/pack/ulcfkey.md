---
title: "ULCFKey"
description: "Gefälschte ULC-Karten knacken."
pack: extra
category: "NFC"
appid: "ulcfkey"
lastUpdated: false
original: ["https://github.com/noproto", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ulcfkey"]
---
# ULCFKey

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ulcfkey.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Gefälschte ULC-Karten knacken.

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | NFC |
| **Unterordner** | `MIFARE` |
| **SD-Pfad** | `/ext/apps/NFC/MIFARE/ulcfkey.fap` |
| **Autor** | noproto |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

- Öffne `Apps → NFC → MIFARE → ULCFKey` und halte einen gefälschten MIFARE-Ultralight-C-Tag an die NFC-Antenne des Flipper Zero.
- Arbeite mit `.nfc`-Dumps in `/ext/nfc`; Benutzerschlüssel und Logs werden nach `/ext/nfc/assets/mf_ultralight_c_dict_user.nfc` und `/ext/nfc/.ulcfkey.log` geschrieben.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/noproto)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ulcfkey)
- [← Alle Pack-Apps](/de/apps/pack/)
