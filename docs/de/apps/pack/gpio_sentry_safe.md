---
title: "[GPIO] Sentry Safe"
description: "App zur Ausnutzung einer Schwachstelle, um elektronische Tresore von Sentry Safe und Master Lock ohne PIN-Code über UART-Pins zu öffnen."
pack: base
category: "GPIO"
appid: "gpio_sentry_safe"
lastUpdated: false
original: ["https://github.com/H4ckd4ddy/flipperzero-sentry-safe-plugin", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/sentry_safe"]
---
# [GPIO] Sentry Safe

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gpio_sentry_safe.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

App zur Ausnutzung einer Schwachstelle, um elektronische Tresore von Sentry Safe und Master Lock ohne PIN-Code über UART-Pins zu öffnen.

![[GPIO] Sentry Safe-Screenshot auf dem Flipper Zero](/pack/screens/gpio_sentry_safe.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | GPIO |
| **SD-Pfad** | `/ext/apps/GPIO/gpio_sentry_safe.fap` |
| **Autor** | @H4ckd4ddy & @xMasterX (ported to latest firmware) |
| **Version** | `2.0` |
| **Offizieller Katalog** | [Veröffentlicht von UFW](https://lab.flipper.net/apps/gpio_sentry_safe) |

## Verwendung

- Öffne `Apps → GPIO → [GPIO] Sentry Safe` und halte `OK` gedrückt, um die Anschlussanleitung anzuzeigen (Scrollen mit `Up`/`Down`).
- Verbinde die UART-Leitungen des Tresors wie im In-App-Hilfemenü gezeigt mit dem Flipper-GPIO.
- Wähle einen 5-stelligen Code (oder `00000` zum Löschen), stelle `P` (Primary) oder `S` (Secondary) ein und drücke `OK`, um das Entsperr-Payload zu senden.

## Ausführliche Anleitung

- [Vollständige Wiki-Anleitung für diese App lesen](/de/apps/sentry-safe)

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/H4ckd4ddy/flipperzero-sentry-safe-plugin)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/sentry_safe)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/gpio_sentry_safe)
- [← Alle Pack-Apps](/de/apps/pack/)
