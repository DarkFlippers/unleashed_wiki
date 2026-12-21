---
title: "NFC Stock Manager"
description: "Verwalte Lagerbestände über NFC-Tags."
pack: extra
category: "NFC"
appid: "nfc_stock_manager"
lastUpdated: false
original: ["https://github.com/Endika/flipper-nfc-stock", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_stock"]
---
# NFC Stock Manager

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_stock_manager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Verwalte Lagerbestände über NFC-Tags.

![NFC Stock Manager-Screenshot auf dem Flipper Zero](/pack/screens/nfc_stock_manager.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | NFC |
| **SD-Pfad** | `/ext/apps/NFC/nfc_stock_manager.fap` |
| **Autor** | Endika |
| **Version** | `0.1.7` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/nfc_stock_manager) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/Endika/flipper-nfc-stock" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → NFC → NFC Stock Manager` und wähle `Scan tag`, um einen vorhandenen Artikel per UID zu öffnen (Bestand, Mindestbestand und Lagerort bearbeiten) oder neu anzulegen.
- Durchsuche `Inventory`, um Artikel aufzulisten, mit `Edit` zu ändern oder mit `Delete` zu entfernen, oder starte mit `Reset stock to 0` / `Clear all inventory` neu.
- Verwalte unter `Settings → Select warehouse` über `New database`, `Switch existing` oder `Rename current` `.bin`-Dateien in `/ext/apps_data/nfc_stock_manager` (`default.bin`, `active_db.txt`).
- Führe `Settings → Export CSV` aus, um die aktive Lagerdatenbank als `.csv` zu exportieren.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/Endika/flipper-nfc-stock)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_stock)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/nfc_stock_manager)
- [← Alle Pack-Apps](/de/apps/pack/)
