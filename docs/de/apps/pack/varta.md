---
title: "Varta"
description: "Anwendung für die Arbeit mit Varta-M-Schlüsseln und -Lesern."
pack: base
category: "RFID"
appid: "varta"
lastUpdated: false
original: ["https://github.com/DarkFlippers/varta", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/varta"]
---
# Varta

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/varta.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Anwendung für die Arbeit mit Varta-M-Schlüsseln und -Lesern.

![Varta-Screenshot auf dem Flipper Zero](/pack/screens/varta.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | RFID |
| **SD-Pfad** | `/ext/apps/RFID/varta.fap` |
| **Autor** | mishamyte |
| **Version** | `1.1` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/DarkFlippers/varta" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → RFID → Varta` und wähle `Read` mit einem Varta-M-Transponder (`АКД-2020М`) an der Flipper-Rückseite, um ID und versteckte Kopierschutzmarkierung zu prüfen.
- Das Auslesen meldet `Genuine key`, `Unprotected clone` (einfache EM4100-Kopie, die keine Türen öffnet), `Not a Varta key` oder `Not an EM4100`.
- Nutze `Add Manually`, um einen vollständigen funktionsfähigen Schlüssel allein aus der aufgedruckten ID-Nummer nachzubauen.
- Starte `Emulate` zum Öffnen kompatibler Gegensprechanlagen, `Info` zur Feldinspektion oder `Save T5577 Dump` zum Speichern eines `.rfid`-Dumps in `/ext/lfrfid`.

## Pack-Hinweise

Gegensprechanlagen-Schlüssel des Typs Варта-М (Varta-M) lesen, identifizieren und emulieren, einen funktionierenden Schlüssel aus der Nummer auf dem Anhänger rekonstruieren und prüfen, was ein Leser abfragt.

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/DarkFlippers/varta)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/varta)
- [← Alle Pack-Apps](/de/apps/pack/)
