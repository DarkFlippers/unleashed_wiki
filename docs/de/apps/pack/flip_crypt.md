---
title: "FlipCrypt"
description: "Verschlüsselt, entschlüsselt und hasht Text mit einer großen Auswahl klassischer und moderner Kryptografie-Werkzeuge."
pack: extra
category: "Tools"
appid: "flip_crypt"
lastUpdated: false
original: ["https://github.com/Tyl3rA/FlipCrypt", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipcrypt"]
---
# FlipCrypt

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flip_crypt.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Werkzeuge / Crypto</span>
</div>

Verschlüsselt, entschlüsselt und hasht Text mit einer großen Auswahl klassischer und moderner Kryptografie-Werkzeuge.

![FlipCrypt-Screenshot auf dem Flipper Zero](/pack/screens/flip_crypt.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Werkzeuge |
| **Unterordner** | `Crypto` |
| **SD-Pfad** | `/ext/apps/Tools/Crypto/flip_crypt.fap` |
| **Autor** | @Tyl3rA |
| **Version** | `0.7` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/Tyl3rA/FlipCrypt" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Tools → Crypto → FlipCrypt` und wähle `Ciphers`, `Hashes`, `Other`, `Decode Text` oder `Learn`.
- Enthält 20 Chiffren (AES-128, 3DES, Blowfish, Vigenère, Caesar, ROT-13 usw.), 10 Hashes (SHA-1/224/256/384/512, BLAKE-2s, MurmurHash3) sowie Base16/32/58/64-Kodierungen.
- Speichere im Ausgabebildschirm `.txt`-Ergebnisse nach `/ext/apps_data/flip_crypt/saved/`, emuliere per NFC (`NTAG215`) oder zeige einen QR-Code an (Optionen hängen von Ausgabelänge und freiem RAM ab).
- Trenne `qFlipper` vor dem Erzeugen von QR-Codes, um Abstürze durch Speichermangel zu vermeiden, und nutze die Ausgaben nicht für sicherheitskritische Verschlüsselung.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/Tyl3rA/FlipCrypt)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipcrypt)
- [← Alle Pack-Apps](/de/apps/pack/)
