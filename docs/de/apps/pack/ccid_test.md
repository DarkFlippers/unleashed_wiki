---
title: "CCID Emu"
description: "Emuliert einen USB-Smartcard-Leser (CCID) mit einer ISO7816-T=0-Karte."
pack: extra
category: "USB"
appid: "ccid_test"
lastUpdated: false
original: ["https://github.com/kidbomb/flipper-ccid-app", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_ccid_app"]
---
# CCID Emu

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ccid_test.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Emuliert einen USB-Smartcard-Leser (CCID) mit einer ISO7816-T=0-Karte.

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | USB |
| **SD-Pfad** | `/ext/apps/USB/ccid_test.fap` |
| **Autor** | Filipe Rodrigues |
| **Version** | `1.0` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/ccid_test) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/kidbomb/flipper-ccid-app" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde den Flipper per USB-C und öffne `Apps → USB → CCID Emu`; er meldet sich als USB-CCID-Smartcard-Leser (`VID 0x076B`, `PID 0x3A21`) mit automatisch eingelegter virtueller ISO7816-`T=0`-Karte (`ATR 3B 00`) an.
- Greife vom Host mit einem PC/SC-Client wie `pcsc_scan` oder `opensc-tool` darauf zu (unter Linux muss `pcscd` laufen; kurze APDUs bis 255 Bytes).
- Wähle `Insert smartcard` oder `Remove smartcard`, um Kartenereignisse zu simulieren, und drücke `Back` zum Beenden und Wiederherstellen des normalen Flipper-USB-Modus.
- Reiner Entwicklungs-/Test-Emulator: beantwortet Test-APDUs, kann keine physischen Smartcards lesen oder klonen, und die USB-Seriell-Konsole ist während der Ausführung nicht verfügbar.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/kidbomb/flipper-ccid-app)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_ccid_app)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/ccid_test)
- [← Alle Pack-Apps](/de/apps/pack/)
