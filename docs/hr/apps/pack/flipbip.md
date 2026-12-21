---
title: "FlipBIP Crypto Wallet"
description: "Kripto novčanik za Flipper Zero."
pack: extra
category: "Tools"
appid: "flipbip"
lastUpdated: false
original: ["https://github.com/xtruan/FlipBIP", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/FlipBIP"]
---
# FlipBIP Crypto Wallet

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipbip.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">Alati / Crypto</span>
</div>

Kripto novčanik za Flipper Zero.

![Snimka zaslona aplikacije FlipBIP Crypto Wallet na Flipper Zero](/pack/screens/flipbip.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | Alati |
| **Podmapa** | `Crypto` |
| **Putanja na SD kartici** | `/ext/apps/Tools/Crypto/flipbip.fap` |
| **Autor** | Struan Clark (xtruan) |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/flipbip) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/xtruan/FlipBIP" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → Tools → Crypto → FlipBIP Crypto Wallet` za generiranje BIP39 mnemonika od `12`, `18` ili `24` riječi (podesivo u postavkama) pomoću hardverskog RNG-a Flippera.
- Izvodi izvanmrežne HD novčanike za BTC (`m/44'/0'/0'/0` i SegWit BIP84 `m/84'/0'/0'/0` `bc1q...`), ETH (`m/44'/60'/0'/0`), DOGE (`m/44'/3'/0'/0`) i transparentni ZEC (`m/44'/133'/0'/0`).
- Izvodi i XMR kompatibilan s Ledgerom (`m/44'/128'/0'/0`), prikazujući 25-riječni seed, primarnu adresu, podadrese 1–5 te privatne spend/view ključeve.
- Upravljajte spremljenim novčanicima u `/ext/apps_data/flipbip`.
- Radi blizu granice RAM-a Flippera: ako pokretanje ne uspije uz grešku `furi_check failed`, jednostavno ponovno pokrenite aplikaciju.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/xtruan/FlipBIP)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/FlipBIP)
- [Flipper Lab katalog](https://lab.flipper.net/apps/flipbip)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
