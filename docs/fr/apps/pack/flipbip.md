---
title: "FlipBIP Crypto Wallet"
description: "Portefeuille de cryptomonnaies pour Flipper."
pack: extra
category: "Tools"
appid: "flipbip"
lastUpdated: false
original: ["https://github.com/xtruan/FlipBIP", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/FlipBIP"]
---
# FlipBIP Crypto Wallet

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipbip.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Outils / Crypto</span>
</div>

Portefeuille de cryptomonnaies pour Flipper.

![Capture d'écran de FlipBIP Crypto Wallet sur Flipper Zero](/pack/screens/flipbip.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Outils |
| **Sous-dossier** | `Crypto` |
| **Chemin SD** | `/ext/apps/Tools/Crypto/flipbip.fap` |
| **Auteur** | Struan Clark (xtruan) |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/flipbip) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/xtruan/FlipBIP" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Tools → Crypto → FlipBIP Crypto Wallet` pour générer des mnémoniques BIP39 de `12`, `18` ou `24` mots (configurés dans les paramètres) via le RNG matériel du Flipper.
- Dérive hors ligne des portefeuilles HD pour BTC (`m/44'/0'/0'/0` et SegWit BIP84 `m/84'/0'/0'/0` `bc1q...`), ETH (`m/44'/60'/0'/0`), DOGE (`m/44'/3'/0'/0`) et ZEC transparent (`m/44'/133'/0'/0`).
- Dérive aussi XMR compatible Ledger (`m/44'/128'/0'/0`), affichant la graine de 25 mots, l'adresse principale, les sous-adresses 1–5 et les clés privées de dépense/consultation.
- Gérez les portefeuilles enregistrés dans `/ext/apps_data/flipbip`.
- Fonctionne près de la limite RAM du Flipper : si le lancement échoue avec `furi_check failed`, relancez simplement l'application.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/xtruan/FlipBIP)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/FlipBIP)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/flipbip)
- [← Toutes les applications des packs](/fr/apps/pack/)
