---
title: "LoRA_Terminal"
description: "Sendet und empfängt Nachrichten über ein externes LoRa-UART-Transceivermodul direkt vom Flipper Zero."
pack: extra
category: "GPIO"
appid: "lora_terminal"
lastUpdated: false
original: ["https://github.com/aafksab/LORA-Term", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/LORA_term"]
---
# LoRA_Terminal

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/lora_terminal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / UART</span>
</div>

Sendet und empfängt Nachrichten über ein externes LoRa-UART-Transceivermodul direkt vom Flipper Zero.

![LoRA_Terminal-Screenshot auf dem Flipper Zero](/pack/screens/lora_terminal.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `UART` |
| **SD-Pfad** | `/ext/apps/GPIO/UART/lora_terminal.fap` |
| **Autor** | aafksab |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/aafksab/LORA-Term" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde dein LoRa-UART-Breakout mit Flipper-GPIO: `TX` (Pin 13) → Modul `RX`, `RX` (Pin 14) → Modul `TX` und `GND` (Pin 8 oder 18); vermeide die Versorgung über `3.3V` (Pin 9), da Hot-Plugging dort nicht unterstützt wird.
- Öffne `Apps → GPIO → UART → LoRA_Terminal`, um die Baudrate einzustellen, UART-Log-/Befehlsausgaben zu lesen und Text- oder Schnellbefehle zu senden.
- Nutze die eigene Konsolentastatur zur Befehlseingabe; halte Tasten gedrückt für weitere Symbole.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/aafksab/LORA-Term)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/LORA_term)
- [← Alle Pack-Apps](/de/apps/pack/)
