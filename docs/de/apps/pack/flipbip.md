---
title: "FlipBIP Crypto Wallet"
description: "Krypto-Wallet für den Flipper."
pack: extra
category: "Tools"
appid: "flipbip"
lastUpdated: false
original: ["https://github.com/xtruan/FlipBIP", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/FlipBIP"]
---
# FlipBIP Crypto Wallet

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipbip.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Werkzeuge / Crypto</span>
</div>

Krypto-Wallet für den Flipper.

![FlipBIP Crypto Wallet-Screenshot auf dem Flipper Zero](/pack/screens/flipbip.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Werkzeuge |
| **Unterordner** | `Crypto` |
| **SD-Pfad** | `/ext/apps/Tools/Crypto/flipbip.fap` |
| **Autor** | Struan Clark (xtruan) |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/flipbip) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/xtruan/FlipBIP" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Tools → Crypto → FlipBIP Crypto Wallet`, um `12`-, `18`- oder `24`-Wort-BIP39-Mnemonics (in den Einstellungen konfigurierbar) über den Hardware-RNG des Flippers zu generieren.
- Leitet Offline-HD-Wallets für BTC (`m/44'/0'/0'/0` und SegWit BIP84 `m/84'/0'/0'/0` `bc1q...`), ETH (`m/44'/60'/0'/0`), DOGE (`m/44'/3'/0'/0`) und transparentes ZEC (`m/44'/133'/0'/0`) ab.
- Leitet zudem Ledger-kompatibles XMR (`m/44'/128'/0'/0`) samt 25-Wort-Seed, Hauptadresse, Unteradressen 1–5 sowie privaten Spend-/View-Keys ab.
- Verwalte gespeicherte Wallet-Einträge unter `/ext/apps_data/flipbip`.
- Läuft nahe am RAM-Limit des Flippers: Schlägt der Start mit `furi_check failed` fehl, starte die App einfach erneut.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/xtruan/FlipBIP)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/FlipBIP)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/flipbip)
- [← Alle Pack-Apps](/de/apps/pack/)
