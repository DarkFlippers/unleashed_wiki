---
title: "Cross Remote"
description: "Sendet mehrere Befehle mit einem Klick."
pack: extra
category: "Infrared"
appid: "xremote"
lastUpdated: false
original: ["https://github.com/leedave/flipper-zero-cross-remote", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cross_remote"]
---
# Cross Remote

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/xremote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Infrarot</span>
</div>

Sendet mehrere Befehle mit einem Klick.

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Infrarot |
| **SD-Pfad** | `/ext/apps/Infrared/xremote.fap` |
| **Autor** | Leedave |
| **Version** | `3.5` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

- Öffne `Apps → Infrared → Cross Remote` und wähle `New Command Chain`, um ein mehrstufiges Makro zu erstellen.
- Füge `Infrared`- (`.ir` aus `/ext/infrared`), `SubGhz`- (`.sub`) und `Pause`-Schritte hinzu, passe `Set Timing` an und wähle `Save`.
- Nutze `Run Saved Command` oder `Edit / Delete Command`, um Makros in `/ext/apps_data/xremote` abzuspielen oder zu verwalten.
- Unterstützt 5V-GPIO-Versorgung (`pin 1`) beim Senden über externe IR- oder Sub-GHz-Module.

## Pack-Hinweise

Ein-Klick-Makro-Fernbedienung: sendet mehrere Infrarot-/Sub-GHz-Befehle.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/leedave/flipper-zero-cross-remote)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cross_remote)
- [← Alle Pack-Apps](/de/apps/pack/)
