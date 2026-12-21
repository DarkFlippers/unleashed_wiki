---
title: "Flipper Share IR"
description: "Direkte Dateiübertragung zwischen Flippern über Infrarot."
pack: base
category: "Infrared"
appid: "flipper_share_ir"
lastUpdated: false
original: ["https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_ir", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share_ir"]
---
# Flipper Share IR

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_share_ir.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">Infrarot</span>
</div>

Direkte Dateiübertragung zwischen Flippern über Infrarot.

![Flipper Share IR-Screenshot auf dem Flipper Zero](/pack/screens/flipper_share_ir.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | Infrarot |
| **SD-Pfad** | `/ext/apps/Infrared/flipper_share_ir.fap` |
| **Autor** | @lomalkin |
| **Version** | `1.5` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/flipper_share_ir) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_ir" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne auf dem empfangenden Flipper `Apps → Infrared → Flipper Share IR` und wähle `Receive via IR`; wähle auf dem Sender `Send via IR`, suche eine Datei aus und drücke `OK`.
- Halte beide oberen IR-Fenster aufeinander ausgerichtet; Übertragungen laufen im Halbduplex mit ca. 130 B/s bis zu ca. 30 m Sichtlinie ohne störendes Umgebungs-IR.
- Nutzt ein fortsetzbares Protokoll mit Timings, die keine Fernseher oder Klimaanlagen auslösen; MD5-geprüfte Dateien landen in `/ext/inbox/`.

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_ir)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share_ir)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/flipper_share_ir)
- [← Alle Pack-Apps](/de/apps/pack/)
