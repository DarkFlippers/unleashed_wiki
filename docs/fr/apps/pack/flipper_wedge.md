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

- Ouvrez `Apps → Tools → Flipper Wedge`, entrez dans `Settings` et choisissez `Output:` (USB ou Bluetooth via `Pair Bluetooth...`) ainsi que `KB Layout:`.
- Sélectionnez l'un des 5 modes de scan (`Start Mode:`) et passez un badge NFC ou RFID pour saisir son UID ou son texte NDEF en clavier HID.
- Ajustez `Byte Delimiter:`, `Append Enter:`, `NDEF Max Len:` et `Log to SD:` (les journaux sont enregistrés dans `/ext/apps_data/flipper_wedge/scan_log.txt` ; les dispositions dans `layouts/`).

## Notes du pack

Lit les tags NFC/RFID et saisit leurs UID en clavier HID via USB ou Bluetooth.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/DangerousThings/flipper-wedge)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_wedge)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/flipper_wedge)
- [← Toutes les applications des packs](/fr/apps/pack/)
