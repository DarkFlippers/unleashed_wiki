---
title: "Mifare Fuzzer"
description: "Emuliert MIFARE-Classic-Karten mit verschiedenen UIDs, um die Reaktion von Lesern zu prüfen."
pack: extra
category: "NFC"
appid: "mifare_fuzzer"
lastUpdated: false
original: ["https://github.com/spheeere98/mifare_fuzzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/mifare_fuzzer"]
---
# Mifare Fuzzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mifare_fuzzer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Emuliert MIFARE-Classic-Karten mit verschiedenen UIDs, um die Reaktion von Lesern zu prüfen.

![Mifare Fuzzer-Screenshot auf dem Flipper Zero](/pack/screens/mifare_fuzzer.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | NFC |
| **Unterordner** | `MIFARE` |
| **SD-Pfad** | `/ext/apps/NFC/MIFARE/mifare_fuzzer.fap` |
| **Autor** | @spheeere98 @Sil333033 |
| **Version** | `1.5` |
| **Offizieller Katalog** | [Veröffentlicht von UFW](https://lab.flipper.net/apps/mifare_fuzzer) |

## Verwendung

- Öffne `Apps → NFC → MIFARE → Mifare Fuzzer` und wähle `Classic 1k`, `Classic 4k`, `Ultralight` oder `From file` (`.nfc` in `/ext/nfc`).
- Wähle `Test Values`, `Random Values` oder `Load UIDs from file` (`.txt`-Listen in `/ext/mifare_fuzzer`).
- Halte den Flipper an einen Leser, um emulierte UIDs durchzuschalten und die Reaktion des Lesers zu testen.

## Pack-Hinweise

Absturz beim Beenden behoben. / Update!: Auf die neue NFC-API portiert von @Sil333033.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/spheeere98/mifare_fuzzer)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/mifare_fuzzer)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/mifare_fuzzer)
- [← Alle Pack-Apps](/de/apps/pack/)
