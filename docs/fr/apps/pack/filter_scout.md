---
title: "Filter Scout"
description: "Émule une clé à partir d'un dump .nfc et affiche les filtres anti-clonage exécutés par le lecteur, puis les tags qui les passent. Lecteurs Vizit (Ultralight EV1) et Iron Logic (MIFARE Classic). Test tag applique les filtres d'un lecteur Vizit ou Iron Logic sur un tag."
pack: base
category: "NFC"
appid: "filter_scout"
lastUpdated: false
original: ["https://github.com/DarkFlippers/filter-scout", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/filter-scout"]
---
# Filter Scout

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/filter_scout.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">NFC / Access</span>
</div>

Émule une clé à partir d'un dump .nfc et affiche les filtres anti-clonage exécutés par le lecteur, puis les tags qui les passent. Lecteurs Vizit (Ultralight EV1) et Iron Logic (MIFARE Classic). Test tag applique les filtres d'un lecteur Vizit ou Iron Logic sur un tag.

![Capture d'écran de Filter Scout sur Flipper Zero](/pack/screens/filter_scout.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | NFC |
| **Sous-dossier** | `Access` |
| **Chemin SD** | `/ext/apps/NFC/Access/filter_scout.fap` |
| **Auteur** | mishamyte |
| **Version** | `1.7` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/DarkFlippers/filter-scout" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → NFC → Access → Filter Scout` et choisissez `Scan reader` (clé intégrée) ou `Advanced scan` (votre propre dump `.nfc` depuis `/ext/nfc` ; Ultralight sélectionne Vizit automatiquement, MIFARE Classic sélectionne Iron Logic).
- Approchez le Flipper d'un lecteur d'interphone Vizit (MIFARE Ultralight EV1) ou Iron Logic (MIFARE Classic) pour voir quels contrôles anti-clonage sont exécutés.
- Détecte des filtres tels que Vizit `Gen1 backdoor` (`40`), les contrôles d'octet fabricant `GET_VERSION` (`60`) (`34` Mikron vs `04` NXP) et la page 3 `OTP write test` ; appuyez sur `OK` pour les détails ou `Right` pour les vierges compatibles.
- Utilisez `Test tag` pour choisir Vizit ou Iron Logic et exécuter les filtres de ce lecteur contre un tag physique maintenu au dos du Flipper.

## Notes du pack

Émulez une clé depuis un dump .nfc et observez les filtres anti-clonage qu'un lecteur Vizit ou Iron Logic exécute dessus, puis les tags qui les passent. Test tag exécute les filtres d'un lecteur Vizit ou Iron Logic sur un tag.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/DarkFlippers/filter-scout)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/filter-scout)
- [← Toutes les applications des packs](/fr/apps/pack/)
