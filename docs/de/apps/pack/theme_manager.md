---
title: "Theme Manager"
description: "Verwaltet Delfin-Animations-Themes von der SD-Karte."
pack: extra
category: "Tools"
appid: "theme_manager"
lastUpdated: false
original: ["https://github.com/Hoasker/flipper-theme-manager", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper-theme-manager"]
---
# Theme Manager

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/theme_manager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Werkzeuge</span>
</div>

Verwaltet Delfin-Animations-Themes von der SD-Karte.

![Theme Manager-Screenshot auf dem Flipper Zero](/pack/screens/theme_manager.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Werkzeuge |
| **SD-Pfad** | `/ext/apps/Tools/theme_manager.fap` |
| **Autor** | Hoasker |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/theme_manager) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/Hoasker/flipper-theme-manager" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Lege Theme-Ordner in `/ext/animation_packs/` ab (Pack `[P]` mit `manifest.txt`, Anim Pack `[A]` mit `Anims/` oder Single `[S]` mit `meta.txt` + `frame_*.bm`).
- Öffne `Apps → Tools → Theme Manager`, um animierte Vorschauen, Größe und Validierung zu prüfen (ungültige Packs zeigen `[!P]` und können nicht angewendet werden).
- Drücke auf der Info-Seite eines Themes `Up` zum Favorisieren (`*`), lösche unerwünschte Packs oder wende ein Theme auf `/ext/dolphin/` an.
- Das Anwenden sichert `/ext/dolphin/` automatisch und startet einen 5-Sekunden-Neustart-Countdown (`Later` bricht ab); mit `Restore Previous` stellst du den vorigen Stand wieder her.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/Hoasker/flipper-theme-manager)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper-theme-manager)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/theme_manager)
- [← Alle Pack-Apps](/de/apps/pack/)
