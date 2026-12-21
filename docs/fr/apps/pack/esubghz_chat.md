---
title: "Enhanced Sub-Ghz Chat"
description: "Envoie des messages texte par radio Sub-GHz vers d'autres Flipper."
pack: extra
category: "Sub-GHz"
appid: "esubghz_chat"
lastUpdated: false
original: ["https://github.com/twisted-pear/esubghz_chat", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/esubghz_chat"]
---
# Enhanced Sub-Ghz Chat

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esubghz_chat.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Envoie des messages texte par radio Sub-GHz vers d'autres Flipper.

![Capture d'écran de Enhanced Sub-Ghz Chat sur Flipper Zero](/pack/screens/esubghz_chat.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Sub-GHz |
| **Chemin SD** | `/ext/apps/Sub-GHz/esubghz_chat.fap` |
| **Auteur** | @twisted-pear & @xMasterX & more in ReadMe |
| **Version** | `1.6` |
| **Catalogue officiel** | [Publié par UFW](https://lab.flipper.net/apps/esubghz_chat) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/twisted-pear/esubghz_chat" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Sub-GHz → Enhanced Sub-Ghz Chat`, choisissez un mode de clé (`No encryption`, `Password`, `Hex Key`, `Generate Key` ou `Read Key from NFC`) et saisissez la fréquence en `Hz`.
- Saisissez un message (ou laissez vide pour ouvrir directement la vue chat) ; appuyez sur `Back` pour écrire à nouveau et sur `Right` pour afficher la clé hex ou la partager par NFC afin d'appairer un autre Flipper.
- Dans la vue chat, maintenez `OK` pour verrouiller le clavier et appuyez rapidement trois fois sur `Back` pour déverrouiller (`5V GPIO` broche 1 pris en charge pour les modules RF externes).
- En mode `No encryption`, l'application interopère avec le chat Sub-GHz CLI intégré du Flipper (les séquences d'échappement CLI brutes apparaissent dans le chat).

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/twisted-pear/esubghz_chat)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/esubghz_chat)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/esubghz_chat)
- [← Toutes les applications des packs](/fr/apps/pack/)
