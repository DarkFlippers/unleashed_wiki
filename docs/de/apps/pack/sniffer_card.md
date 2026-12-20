---
title: "Sniffer Card"
description: "Liest MIFARE-Classic-Authentifizierungsspuren aus, die eine Super-Sniffer-Karte von einem Leser aufgezeichnet hat, und speichert sie als MFKey32-Nonces für die Schlüsselwiederherstellung mit der MFKey-App."
pack: base
category: "NFC"
appid: "sniffer_card"
lastUpdated: false
original: ["https://github.com/DarkFlippers/super-sniffer-card", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/super-sniffer-card"]
---
# Sniffer Card

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/sniffer_card.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Liest MIFARE-Classic-Authentifizierungsspuren aus, die eine Super-Sniffer-Karte von einem Leser aufgezeichnet hat, und speichert sie als MFKey32-Nonces für die Schlüsselwiederherstellung mit der MFKey-App.

![Sniffer Card-Screenshot auf dem Flipper Zero](/pack/screens/sniffer_card.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | NFC |
| **SD-Pfad** | `/ext/apps/NFC/sniffer_card.fap` |
| **Autor** | mishamyte |
| **Version** | `0.2` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

- Öffne `Apps → NFC → Sniffer Card`, wähle `Set Sniffer UID` und übertrage eine 4- oder 7-Byte-Ziel-UID (vom Tag, `.nfc`-Dump oder manuell) auf eine passende Super-Sniffer-Karte.
- Halte die Sniffer-Karte mindestens zweimal pro Sektor an den Zielleser, um MIFARE-Classic-Authentifizierungsdaten aufzuzeichnen.
- Wähle `Read Sniffer Card`, um die Nonces zur Schlüsselwiederherstellung mit der MFKey-App nach `/ext/nfc/.mfkey32.log` zu schreiben.

## Pack-Hinweise

Liest von einer Super-Sniffer-Karte erfasste MIFARE-Classic-Authentifizierungen aus, übergibt sie als Nonces an MFKey und setzt die UID der Karte.

## Bezug & Installation

Im Standard-Build und im e-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/DarkFlippers/super-sniffer-card)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/super-sniffer-card)
- [← Alle Pack-Apps](/de/apps/pack/)
