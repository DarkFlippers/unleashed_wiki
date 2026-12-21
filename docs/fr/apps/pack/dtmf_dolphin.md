---
title: "DTMF Dolphin"
description: "Composeur DTMF (Dual-Tone Multi-Frequency), Bluebox et Redbox."
pack: base
category: "Tools"
appid: "dtmf_dolphin"
lastUpdated: false
original: ["https://github.com/litui/dtmf_dolphin", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/dtmf_dolphin"]
---
# DTMF Dolphin

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dtmf_dolphin.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">Outils</span>
</div>

Composeur DTMF (Dual-Tone Multi-Frequency), Bluebox et Redbox.

![Capture d'écran de DTMF Dolphin sur Flipper Zero](/pack/screens/dtmf_dolphin.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | Outils |
| **Chemin SD** | `/ext/apps/Tools/dtmf_dolphin.fap` |
| **Auteur** | @litui & @xMasterX |
| **Version** | `1.4` |
| **Catalogue officiel** | [Publié par UFW](https://lab.flipper.net/apps/dtmf_dolphin) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/litui/dtmf_dolphin" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Tools → DTMF Dolphin` et choisissez `Dialer`, `Bluebox`, `Redbox (US)`/`(UK)`/`(CA)` ou `Misc`.
- Utilisez le D-pad et `OK` pour jouer des séquences de tonalités sur le haut-parleur du Flipper ou sur GPIO `A6` (broche 3).
- Note matérielle : la tonalité `2600 Hz` sort environ `33 Hz` trop haut à cause de la fréquence d'échantillonnage, et le buzzer PWM du Flipper dégrade la pureté sinusoïdale, si bien que les décodeurs DTMF stricts peuvent ne pas reconnaître le son du haut-parleur.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/litui/dtmf_dolphin)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/dtmf_dolphin)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/dtmf_dolphin)
- [← Toutes les applications des packs](/fr/apps/pack/)
