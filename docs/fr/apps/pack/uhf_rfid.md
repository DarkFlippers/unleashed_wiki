---
title: "[YRM100] UHF RFID"
description: "Exploite le module YRM100 pour activer les fonctionnalités RFID UHF."
pack: extra
category: "GPIO"
appid: "uhf_rfid"
lastUpdated: false
original: ["https://github.com/frux-c/uhf_rfid", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/uhf_rfid"]
---
# [YRM100] UHF RFID

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uhf_rfid.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

Exploite le module YRM100 pour activer les fonctionnalités RFID UHF.

![Capture d'écran de [YRM100] UHF RFID sur Flipper Zero](/pack/screens/uhf_rfid.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `UHF` |
| **Chemin SD** | `/ext/apps/GPIO/UHF/uhf_rfid.fap` |
| **Auteur** | @frux-c |
| **Version** | `1.0` |
| **Catalogue officiel** | [Publié par UFW](https://lab.flipper.net/apps/uhf_rfid) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/frux-c/uhf_rfid" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Connectez un module UHF YRM100 à l'UART du Flipper (`TX` broche 13 / `RX` broche 14), au `5V` (`pin 1`) et à `A7` (`pin 2`).
- Ouvrez `Apps → GPIO → UHF → [YRM100] UHF RFID` et lancez des lectures mono-tag ou multi-tags (vue liste) pour inspecter la mémoire EPC, TID, USER et RFU déverrouillée (banque 00).
- Inspectez les dumps dans `Saved`, écrivez les banques EPC, USER ou RFU en option (le TID verrouillé n'est pas inscriptible) et configurez `Baudrate`, `Power(DBM)`, `Region` et le saut de fréquence.

## Notes du pack

En cours de développement (WIP) -> (+ icône ajoutée par @xMasterX).

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/frux-c/uhf_rfid)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/uhf_rfid)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/uhf_rfid)
- [← Toutes les applications des packs](/fr/apps/pack/)
