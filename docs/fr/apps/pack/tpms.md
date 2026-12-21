---
title: "TPMS Reader"
description: "Utilise le Sub-GHz et la RFID pour lire ou activer les capteurs TPMS."
pack: extra
category: "Sub-GHz"
appid: "tpms"
lastUpdated: false
original: ["https://github.com/wosk/flipperzero-tpms", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/tpms_receiver"]
---
# TPMS Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tpms.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Sensors</span>
</div>

Utilise le Sub-GHz et la RFID pour lire ou activer les capteurs TPMS.

![Capture d'écran de TPMS Reader sur Flipper Zero](/pack/screens/tpms.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Sub-GHz |
| **Sous-dossier** | `Sensors` |
| **Chemin SD** | `/ext/apps/Sub-GHz/Sensors/tpms.fap` |
| **Auteur** | @wosk |
| **Version** | `2.0` |
| **Catalogue officiel** | [Publié par UFW](https://lab.flipper.net/apps/tpms) |

## Utilisation

- Ouvrez `Apps → Sub-GHz → Sensors → TPMS Reader`, choisissez `Read TPMS` et réglez `Frequency:`, `Hopping:` ou `Modulation:` (FSK/OOK) pour recevoir les paquets des capteurs.
- Pour les capteurs à l'arrêt, choisissez `Relearn` (ou `Relearn 125kHz`), placez le dos du Flipper Zero près de la valve et appuyez sur `Right` pour envoyer une impulsion de réveil 125 kHz d'une seconde.
- Utilisez `Lock Keyboard` pendant la surveillance (`5V GPIO (pin 1)` est pris en charge pour les modules Sub-GHz externes).

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/wosk/flipperzero-tpms)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/tpms_receiver)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/tpms)
- [← Toutes les applications des packs](/fr/apps/pack/)
