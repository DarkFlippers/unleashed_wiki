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

- Ouvrez `Apps → GPIO → Testers → Volt Probe` et lisez d'abord `Wiring & Safety` (l'ADC supporte 0–2,048 V en direct, ou x6/x11 avec un diviseur externe).
- Sélectionnez `Voltmeter` pour mesurer une tension, `Fuse Tester` pour vérifier la présence de tension (et non la résistance) ou `Power Probe` pour sortir du 5V/3,3V/PB2.

## Notes du pack

Voltmètre GPIO (0–2,048 V direct, diviseur x6/x11), testeur de fusibles et sonde d'alimentation 5V/3,3V/PB2 + correctifs sortie, ADC/GPIO et interface.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/Leeak82/Volt-Probe)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/volt_probe)
- [← Toutes les applications des packs](/fr/apps/pack/)
