---
title: "Pwnpal"
description: "Un véritable Pwnagotchi sur Flipper + ESP32 : se lie d'amitié avec d'autres Pwnagotchi via pwngrid, capture des handshakes WPA/WPA2 et PMKID, dévoile les SSID cachés, effectue du wardriving GPS et développe une personnalité. Usage autorisé uniquement ; la capture et la désauthentification sont désactivées par défaut derrière un écran de consentement."
pack: extra
category: "GPIO"
appid: "pwnpal"
lastUpdated: false
original: ["https://github.com/mrq1911/pwnpal", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pwnpal"]
---
# Pwnpal

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pwnpal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Un véritable Pwnagotchi sur Flipper + ESP32 : se lie d'amitié avec d'autres Pwnagotchi via pwngrid, capture des handshakes WPA/WPA2 et PMKID, dévoile les SSID cachés, effectue du wardriving GPS et développe une personnalité. Usage autorisé uniquement ; la capture et la désauthentification sont désactivées par défaut derrière un écran de consentement.

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `ESP32` |
| **Chemin SD** | `/ext/apps/GPIO/ESP32/pwnpal.fap` |
| **Auteur** | mrq1911 |
| **Version** | `3.0.1` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

- Connectez une carte ESP32 compatible via UART (`TX` 13 / `RX` 14) et 5V (broche 1).
- Ouvrez `Apps → GPIO → ESP32 → Pwnpal` pour scanner les points d'accès, interagir avec des pairs pwngrid et journaliser des sessions de wardriving GPS.
- La capture de handshakes/PMKID et la désauthentification restent désactivées derrière une validation de consentement (usage autorisé uniquement) ; les fichiers `.pcap` et CSV sont enregistrés dans `/ext/apps_data/pwnpal/`.

## Notes du pack

Un véritable Pwnagotchi sur Flipper + ESP32 : se lie d'amitié avec d'autres Pwnagotchi via pwngrid, capture des handshakes WPA/WPA2 et PMKID, dévoile les SSID cachés et effectue du wardriving GPS.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/mrq1911/pwnpal)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pwnpal)
- [← Toutes les applications des packs](/fr/apps/pack/)
