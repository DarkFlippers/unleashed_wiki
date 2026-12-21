---
title: "VK Thermo"
description: "Liest die Temperatur von deinem VivoKey Thermo oder Temptress über NFC aus. Unterstützt TMP112/117/119-Sensoren, Mehrgeräte-Tracking, Verlauf und Diagrammansichten."
pack: extra
category: "NFC"
appid: "vk_thermo"
lastUpdated: false
original: ["https://github.com/VivoKey/vkthermo-flipper", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vk_thermo"]
---
# VK Thermo

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/vk_thermo.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Liest die Temperatur von deinem VivoKey Thermo oder Temptress über NFC aus. Unterstützt TMP112/117/119-Sensoren, Mehrgeräte-Tracking, Verlauf und Diagrammansichten.

![VK Thermo-Screenshot auf dem Flipper Zero](/pack/screens/vk_thermo.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | NFC |
| **SD-Pfad** | `/ext/apps/NFC/vk_thermo.fap` |
| **Autor** | VivoKey Technologies |
| **Version** | `1.1` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/VivoKey/vkthermo-flipper" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → NFC → VK Thermo` (kontinuierlicher Scan startet automatisch) und halte die NFC-Antenne über ein VivoKey-Thermo- oder Temptress-ISO15693-Implantat.
- Beim Scannen: `Left` öffnet den Graphen, `OK` das Log, `Right` die Einstellungen (`Temp Unit:`, `EH Timeout:`, `Vibro/Haptic:`, `Sound:`, `LED FX:`), `Back` beendet.
- In Log/Graph: `Left`/`Right` wechseln zwischen erfassten UIDs; `OK` halten im Log löscht den Verlauf, kurzes `OK` im Graph schaltet den Vergleichsmodus um.
- Messwerte werden automatisch pro UID nach `/ext/apps_data/vk_thermo/<UID>.csv` exportiert (`timestamp,device_type,celsius,fahrenheit,celsius2,fahrenheit2`).

## Pack-Hinweise

Temperatur von VivoKey-Thermo-Implantaten über ISO15693-NFC auslesen.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/VivoKey/vkthermo-flipper)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vk_thermo)
- [← Alle Pack-Apps](/de/apps/pack/)
