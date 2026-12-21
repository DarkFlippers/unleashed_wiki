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

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/DarkFlippers/Multi_Fuzzer" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → RFID → RFID Fuzzer` ; choisissez un protocole `125 kHz` (EM4100, HIDProx, PAC/Stanley, H10301, IoProxXSF, Paradox, Indala26, Viking, Pyramid, Keri, Jablotron, Electra, Idteck, Gallagher, Nexwatch).
- Choisissez `Default Values`, `Load UIDs from file` (`.txt` dans `/ext/rfidfuzzer`), `Load file` (itération d'octets d'une clé FlipperFormat) ou `BFCustomer ID` (force brute sur 1 octet).
- Réglez le délai (`TD`) et le temps d'émulation (`EmT`) de `0.00` à `8.00s` (appui court `±0.01s`, appui long `±0.10s`) ; pilote directement le matériel RFID, donc des durées très courtes peuvent empêcher les lecteurs de détecter le champ.

## Notes du pack

original par Ganapati et xMasterX.

## Guide détaillé

- [Lire le guide complet du wiki pour cette application](/fr/rfid/fuzzer)

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/DarkFlippers/Multi_Fuzzer)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/fuzzer_rfid)
- [← Toutes les applications des packs](/fr/apps/pack/)
