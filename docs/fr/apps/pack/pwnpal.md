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

![Capture d'écran de Pwnpal sur Flipper Zero](/pack/screens/pwnpal.png)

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

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/mrq1911/pwnpal" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Connectez une carte Wi-Fi ESP32 flashée avec le fork Marauder pwnpal (ex. Feberis Pro ou ESP32/S2/S3 compatible) via UART (`TX` 13 / `RX` 14) et `5V` (broche 1).
- Ouvrez `Apps → GPIO → ESP32 → Pwnpal` pour diffuser/écouter les pairs pwngrid, parcourir les points d'accès avec barres de signal et QR de carte, et choisir les modes `Wardrive` (PMKID seul), `Roam`, `Siege` ou `Auto`.
- L'association optionnelle (PMKID), la désauthentification ciblée (handshakes) et la révélation d'ESSID cachés restent protégées par un écran de consentement (usage autorisé uniquement) ; activez le cycle d'économie d'énergie si nécessaire.
- Les captures sont enregistrées dans `/ext/apps_data/pwnpal/` en fichiers `.pcap` par BSSID (prêts pour hashcat `-m 22000`) et journaux GPS `wardrive.csv` compatibles WiGLE.

## Notes du pack

Un véritable Pwnagotchi sur Flipper + ESP32 : se lie d'amitié avec d'autres Pwnagotchi via pwngrid, capture des handshakes WPA/WPA2 et PMKID, dévoile les SSID cachés et effectue du wardriving GPS.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/mrq1911/pwnpal)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pwnpal)
- [← Toutes les applications des packs](/fr/apps/pack/)
