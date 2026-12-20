---
title: "Sniffer Card"
description: "Lit les traces d'authentification MIFARE Classic collectées sur un lecteur par une carte Super Sniffer et les enregistre sous forme de nonces MFKey32 pour que l'application MFKey récupère les clés."
pack: base
category: "NFC"
appid: "sniffer_card"
lastUpdated: false
original: ["https://github.com/DarkFlippers/super-sniffer-card", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/super-sniffer-card"]
---
# Sniffer Card

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/sniffer_card.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Lit les traces d'authentification MIFARE Classic collectées sur un lecteur par une carte Super Sniffer et les enregistre sous forme de nonces MFKey32 pour que l'application MFKey récupère les clés.

![Capture d'écran de Sniffer Card sur Flipper Zero](/pack/screens/sniffer_card.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | NFC |
| **Chemin SD** | `/ext/apps/NFC/sniffer_card.fap` |
| **Auteur** | mishamyte |
| **Version** | `0.2` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

- Ouvrez `Apps → NFC → Sniffer Card`, choisissez `Set Sniffer UID` et copiez un UID cible de 4 ou 7 octets (depuis un tag, un dump `.nfc` ou par saisie manuelle) sur une carte Super Sniffer compatible.
- Passez la carte sniffer sur le lecteur cible au moins deux fois par secteur pour capturer les traces d'authentification MIFARE Classic.
- Sélectionnez `Read Sniffer Card` pour écrire les nonces dans `/ext/nfc/.mfkey32.log` afin de récupérer les clés avec l'application MFKey.

## Notes du pack

Lit les authentifications MIFARE Classic capturées sur un lecteur par une carte Super Sniffer, les transmet à MFKey sous forme de nonces et définit l'UID de la carte.

## Comment l'obtenir

Préinstallée dans le build Unleashed par défaut et le build e. Pour l'installer séparément, téléchargez le pack Base depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/DarkFlippers/super-sniffer-card)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/super-sniffer-card)
- [← Toutes les applications des packs](/fr/apps/pack/)
