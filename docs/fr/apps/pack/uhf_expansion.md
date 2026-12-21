---
title: "UHF Expansion"
description: "Lecteur d'inventaire RFID UHF via GPIO UART."
pack: extra
category: "GPIO"
appid: "uhf_expansion"
lastUpdated: false
original: ["https://github.com/mtoolstec/fz-uhf-expansion", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uhf_expansion"]
---
# UHF Expansion

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uhf_expansion.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

Lecteur d'inventaire RFID UHF via GPIO UART.

![Capture d'écran de UHF Expansion sur Flipper Zero](/pack/screens/uhf_expansion.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `UHF` |
| **Chemin SD** | `/ext/apps/GPIO/UHF/uhf_expansion.fap` |
| **Auteur** | MTools Tec |
| **Version** | `1.9` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/uhf_expansion) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/mtoolstec/fz-uhf-expansion" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Câblez l'extension UHF MTools en USART (115200 bauds) : `pin 13` (`TX`)→`RX`, `pin 14` (`RX`)→`TX`, `pin 16` (`C0`)→`RST` actif à l'état bas, `3.3V`→`VCC`, `pin 18` (`GND`)→`GND`.
- Ouvrez `Apps → GPIO → UHF → UHF Expansion` pour `Inventory Scan` (y compris tags sans EPC via TID), `TID Decoder`, `EPC Fuzzing` et `EPC ASCII` (éditeur EPC 96 bits de 12 caractères).
- Utilisez `EPC Filter` pour biper/afficher les correspondances ASCII insensibles à la casse (`Back` édite le filtre, `Right` bascule l'affichage liste seule) et lire/écrire sélectivement les banques EPC, TID ou User.
- Configurez les préréglages régionaux (`FCC`, `ETSI`, `CHN`, perso) et la puissance RF de `0` à `20 dBm` ; les bibliothèques de tags enregistrées résident dans `/ext/apps_data/uhf_expansion/`.

## Notes du pack

Inventaire RFID UHF, lecture/écriture de la mémoire des tags, filtrage EPC, préréglages de région/fréquence (FCC, ETSI, CHN, personnalisé) et bibliothèque de tags enregistrés pour la carte d'extension MTools UHF.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/mtoolstec/fz-uhf-expansion)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uhf_expansion)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/uhf_expansion)
- [← Toutes les applications des packs](/fr/apps/pack/)
