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

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/DarkFlippers/super-sniffer-card" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → NFC → Sniffer Card` et choisissez `Set Sniffer UID` pour charger un UID cible depuis un tag, un dump `.nfc` enregistré ou une saisie manuelle.
- Maintenez une carte Super Sniffer 4 octets ou 7 octets correspondante sur le Flipper pour écrire et vérifier l'UID (chaque carte n'accepte que sa longueur d'UID physique).
- Présentez la carte sniffer au lecteur MIFARE Classic cible au moins deux fois par secteur pour capturer les nonces d'authentification.
- Lancez `Read Sniffer Card` pour inspecter les secteurs capturés, types de clés et nonces, et enregistrez-les dans `/ext/nfc/.mfkey32.log` pour MFKey.

## Notes du pack

Lit les authentifications MIFARE Classic capturées sur un lecteur par une carte Super Sniffer, les transmet à MFKey sous forme de nonces et définit l'UID de la carte.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/DarkFlippers/super-sniffer-card)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/super-sniffer-card)
- [← Toutes les applications des packs](/fr/apps/pack/)
