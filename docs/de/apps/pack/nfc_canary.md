---
title: "NFC Canary"
description: "Passiver NFC-Skimming-Detektor: schlägt Alarm, wenn ein Leser das Gerät abfragt."
pack: extra
category: "NFC"
appid: "nfc_canary"
lastUpdated: false
original: ["https://github.com/antitree/nfc_canary", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_canary"]
---
# NFC Canary

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_canary.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Passiver NFC-Skimming-Detektor: schlägt Alarm, wenn ein Leser das Gerät abfragt.

![NFC Canary-Screenshot auf dem Flipper Zero](/pack/screens/nfc_canary.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | NFC |
| **SD-Pfad** | `/ext/apps/NFC/nfc_canary.fap` |
| **Autor** | antitree |
| **Version** | `0.2` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/antitree/nfc_canary" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → NFC → NFC Canary`, um passiv nach aktiven 13,56-MHz-NFC-Lesern zu lauschen (sendet niemals; passive Karten/Tags lösen keinen Alarm aus).
- Drücke beim Start `OK` → `OK`, um den Alarm zu testen, und anschließend `Back` zum Scharfschalten; trage den Flipper danach in Tasche oder Rucksack.
- Teste die Erkennung, indem du ein entsperrtes NFC-fähiges Smartphone an die Rückseite des Flippers hältst.
- Erkannte Leser-Ereignisse werden automatisch in `/ext/apps_data/nfc_canary/events.csv` protokolliert.

## Pack-Hinweise

Passiver NFC-Skimming-Detektor – schlägt Alarm, wenn ein Leser das Gerät abfragt.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/antitree/nfc_canary)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_canary)
- [← Alle Pack-Apps](/de/apps/pack/)
