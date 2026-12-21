---
title: "Flipper Wedge"
description: "Lit des tags RFID/NFC et saisit leurs UID comme un clavier HID en USB ou Bluetooth. Prend en charge 5 modes de lecture et les enregistrements texte NDEF."
pack: extra
category: "Tools"
appid: "flipper_wedge"
lastUpdated: false
original: ["https://github.com/DangerousThings/flipper-wedge", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_wedge"]
---
# Flipper Wedge

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_wedge.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Outils</span>
</div>

Lit des tags RFID/NFC et saisit leurs UID comme un clavier HID en USB ou Bluetooth. Prend en charge 5 modes de lecture et les enregistrements texte NDEF.

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Outils |
| **Chemin SD** | `/ext/apps/Tools/flipper_wedge.fap` |
| **Auteur** | Dangerous Things |
| **Version** | `1.1` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/flipper_wedge) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/DangerousThings/flipper-wedge" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Tools → Flipper Wedge`, entrez dans `Settings` et choisissez `Output:` (USB HID, Bluetooth via `Pair Bluetooth...` ou double sortie simultanée) ainsi que la disposition `KB Layout:` (depuis `layouts/`).
- Choisissez l'une des 5 options `Start Mode:` (`NFC Only`, `RFID Only`, `NDEF Mode`, `NFC + RFID` ou `RFID + NFC`) et présentez un tag pour saisir son UID ou son enregistrement texte NDEF.
- Prend en charge le RFID `125 kHz` (EM4100, HID Prox, Indala) et le NFC `13.56 MHz` (ISO14443A/B, MIFARE Classic/Ultralight, NTAG, NDEF Type 2/4/5).
- Configurez `Byte Delimiter:` (espace, deux-points, tiret, aucun), `Append Enter:`, `NDEF Max Len:` (`250`/`500`/`1000`), le niveau de vibration et `Log to SD:` (`/ext/apps_data/flipper_wedge/scan_log.txt`).

## Notes du pack

Lit les tags NFC/RFID et saisit leurs UID en clavier HID via USB ou Bluetooth.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/DangerousThings/flipper-wedge)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_wedge)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/flipper_wedge)
- [← Toutes les applications des packs](/fr/apps/pack/)
