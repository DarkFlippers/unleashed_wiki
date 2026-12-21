---
title: "SaFlip"
description: "SaFlip-Hospitality-Tool für den Flipper Zero."
pack: extra
category: "NFC"
appid: "saflip"
lastUpdated: false
original: ["https://github.com/aaronjamt/saflip", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/saflip"]
---
# SaFlip

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/saflip.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">NFC / Access</span>
</div>

SaFlip-Hospitality-Tool für den Flipper Zero.

![SaFlip-Screenshot auf dem Flipper Zero](/pack/screens/saflip.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | NFC |
| **Unterordner** | `Access` |
| **SD-Pfad** | `/ext/apps/NFC/Access/saflip.fap` |
| **Autor** | Aaronjamt |
| **Version** | `0.1` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/aaronjamt/saflip" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → NFC → Access → SaFlip`, um mit MIFARE-Classic-(MFC-)Saflok-Ausweisen und -Schlössern zu arbeiten (`Read Card`, `Create` oder `Saved`-`.nfc`-Dateien).
- Prüfe oder bearbeite Basic-Access-Daten, variable Schlüssel, UID (`Edit`, `Change UID`, `Info`) oder lies Schloss-/Karten-Protokolleinträge in Echtzeit aus.
- Nutze `Emulate`, `Write`, `Save` oder `Save as NFC` (nach `/ext/nfc`); beachte, dass `Write` automatisch für die vorgehaltene Karte formatiert (ignoriert den Kartentyp aus `Edit`/`Create`) und die `Optional Function` variabler Schlüssel ungetestet ist.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/aaronjamt/saflip)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/saflip)
- [← Alle Pack-Apps](/de/apps/pack/)
