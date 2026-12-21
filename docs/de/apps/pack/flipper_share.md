---
title: "Flipper Share"
description: "Direkte Dateiübertragung zwischen Flippern über Sub-GHz."
pack: base
category: "Sub-GHz"
appid: "flipper_share"
lastUpdated: false
original: ["https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share"]
---
# Flipper Share

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_share.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Direkte Dateiübertragung zwischen Flippern über Sub-GHz.

![Flipper Share-Screenshot auf dem Flipper Zero](/pack/screens/flipper_share.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | Sub-GHz |
| **SD-Pfad** | `/ext/apps/Sub-GHz/flipper_share.fap` |
| **Autor** | @lomalkin |
| **Version** | `1.5` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/flipper_share) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne auf dem empfangenden Flipper `Apps → Sub-GHz → Flipper Share` und wähle `Receive`; wähle auf dem Sender `Send`, suche eine Datei aus und drücke `OK`.
- Überträgt beliebige Dateien ohne Zusatzhardware über den internen CC1101 mit ca. 700 B/s per fortsetzbarem, integritätsgeprüftem Protokoll; unterstützt Broadcast für gleichzeitigen Empfang mehrerer Geräte.
- Warte bis zur abgeschlossenen MD5-Prüfung; empfangene Dateien werden in `/ext/inbox/` gespeichert.

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/flipper_share)
- [← Alle Pack-Apps](/de/apps/pack/)
