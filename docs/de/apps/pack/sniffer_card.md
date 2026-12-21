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

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/DarkFlippers/super-sniffer-card" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → NFC → Sniffer Card` und wähle `Set Sniffer UID`, um eine Ziel-UID von einem Tag, einem gespeicherten `.nfc`-Dump oder per manueller Eingabe zu laden.
- Halte eine passende 4-Byte- oder 7-Byte-Super-Sniffer-Karte an den Flipper, um die UID zu schreiben und zu verifizieren (jede Karte akzeptiert nur ihre physische UID-Länge).
- Halte die Sniffer-Karte mindestens zweimal pro Sektor an den Ziel-MIFARE-Classic-Leser, um Authentifizierungs-Nonces mitzuschneiden.
- Starte `Read Sniffer Card`, um erfasste Sektoren, Schlüsseltypen und Nonces zu prüfen und sie für MFKey nach `/ext/nfc/.mfkey32.log` zu speichern.

## Pack-Hinweise

Liest von einer Super-Sniffer-Karte erfasste MIFARE-Classic-Authentifizierungen aus, übergibt sie als Nonces an MFKey und setzt die UID der Karte.

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/DarkFlippers/super-sniffer-card)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/super-sniffer-card)
- [← Alle Pack-Apps](/de/apps/pack/)
