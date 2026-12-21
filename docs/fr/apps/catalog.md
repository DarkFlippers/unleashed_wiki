---
title: Variantes de build et applications incluses
order: 10
original: [https://github.com/DarkFlippers/unleashed-firmware/blob/dev/ReadMe.md, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/CHANGELOG.md, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/main, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/system]
sources: [unleashed-readme, unleashed-src]
---
# Variantes de build et applications incluses

Chaque installation d'Unleashed combine jusqu'à **trois couches** d'applications :

1. **Applications système (intégrées)** — compilées avec le firmware, présentes dans **chaque** build.
2. **Pack Base (81 applications)** — sélection d'outils, capteurs et jeux communautaires, préinstallée dans le build **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>.
3. **Pack Extra (314 applications)** — collection communautaire complète, préinstallée uniquement dans le build <span class="ul-build-tag ul-build-e">e</span>.

## Variantes de build {#build-variants}

Les fichiers de release portent le nom `flipper-z-f7-update-(version)(e / c).tgz`. La lettre finale indique les packs préinstallés :

| Build | Suffixe | Système | Pack Base (81) | Pack Extra (314) | Pour qui |
|---|:---:|:---:|:---:|:---:|---|
| **Par défaut** | *(aucun)* | Oui | Oui | Non | Usage quotidien avec les applications essentielles |
| <span class="ul-build-tag ul-build-e">e</span> **Extra** | `e` | Oui | Oui | Oui | Tout préinstallé (395 applications de packs) |
| <span class="ul-build-tag ul-build-c">c</span> **Clean** | `c` | Oui | Non | Non | Installation minimale pour choisir vos propres `.fap` |

La méthode la plus simple pour installer ou changer de variante est le [Web Installer](/fr/mobile/web-tools) (voir [Installer Unleashed](/fr/start/install)).

::: tip Les applications intégrées restent protégées
Les applications système ne font **pas** partie des packs Base ou Extra. Les mises à jour du firmware les copient séparément sur la carte SD : un pack ne peut jamais écraser une application intégrée.
:::

## Packs Base et Extra {#base-and-extra-packs}

Les deux packs sont maintenus dans [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/tree/dev) et consultables directement ici avec captures d'écran, câblages et guides d'utilisation :

- **[Parcourir les 395 applications des packs](/fr/apps/pack/)** — filtrer par pack, catégorie ou mot-clé
- **[Pack Base (81 applications)](/fr/apps/pack/?pack=base)** — inclus dans le build **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>
- **[Pack Extra (314 applications)](/fr/apps/pack/?pack=extra)** — inclus dans le build <span class="ul-build-tag ul-build-e">e</span>

### Installer ou mettre à jour un pack manuellement

Pour ajouter un pack à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span> (ou mettre à jour entre deux versions du firmware) :

1. Téléchargez le `.zip` Base ou Extra depuis les [releases de xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest).
2. Décompressez-le et copiez les dossiers de catégories dans `/ext/apps/` sur votre carte microSD.
3. Vérifiez que la version d'API du pack correspond au firmware (`Current API:` en haut du changelog).

## Applications système intégrées (tous builds)

### Menu principal

Sub-GHz, Archive, Settings et les services centraux sont compilés dans le firmware. Ces applications intégrées figurent aussi dans le menu principal :

| Application | Rôle | Origine / auteurs |
|---|---|---|
| GPIO | contrôle des broches GPIO, pont USB-UART, outils 1-Wire/iButton | OFW |
| iButton | lire, enregistrer et émuler des clés Dallas / Cyfral / Metakom | OFW |
| Infrared | apprendre, enregistrer et envoyer des signaux IR ; télécommandes universelles | OFW |
| NFC | lire, enregistrer, émuler et analyser des cartes NFC | OFW |
| 125 kHz RFID | lire, enregistrer, émuler et écrire des badges RFID BF | OFW |
| Bad USB | scripts DuckyScript en USB et BadKB en Bluetooth | OFW + BadKB (Willy-JL, ClaraCrazy, XFW) |
| U2F | clé de sécurité FIDO U2F sur USB ([U2F](/fr/apps/u2f)) | OFW |
| Clock | horloge de chevet avec réglage de luminosité, alarme et minuteur ([Clock](/fr/apps/clock)) | @nymda, @Willy-JL, @mishamyte, @xMasterX |
| Sub-GHz Remote | associer jusqu'à 5 fichiers `.sub` aux boutons ([Sub-GHz Remote](/fr/subghz/remote)) | @gid9798, @xMasterX |

### Dans `Main Menu → Apps`

| Application | Dossier | Rôle | Origine / auteurs |
|---|---|---|---|
| MFKey | NFC | récupérer des clés MIFARE Classic depuis les nonces de Detect Reader ([MFKey](/fr/nfc/mfkey-app)) | @noproto |
| T5577 | RFID | lire, éditer, écrire, effacer et capturer les mots de passe T5577 ([T5577](/fr/rfid/t5577-app)) | @mishamyte |
| Nice O-Code | Sub-GHz | récupérer le code installateur des télécommandes Nice O-Code ([Nice O-Code](/fr/subghz/nice-o-code)) | @xMasterX |
| Security+ PIN | Sub-GHz | retrouver le code PIN clavier d'une capture Security+ 2.0 ([Security+ PIN](/fr/subghz/secplus-pin)) | @xMasterX |
| Seed Capturer | Sub-GHz | collecter des paires Fix + Hop pour récupération de Seed hors ligne ([Seed Capturer](/fr/subghz/seed-capturer)) | @xMasterX |
| Remote Analyzer | Sub-GHz | décoder une télécommande sur CC1101 interne avec analyseur de fréquences ([Remote Analyzer](/fr/subghz/remote-analyzer)) | @xMasterX |
| Sub-GHz RAW Edit | Sub-GHz | découper, fusionner et décoder des captures RAW `.sub` ([Éditeur RAW](/fr/subghz/raw-editor)) | Lechnio |
| SIM800 | GPIO | piloter un module GSM SIM800C/SIM800L : appels, SMS, USSD, AT ([SIM800](/fr/gpio/sim800)) | @xMasterX |
| FindMy Flipper | Bluetooth | balise BLE pour Apple Find My / Google Find My Device ([FindMy Flipper](/fr/apps/find-my-flipper)) | @MatthewKuKanich |
| USB Keyboard & Mouse | USB | télécommande HID clavier/souris en USB ([Télécommande HID](/fr/apps/hid-remote)) | OFW |
| Bluetooth Remote | Bluetooth | télécommande HID clavier/souris en Bluetooth ([Télécommande HID](/fr/apps/hid-remote)) | OFW |
| Snake Game | Games | le classique Snake ([Snake](/fr/apps/snake)) | OFW |

Unleashed inclut également des **styles de menu principal** (`Settings → Main Menu → Style`, voir [Styles du menu principal](/fr/apps/menu-styles)) et le **moteur JavaScript** pour les scripts `.js` (voir [JavaScript](/fr/dev/js-about)).

## Catalogue officiel Flipper

Unleashed reste compatible avec l'API officielle : vous pouvez aussi installer des applications depuis [Flipper Lab](https://lab.flipper.net/apps) ou l'onglet **Apps** de l'[application mobile Flipper](/fr/mobile/mobile-app). Voir [Applications sur carte SD](/fr/apps/sd-card-apps).

## Pages associées

- [Répertoire des packs d'applications (395 apps)](/fr/apps/pack/)
- [Applications sur carte SD (.fap)](/fr/apps/sd-card-apps)
- [Dépannage des applications](/fr/apps/troubleshoot)
- [Installer Unleashed](/fr/start/install)
