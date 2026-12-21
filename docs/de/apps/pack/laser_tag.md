---
title: "Laser Tag"
description: "Laser-Tag-Spiel für den Flipper Zero."
pack: extra
category: "Games"
appid: "laser_tag"
lastUpdated: false
original: ["https://github.com/RocketGod-Git/Flipper-Zero-Laser-Tag", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/laser_tag_game"]
---
# Laser Tag

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/laser_tag.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Spiele / Arcade</span>
</div>

Laser-Tag-Spiel für den Flipper Zero.

![Laser Tag-Screenshot auf dem Flipper Zero](/pack/screens/laser_tag.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Spiele |
| **Unterordner** | `Arcade` |
| **SD-Pfad** | `/ext/apps/Games/Arcade/laser_tag.fap` |
| **Autor** | @RocketGod-git & @jamisonderek |
| **Version** | `2.3` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/laser_tag) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/RocketGod-Git/Flipper-Zero-Laser-Tag" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Games → Arcade → Laser Tag` auf allen teilnehmenden Flippern und wähle mit `Left`/`Right` Team Rot oder Blau.
- Ziele mit dem IR-Transceiver auf Gegner, schieße mit `OK`, lade bei leerem Magazin mit `Down` nach und beende mit `Back`.
- Stecke jederzeit mitten im Spiel einen externen GPIO-IR-Blaster (z. B. Rabbit Labs Masta-Blasta an `5V` Pin 1 / `A7` Pin 2) auf oder ab, um die Waffe zu wechseln.
- Scanne `T5577`/`EM4100`-RFID-Munitions-Power-ups: `13 37 00 FD 0A` (universal), `13 37 A1 FD 0A` (Rot) oder `13 37 B2 FD 0A` (Blau) – das letzte Byte bestimmt die Nachfüllmenge.

## Pack-Hinweise

Funktioniert über Infrarot.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/RocketGod-Git/Flipper-Zero-Laser-Tag)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/laser_tag_game)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/laser_tag)
- [← Alle Pack-Apps](/de/apps/pack/)
