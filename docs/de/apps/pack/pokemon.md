---
title: "Pokemon Trade Tool"
description: "Pokémon-Tausch zwischen Flipper Zero und Game Boy, unterstützt nicht-japanische Spiele der Generationen I und II."
pack: extra
category: "GPIO"
appid: "pokemon"
lastUpdated: false
original: ["https://github.com/kbembedded/Flipper-Zero-Game-Boy-Pokemon-Trading", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gb-pokemon-trading"]
---
# Pokemon Trade Tool

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pokemon.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Pokémon-Tausch zwischen Flipper Zero und Game Boy, unterstützt nicht-japanische Spiele der Generationen I und II.

![Pokemon Trade Tool-Screenshot auf dem Flipper Zero](/pack/screens/pokemon.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **SD-Pfad** | `/ext/apps/GPIO/pokemon.fap` |
| **Autor** | Kris Bahnsen, Esteban Fuentealba, ProteanReverie, Darryn Cull |
| **Version** | `[2, 3]` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/pokemon) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/kbembedded/Flipper-Zero-Game-Boy-Pokemon-Trading" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde ein Game-Boy-Color-Linkkabel (oder GB-Link-Modul) mit Flipper-GPIO und weise `SI`/`SO` unter `Select EXT Pinout` zu.
- Öffne `Apps → GPIO → Pokemon Trade Tool` und wähle `Gen I (R/B/Y non-JPN)` oder `Gen II (G/S/C non-JPN)` – tausche NICHT mit japanischen Modulen, da Spielstände beschädigt oder gelöscht werden können.
- Passe Pokémon, Spitzname, Level, Attacken, EV/IV, OT-Name/ID, Gen-I-Typen oder Gen-II-Item, Shiny-Status, Geschlecht, Pokérus und Icognito-Form an.
- Starte `Trade PKMN` (getauschte Pokémon bleiben im Flipper-Speicher, sodass du aussteigen, sie bearbeiten und zurücktauschen kannst) oder starte die Verbindung mit `Reset Connection` neu.

## Pack-Hinweise

Updates von R4g3D.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/kbembedded/Flipper-Zero-Game-Boy-Pokemon-Trading)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gb-pokemon-trading)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/pokemon)
- [← Alle Pack-Apps](/de/apps/pack/)
