---
title: "Volt Probe"
description: "Voltmètre, testeur de fusibles et sonde d'alimentation pour le GPIO du Flipper Zero. ADC 0–2,048 V en direct, x6/x11 avec diviseur externe. Le test de fusible détecte uniquement la présence de tension, pas la résistance en ohms. Testé sur matériel réel."
pack: extra
category: "GPIO"
appid: "volt_probe"
lastUpdated: false
original: ["https://github.com/Leeak82/Volt-Probe", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/volt_probe"]
---
# Volt Probe

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/volt_probe.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Voltmètre, testeur de fusibles et sonde d'alimentation pour le GPIO du Flipper Zero. ADC 0–2,048 V en direct, x6/x11 avec diviseur externe. Le test de fusible détecte uniquement la présence de tension, pas la résistance en ohms. Testé sur matériel réel.

![Capture d'écran de Volt Probe sur Flipper Zero](/pack/screens/volt_probe.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Testers` |
| **Chemin SD** | `/ext/apps/GPIO/Testers/volt_probe.fap` |
| **Auteur** | Anthony Lee |
| **Version** | `1.0` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/Leeak82/Volt-Probe" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → GPIO → Testers → Volt Probe` et lisez d'abord `Wiring & Safety` ; testez sur une source connue (ex. pile AA 1,5 V sur `x1` `PA7`) avant tout usage automobile.
- Dans `Voltmeter`, utilisez `Up`/`Down` pour choisir la broche de mesure (`PA7`/`2`, `PA6`/`3`, `PA4`/`4`, `PC3`/`7`, `PC1`/`15`, `PC0`/`16`), `Left`/`Right` pour la gamme et `OK` pour figer.
- Gammes : `x1` direct (`0`–`2.048 V`, ne jamais dépasser `3.3 V` sur une broche), `x6` (diviseur `10k`+`2k`, ~`12.29 V`), `x11` (`10k`+`1k`, ~`22.53 V`).
- Pour `Fuse Tester` (alimentation COUPÉE, fusible isolé), câblez `3V3` (`pin 9`) → `1k` → fusible → `PA7` (`pin 2`) avec résistance de rappel `10k` vers `GND` (contrôle de tension, pas d'ohms).
- Utilisez `Power Probe` uniquement pour des sorties faible courant `5V`/`3.3V`/`PB2` (broches 3,3 V limitées à 20 mA ; impossible d'alimenter moteurs ou lampes).

## Notes du pack

Voltmètre GPIO (0–2,048 V direct, diviseur x6/x11), testeur de fusibles et sonde d'alimentation 5V/3,3V/PB2 + correctifs sortie, ADC/GPIO et interface.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/Leeak82/Volt-Probe)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/volt_probe)
- [← Toutes les applications des packs](/fr/apps/pack/)
