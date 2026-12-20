---
title: "RFID Fuzzer"
description: "Fuzzer pour lecteurs RFID basse fréquence (LF RFID)."
pack: base
category: "RFID"
appid: "fuzzer_rfid"
lastUpdated: false
original: ["https://github.com/DarkFlippers/Multi_Fuzzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer"]
---
# RFID Fuzzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fuzzer_rfid.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Fuzzer pour lecteurs RFID basse fréquence (LF RFID).

![Capture d'écran de RFID Fuzzer sur Flipper Zero](/pack/screens/fuzzer_rfid.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | RFID |
| **Chemin SD** | `/ext/apps/RFID/fuzzer_rfid.fap` |
| **Auteur** | gid9798 xMasterX |
| **Version** | `1.8` |
| **Catalogue officiel** | [Publié par UFW](https://lab.flipper.net/apps/fuzzer_rfid) |

## Utilisation

- Ouvrez `Apps → RFID → RFID Fuzzer` et choisissez un protocole 125 kHz ainsi qu'une liste d'UID intégrée ou un dictionnaire `.txt` personnalisé dans `/ext/rfidfuzzer`.
- Approchez le Flipper de votre lecteur RFID pour tester des UID par défaut ou fréquents et observer son comportement.

## Notes du pack

original par Ganapati et xMasterX.

## Guide détaillé

- [Lire le guide complet du wiki pour cette application](/fr/rfid/fuzzer)

## Comment l'obtenir

Préinstallée dans le build Unleashed par défaut et le build e. Pour l'installer séparément, téléchargez le pack Base depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/DarkFlippers/Multi_Fuzzer)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/fuzzer_rfid)
- [← Toutes les applications des packs](/fr/apps/pack/)
