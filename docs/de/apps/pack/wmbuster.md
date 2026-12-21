---
title: "wM-Buster"
description: "EU-wM-Bus-Empfänger: T1/C1/T+C/S1, AES-128 Modus 5, OMS DIF/VIF, Herstellertreiber. Nur Empfang (RX-only)."
pack: extra
category: "Sub-GHz"
appid: "wmbuster"
lastUpdated: false
original: ["https://github.com/i12bp8/wmbuster", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wmbuster"]
---
# wM-Buster

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wmbuster.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Sensors</span>
</div>

EU-wM-Bus-Empfänger: T1/C1/T+C/S1, AES-128 Modus 5, OMS DIF/VIF, Herstellertreiber. Nur Empfang (RX-only).

![wM-Buster-Screenshot auf dem Flipper Zero](/pack/screens/wmbuster.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Sub-GHz |
| **Unterordner** | `Sensors` |
| **SD-Pfad** | `/ext/apps/Sub-GHz/Sensors/wmbuster.fap` |
| **Autor** | wm-buster |
| **Version** | `1.0` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/i12bp8/wmbuster" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Sub-GHz → Sensors → wM-Buster`, um passiv auf 868-MHz-EU-Wireless-M-Bus-Verbrauchszähler zu lauschen (rein RX; nur für eigene Zähler verwenden).
- Konfiguriere `Mode` (Standard `T+C` dekodiert T1 und C1, oder `T1`/`C1`/`S1`), `Filter`, `Sort by` und `Module` unter `Settings` und starte dann `Scan`.
- Wähle einen beliebigen Zähler in der RSSI-/Paketliste, um geparste EN-13757-3-Werte, Roh-Hex und Frame-Statistiken anzuzeigen.
- Füge AES-128-Mode-5-Schlüssel unter `Keys` hinzu (oder lege `keys.csv` auf der SD-Karte ab) und aktiviere `Log to SD`, um Telegramme unter `/ext/apps_data/wmbuster/` für `wmbusmeters`/`rtl_433` zu sichern.
- Ein optionaler externer CC1101 wird über `SPI` (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) und `5V` (`pin 1`) angeschlossen.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/i12bp8/wmbuster)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wmbuster)
- [← Alle Pack-Apps](/de/apps/pack/)
