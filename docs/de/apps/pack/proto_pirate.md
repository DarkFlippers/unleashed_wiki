---
title: "ProtoPirate"
description: "Dekodiert Funkschlüssel-Signale von Fahrzeugen über Sub-GHz."
pack: base
category: "Sub-GHz"
appid: "proto_pirate"
lastUpdated: false
original: ["https://github.com/RocketGod-git/ProtoPirate", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/protopirate"]
---
# ProtoPirate

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/proto_pirate.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Dekodiert Funkschlüssel-Signale von Fahrzeugen über Sub-GHz.

![ProtoPirate-Screenshot auf dem Flipper Zero](/pack/screens/proto_pirate.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | Sub-GHz |
| **SD-Pfad** | `/ext/apps/Sub-GHz/proto_pirate.fap` |
| **Autor** | RocketGod |
| **Version** | `4.1` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/RocketGod-git/ProtoPirate" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Sub-GHz → ProtoPirate` und wähle ein AM- oder FM-Empfängerprofil passend zu deinem Fahrzeugschlüssel (unterstützt u. a. Chrysler, Fiat, Ford, Honda, Kia, Mazda, PSA, Renault, Subaru, Suzuki, VW).
- Drücke die Taste des Autoschlüssels nahe am Flipper (interner oder externer CC1101), um Rolling-Code-Frames auf 315 / 433,92 / 434,25 MHz zu dekodieren und zu analysieren.
- Das Senden ist standardmäßig deaktiviert, damit dein Autoschlüssel nicht versehentlich desynchronisiert wird; gespeicherte Mitschnitte liegen unter `/ext/apps_data/proto_pirate/saved`.

## Pack-Hinweise

Analyse-Toolkit für Funkschlüssel, das Schlüssel dekodieren und entschlüsseln kann (keine Emulation).

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/RocketGod-git/ProtoPirate)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/protopirate)
- [← Alle Pack-Apps](/de/apps/pack/)
