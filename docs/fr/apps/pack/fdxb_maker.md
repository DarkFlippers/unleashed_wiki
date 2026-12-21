---
title: "FDX-B Maker"
description: "Créateur de fichiers au format FDX-B pour puces d'identification animale."
pack: extra
category: "RFID"
appid: "fdxb_maker"
lastUpdated: false
original: ["https://github.com/snowsign/fdxb-maker", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fdxb-maker"]
---
# FDX-B Maker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fdxb_maker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Créateur de fichiers au format FDX-B pour puces d'identification animale.

![Capture d'écran de FDX-B Maker sur Flipper Zero](/pack/screens/fdxb_maker.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | RFID |
| **Chemin SD** | `/ext/apps/RFID/fdxb_maker.fap` |
| **Auteur** | Skye Gibbs |
| **Version** | `1.0` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/fdxb_maker) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/snowsign/fdxb-maker" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → RFID → FDX-B Maker` et choisissez `New` ou `Edit` pour créer ou modifier des fichiers `.rfid` FDX-B conformes ISO dans `/ext/lfrfid` (prêts à écrire sur puces `T5577` ou `EM4305`).
- Définissez `Country Code` (`0`–`999` ISO 3166 ; `900`–`998` fabricant, `999` test ; `1000`–`1023` non standard) et le `National Identification Code` à 12 chiffres (`0`–`274877906943`).
- Configurez `Animal bit`, `Retagging` (`0`–`7`), `User info` (`0`–`31`), `Visual start digit` (`0`–`7`) et `RUDI bit` (laissez `No` pour du FDX-B standard).
- Utilisez le `Data block` de 3 octets pour des octets personnalisés, `Off`, ou le mode `Temp` pour encoder des températures de `74°F` à `125°F`.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/snowsign/fdxb-maker)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fdxb-maker)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/fdxb_maker)
- [← Toutes les applications des packs](/fr/apps/pack/)
