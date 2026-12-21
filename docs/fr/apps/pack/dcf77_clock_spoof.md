---
title: "DCF77 Clock Spoof"
description: "Usurpe un signal horaire DCF77 avec l'heure de votre choix sur l'antenne RFID et la broche GPIO A4."
pack: extra
category: "Tools"
appid: "dcf77_clock_spoof"
lastUpdated: false
original: ["https://github.com/molodos/dcf77-clock-spoof", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/dcf77_clock_spoof"]
---
# DCF77 Clock Spoof

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dcf77_clock_spoof.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Outils / Clocks</span>
</div>

Usurpe un signal horaire DCF77 avec l'heure de votre choix sur l'antenne RFID et la broche GPIO A4.

![Capture d'écran de DCF77 Clock Spoof sur Flipper Zero](/pack/screens/dcf77_clock_spoof.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Outils |
| **Sous-dossier** | `Clocks` |
| **Chemin SD** | `/ext/apps/Tools/Clocks/dcf77_clock_spoof.fap` |
| **Auteur** | mdaskalov & Molodos |
| **Version** | `1.1` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/dcf77_clock_spoof) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/molodos/dcf77-clock-spoof" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Tools → Clocks → DCF77 Clock Spoof` ; placez une horloge DCF77 à moins de `50 cm` de l'antenne RFID (synchronisation en 2 à 5 min), ou utilisez le PWM `77.5 kHz` sur GPIO `A4` (broche 4).
- Commandes par défaut : `OK` active/désactive le clignotement LED, `Up`/`Down` bascule entre `CEST` (heure d'été) et `CET`, et `Left`/`Right` ouvre le mode édition.
- En mode édition : `Left`/`Right` sélectionne heures/minutes/secondes, `Up`/`Down` ajuste la valeur (incrémente la date en cas de dépassement), `OK` enregistre et `Back` annule.
- Pour la sortie GPIO `A4`, reliez une antenne ferrite via une résistance de `330 Ω` et un condensateur vers `GND` (ou un petit buzzer/écouteur) ; limitez la portée pour les tests locaux.

## Notes du pack

fork de dcf77-clock-sync.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/molodos/dcf77-clock-spoof)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/dcf77_clock_spoof)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/dcf77_clock_spoof)
- [← Toutes les applications des packs](/fr/apps/pack/)
