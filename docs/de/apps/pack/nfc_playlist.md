---
title: "NFC Playlist"
description: "Werkzeug zum automatischen Durchlaufen einer Liste von NFC-Karten."
pack: extra
category: "NFC"
appid: "nfc_playlist"
lastUpdated: false
original: ["https://github.com/acegoal07/FlipperZero_NFC_Playlist/tree/main", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_playlist"]
---
# NFC Playlist

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_playlist.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Werkzeug zum automatischen Durchlaufen einer Liste von NFC-Karten.

![NFC Playlist-Screenshot auf dem Flipper Zero](/pack/screens/nfc_playlist.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | NFC |
| **SD-Pfad** | `/ext/apps/NFC/nfc_playlist.fap` |
| **Autor** | @acegoal07 |
| **Version** | `3.4` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/acegoal07/FlipperZero_NFC_Playlist/tree/main" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → NFC → NFC Playlist` und verwalte Listen über `Create Playlist`, `Edit playlist`, `Rename` oder `Delete` (`Add`/`Remove`/`Move` für Einträge).
- Playlist-`.txt`-Dateien enthalten einen `.nfc`-Pfad pro Zeile (z. B. `/ext/nfc/link.nfc`) in `/ext/apps_data/nfc_playlist/playlists` (oder einem anderen SD-Ordner).
- Wähle `Select playlist`, um jede `.nfc`-Karte der Reihe nach automatisch zu emulieren.
- Konfiguriere `Emulate time`, `Delay time`, `LED indicator`, `Skip errors`, `Loop`, `Time controls` und `User controls` (manuelles Überspringen/Zurückspulen) in `Settings` und führe dann `Save settings` aus.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/acegoal07/FlipperZero_NFC_Playlist/tree/main)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_playlist)
- [← Alle Pack-Apps](/de/apps/pack/)
