---
title: "[YRM100] UHF RFID"
description: "Nutzt das YRM100-Modul für UHF-RFID-Funktionen."
pack: extra
category: "GPIO"
appid: "uhf_rfid"
lastUpdated: false
original: ["https://github.com/frux-c/uhf_rfid", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/uhf_rfid"]
---
# [YRM100] UHF RFID

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uhf_rfid.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

Nutzt das YRM100-Modul für UHF-RFID-Funktionen.

![[YRM100] UHF RFID-Screenshot auf dem Flipper Zero](/pack/screens/uhf_rfid.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `UHF` |
| **SD-Pfad** | `/ext/apps/GPIO/UHF/uhf_rfid.fap` |
| **Autor** | @frux-c |
| **Version** | `1.0` |
| **Offizieller Katalog** | [Veröffentlicht von UFW](https://lab.flipper.net/apps/uhf_rfid) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/frux-c/uhf_rfid" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde ein YRM100-UHF-Modul mit Flipper-UART (`TX` Pin 13 / `RX` Pin 14), `5V` (`pin 1`) und `A7` (`pin 2`).
- Öffne `Apps → GPIO → UHF → [YRM100] UHF RFID` und starte Einzel- oder Multi-Tag-Lesungen (Listenansicht) zur Inspektion von EPC-, TID-, USER- und entsperrtem RFU-Speicher (Bank 00).
- Prüfe `Saved`-Dumps, schreibe EPC-, USER- oder optionale RFU-Bänke (TID ist gesperrt nicht beschreibbar) und konfiguriere `Baudrate`, `Power(DBM)`, `Region` und Frequency Hopping.

## Pack-Hinweise

In Arbeit (WIP) -> (+Icon hinzugefügt von @xMasterX).

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/frux-c/uhf_rfid)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/uhf_rfid)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/uhf_rfid)
- [← Alle Pack-Apps](/de/apps/pack/)
