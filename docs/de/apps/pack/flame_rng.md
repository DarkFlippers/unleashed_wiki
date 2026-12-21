---
title: "Flame RNG"
description: "Zufallszahlengenerator (RNG) zur Nutzung mit Flammen und anderen Infrarotquellen."
pack: extra
category: "Infrared"
appid: "flame_rng"
lastUpdated: false
original: ["https://github.com/OrionW06/Flame-RNG", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flame_rng"]
---
# Flame RNG

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flame_rng.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Infrarot</span>
</div>

Zufallszahlengenerator (RNG) zur Nutzung mit Flammen und anderen Infrarotquellen.

![Flame RNG-Screenshot auf dem Flipper Zero](/pack/screens/flame_rng.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Infrarot |
| **SD-Pfad** | `/ext/apps/Infrared/flame_rng.fap` |
| **Autor** | OrionW06 |
| **Version** | `0.3` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/flame_rng) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/OrionW06/Flame-RNG" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Infrared → Flame RNG` und richte den IR-Empfänger des Flippers auf eine Flamme (z. B. ein Feuerzeug) oder eine andere schwankende IR-Quelle.
- Erfasse IR-Schwankungen über die Bildschirmsteuerung, um Zufallswerte zu erzeugen und unter `/ext/random_gen` zu speichern.
- Nur als Proof-of-Concept gedacht: Die aus einer Flamme gewonnene IR-Entropie reicht für kryptografische oder sicherheitskritische Zwecke nicht aus.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/OrionW06/Flame-RNG)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flame_rng)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/flame_rng)
- [← Alle Pack-Apps](/de/apps/pack/)
