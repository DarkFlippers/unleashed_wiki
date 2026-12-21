---
title: "Pinball0"
description: "Flipper de table jouable avec batteurs, bumpers et suivi des meilleurs scores."
pack: extra
category: "Games"
appid: "pinball0"
lastUpdated: false
original: ["https://github.com/rdefeo/pinball0", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pinball0"]
---
# Pinball0

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pinball0.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Jeux / Arcade</span>
</div>

Flipper de table jouable avec batteurs, bumpers et suivi des meilleurs scores.

![Capture d'écran de Pinball0 sur Flipper Zero](/pack/screens/pinball0.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Jeux |
| **Sous-dossier** | `Arcade` |
| **Chemin SD** | `/ext/apps/Games/Arcade/pinball0.fap` |
| **Auteur** | Roberto De Feo |
| **Version** | `0.5.2` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/pinball0) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/rdefeo/pinball0" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Games → Arcade → Pinball0` et choisissez une table (les tables JSON par défaut et personnalisées se trouvent dans `/apps_assets/pinball0/tables`).
- Commandes : `OK` lance la bille, `Left`/`Right` actionnent les batteurs, `Back` revient au menu ou quitte et `Up` secoue la table (1/s max ; une 3e secousse déclenche le tilt et perd la bille si `tilt_detect` est activé).
- Sélectionnez `SETTINGS` (dernière entrée de la liste de tables) pour activer/désactiver Son, LED, Vibration et mode Debug (`Up`/`Down` naviguent, `OK` bascule ; enregistré dans `/data/.pinball0.conf`).
- Le menu se ferme automatiquement après ~2 minutes d'inactivité pour économiser la batterie.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/rdefeo/pinball0)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pinball0)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/pinball0)
- [← Toutes les applications des packs](/fr/apps/pack/)
