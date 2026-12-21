---
title: "CCID Emu"
description: "Émule un lecteur de cartes à puce USB (CCID) avec une carte ISO7816 T=0."
pack: extra
category: "USB"
appid: "ccid_test"
lastUpdated: false
original: ["https://github.com/kidbomb/flipper-ccid-app", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_ccid_app"]
---
# CCID Emu

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ccid_test.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Émule un lecteur de cartes à puce USB (CCID) avec une carte ISO7816 T=0.

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | USB |
| **Chemin SD** | `/ext/apps/USB/ccid_test.fap` |
| **Auteur** | Filipe Rodrigues |
| **Version** | `1.0` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/ccid_test) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/kidbomb/flipper-ccid-app" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Connectez le Flipper en USB-C et ouvrez `Apps → USB → CCID Emu` ; il s'énumère comme lecteur de carte à puce USB CCID (`VID 0x076B`, `PID 0x3A21`) avec une carte virtuelle ISO7816 `T=0` (`ATR 3B 00`) insérée automatiquement.
- Interagissez avec lui depuis un client PC/SC hôte tel que `pcsc_scan` ou `opensc-tool` (Linux nécessite `pcscd` actif ; APDU courts jusqu'à 255 octets).
- Sélectionnez `Insert smartcard` ou `Remove smartcard` pour simuler des événements carte, et appuyez sur `Back` pour quitter et restaurer le mode USB normal du Flipper.
- Émulateur de développement/test uniquement : il répond à des APDU de test, ne peut ni lire ni cloner de cartes physiques, et la console série USB est indisponible pendant son exécution.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/kidbomb/flipper-ccid-app)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_ccid_app)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/ccid_test)
- [← Toutes les applications des packs](/fr/apps/pack/)
