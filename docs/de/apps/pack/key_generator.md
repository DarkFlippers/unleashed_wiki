---
title: "EM4100 Key generator"
description: "Erzeugt EM4100-Schlüssellisten aus einer ausgewählten RFID-Schlüsseldatei für die RFID-Fuzzer-App."
pack: extra
category: "RFID"
appid: "key_generator"
lastUpdated: false
original: ["https://github.com/Milk-Cool/fz-em4100-generator", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/fz-em4100-generator"]
---
# EM4100 Key generator

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/key_generator.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Erzeugt EM4100-Schlüssellisten aus einer ausgewählten RFID-Schlüsseldatei für die RFID-Fuzzer-App.

![EM4100 Key generator-Screenshot auf dem Flipper Zero](/pack/screens/key_generator.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | RFID |
| **SD-Pfad** | `/ext/apps/RFID/key_generator.fap` |
| **Autor** | @Milk-Cool |
| **Version** | `1.1` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/key_generator) |

## Verwendung

- Öffne `Apps → RFID → EM4100 Key generator` und wähle eine vorhandene EM4100-`.rfid`-Schlüsseldatei aus `/ext/lfrfid`.
- Erzeuge die abgeleitete Schlüsselliste, die unter `/ext/rfidfuzzer/generated.txt` für die RFID-Fuzzer-App gespeichert wird.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/Milk-Cool/fz-em4100-generator)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/fz-em4100-generator)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/key_generator)
- [← Alle Pack-Apps](/de/apps/pack/)
