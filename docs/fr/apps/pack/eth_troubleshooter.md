---
title: "[W5500] Ethernet"
description: "Testez votre connexion Ethernet avec un module W5500 et le Flipper."
pack: extra
category: "GPIO"
appid: "eth_troubleshooter"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/eth_troubleshooter"]
---
# [W5500] Ethernet

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/eth_troubleshooter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Testez votre connexion Ethernet avec un module W5500 et le Flipper.

![Capture d'écran de [W5500] Ethernet sur Flipper Zero](/pack/screens/eth_troubleshooter.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Testers` |
| **Chemin SD** | `/ext/apps/GPIO/Testers/eth_troubleshooter.fap` |
| **Auteur** | @karasevia & @arag0re & @xMasterX |
| **Version** | `1.2` |
| **Catalogue officiel** | [Publié par UFW](https://lab.flipper.net/apps/eth_troubleshooter) |

## Utilisation

- Branchez un module W5500 Lite sur le GPIO : MOSI→`A7`(2), MISO→`A6`(3), CS→`A4`(4), SCK→`B3`(5), RST→`C3`(7), 3V3→broche 9, GND→broche 8/11.
- Branchez un câble RJ45 et ouvrez `Apps → GPIO → Testers → [W5500] Ethernet` pour définir l'adresse MAC, demander une IP DHCP et lancer des pings.
- La configuration et les journaux sont enregistrés au format `.txt` dans `/ext/apps_data/eth_troubleshooter/`.

## Notes du pack

avec correctifs par arag0re (plus de détails dans le ReadMe) + correctifs SPI et interface par @xMasterX.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/xMasterX/all-the-plugins)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/eth_troubleshooter)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/eth_troubleshooter)
- [← Toutes les applications des packs](/fr/apps/pack/)
