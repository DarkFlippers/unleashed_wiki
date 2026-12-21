---
title: "Enhanced Sub-Ghz Chat"
description: "Sendet Textnachrichten über Sub-GHz-Funk an andere Flipper."
pack: extra
category: "Sub-GHz"
appid: "esubghz_chat"
lastUpdated: false
original: ["https://github.com/twisted-pear/esubghz_chat", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/esubghz_chat"]
---
# Enhanced Sub-Ghz Chat

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esubghz_chat.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Sendet Textnachrichten über Sub-GHz-Funk an andere Flipper.

![Enhanced Sub-Ghz Chat-Screenshot auf dem Flipper Zero](/pack/screens/esubghz_chat.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Sub-GHz |
| **SD-Pfad** | `/ext/apps/Sub-GHz/esubghz_chat.fap` |
| **Autor** | @twisted-pear & @xMasterX & more in ReadMe |
| **Version** | `1.6` |
| **Offizieller Katalog** | [Veröffentlicht von UFW](https://lab.flipper.net/apps/esubghz_chat) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/twisted-pear/esubghz_chat" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Sub-GHz → Enhanced Sub-Ghz Chat`, wähle einen Schlüsselmodus (`No encryption`, `Password`, `Hex Key`, `Generate Key` oder `Read Key from NFC`) und gib die Frequenz in `Hz` ein.
- Gib eine Nachricht ein (oder lass das Feld leer, um direkt die Chat-Ansicht zu öffnen); drücke `Back` zum erneuten Tippen und `Right`, um den Hex-Schlüssel anzuzeigen oder per NFC an einen anderen Flipper zu teilen.
- Halte in der Chat-Ansicht `OK` gedrückt, um die Tastatur zu sperren, und drücke dreimal schnell `Back` zum Entsperren (`5V GPIO` Pin 1 für externe RF-Module unterstützt).
- Im Modus `No encryption` ist die App mit dem integrierten CLI-Sub-GHz-Chat des Flippers kompatibel (rohe CLI-Escape-Sequenzen erscheinen dabei im Chat).

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/twisted-pear/esubghz_chat)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/esubghz_chat)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/esubghz_chat)
- [← Alle Pack-Apps](/de/apps/pack/)
