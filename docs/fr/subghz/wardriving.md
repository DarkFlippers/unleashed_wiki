---
title: Sub-GHz WarDriving
order: 205
original: [https://github.com/xMasterX/all-the-plugins/tree/main/base_pack/subghz_wardriving, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/ReadMe.md]
sources: [unleashed-src, unleashed-readme]
---
# Sub-GHz WarDriving

**Sub-GHz WarDriving** (`Apps → Sub-GHz → Sub-GHz WarDriving`) est un récepteur Sub-GHz doté de la prise en charge
GPS, conçu pour **cartographier les signaux Sub-GHz** sur une zone. Chaque signal décodé est horodaté avec vos
coordonnées GPS actuelles et peut être enregistré automatiquement pendant que vous marchez ou conduisez.

::: tip Unleashed
Sub-GHz WarDriving est inclus dans le pack **Base Apps** livré avec les builds Unleashed classiques et `e` (voir
[Applications fournies avec Unleashed](/fr/apps/catalog)). Vous n'avez **pas** besoin d'un module GPS matériel :
vous pouvez transmettre la position GPS directement depuis votre téléphone en Bluetooth grâce à l'application compagnon
[qUnleashed](/fr/mobile/qunleashed-app) en mode **RPC**.
:::

::: warning Attention
N'utilisez cette application qu'avec votre propre matériel ou pour des recherches et relevés de site licites.
:::

## Menu principal

![Menu principal de Sub-GHz WarDriving : Read, Saved, Radio Settings](/screens/subghz/wardriving_menu.png)

| Entrée de menu | Rôle |
|---|---|
| `Read` | Écouter les signaux Sub-GHz et associer à chaque capture les coordonnées GPS en direct |
| `Saved` | Ouvrir les fichiers `.sub` de wardriving enregistrés pour les émuler, renommer, supprimer ou afficher leurs infos géographiques |
| `Radio Settings` | Choisir la radio interne/externe, la puissance TX, **`GPS source`**, les broches/le débit UART, les noms de fichiers et le pas du compteur |

## Configurer le GPS

Ouvrez `Radio Settings` et réglez `GPS source` selon la façon dont vous fournissez les données de localisation :

![Réglages Radio Settings de Sub-GHz WarDriving avec GPS source réglé sur RPC](/screens/subghz/wardriving_radio_settings.png)

### Option 1 : GPS du téléphone via RPC (sans module matériel)

Réglez **`GPS source` → `RPC`** pour récupérer directement les coordonnées depuis votre appareil mobile via une
liaison **Bluetooth (BLE)** (ou USB) avec l'application compagnon **[qUnleashed](/fr/mobile/qunleashed-app)**.

::: important Prérequis sur le téléphone pour le mode RPC
- Installez et connectez **[qUnleashed](/fr/mobile/qunleashed-app)** à votre Flipper en Bluetooth (ou en USB).
- Accordez l'**accès à la localisation** à qUnleashed dans les autorisations de votre téléphone.
- **Laissez qUnleashed ouvert** pendant le wardriving afin que le Flipper continue de recevoir les coordonnées (sur
  Android, le service de premier plan de qUnleashed maintient la connexion BLE active en arrière-plan).
:::

Lorsque `RPC` est sélectionné, `GPS Baudrate` et `GPS Pins` sont verrouillés (`Not used in this source`) — rien d'autre
n'est à configurer sur le Flipper.

### Option 2 : Module GPS UART externe

Si vous utilisez un module GPS filaire sur le connecteur GPIO du Flipper :

1. Réglez `GPS source` sur `NMEA` (la plupart des modules GPS) ou `Ubox` (modules u-blox).
2. Réglez `GPS Baudrate` (`4800`, `9600`, `19200`, `38400`, `57600` ou `115200` — la plupart des modules utilisent
   `9600`).
3. Réglez `GPS Pins` sur `13,14` (USART) ou `15,16` (LPUART) selon votre câblage.

Réglez `GPS source` sur `OFF` si vous souhaitez utiliser le récepteur sans GPS.

## Capturer et cartographier des signaux avec Autosave

La méthode la plus pratique pour cartographier des signaux consiste à combiner **le GPS RPC (ou UART)** avec
**`Autosave`**, afin de ne pas avoir à enregistrer chaque signal manuellement pendant vos déplacements.

![Configuration Read Config de Sub-GHz WarDriving avec Autosave activé](/screens/subghz/wardriving_config.png)

1. Connectez votre Flipper à **qUnleashed** en BLE (autorisation de localisation accordée, application lancée), ou
   branchez votre module GPS UART.
2. Dans `Radio Settings`, réglez `GPS source` sur `RPC` (ou `NMEA` / `Ubox`). Activez éventuellement
   `Protocol Names: ON` pour préfixer les noms de fichiers enregistrés avec le nom du protocole.
3. Ouvrez `Read`, appuyez sur <kbd>←</kbd> (`Config`) et passez **`Autosave: ON`**.
4. Dans ce même menu `Config`, réglez le récepteur pour votre trajet :
   - `Frequency` & `Modulation`, ou activez `Hopping` (réglez un seuil RSSI de `-90dBm` à `-40dBm`) pour balayer
     automatiquement plusieurs fréquences.
   - `Remove Duplicates: ON` pour éviter d'enregistrer encore et encore le même signal (vous pouvez aussi appuyer sur
     <kbd>OK</kbd> sur cette ligne pour dédoublonner la liste actuelle immédiatement).
   - `Delete Old Signals on Full Memory: ON` afin que les longues sessions continuent à capturer au lieu de saturer
     la RAM.
   - Les filtres `Ignore ...` (`ReversRB2`, `Alarms`, `Sensors`, `Princeton`, `Nice Flor-S / Nice One`) pour ignorer les
     appareils bruyants que vous ne voulez pas sur votre carte.
   - `Lock Keyboard` si vous mettez le Flipper dans une poche ou sur un support (déverrouillage en appuyant trois fois
     sur <kbd>Back</kbd>).
5. Revenez sur `Read` et attendez d'obtenir un fix GPS avant de vous déplacer.

### Indicateurs d'état GPS pendant la réception

- **LED d'état :** clignote en **vert** lorsque le GPS a un fix (`Sats > 0`), en **rouge** lorsque le GPS est activé
  mais n'a pas encore de fix, et en **cyan** lorsque `GPS source` est sur `OFF`.
- **Compteur en bas à droite :** alterne chaque seconde entre le nombre de signaux capturés et le nombre de satellites
  en direct lorsque le GPS est activé.

### Contrôles dans `Read`

| Bouton | Action |
|---|---|
| <kbd>←</kbd> | Ouvrir `Config` |
| <kbd>↑</kbd> / <kbd>↓</kbd> | Parcourir les signaux capturés (affiche brièvement l'heure de capture) |
| <kbd>OK</kbd> | Ouvrir les détails du signal (`< Geo`, `Send`, `Save >`) |
| Maintien de <kbd>OK</kbd> | Émettre rapidement le signal sélectionné |
| Maintien de <kbd>→</kbd> | Supprimer le signal sélectionné de la liste de la session |

## Afficher les informations géographiques sur le Flipper

Ouvrez n'importe quel signal capturé depuis `Read` et appuyez sur <kbd>←</kbd> (`Geo`), ou ouvrez un fichier enregistré
depuis `Saved` et choisissez `Geographic info` :

![Écran Geographic info de Sub-GHz WarDriving affichant les coordonnées de capture, les satellites en direct, la distance et la direction](/screens/subghz/wardriving_geo.png)

L'écran affiche les coordonnées où le signal a été capturé (`Captured at`), votre nombre actuel de satellites (`Sats`),
la **distance** en direct (`m` / `km`) et la **direction** sur 8 points cardinaux (`Dir`) depuis votre position actuelle
vers le lieu de capture, ainsi que l'heure GPS UTC actuelle.

## Consulter votre carte de signaux plus tard

Chaque signal enregistré est un fichier `.sub` standard contenant les coordonnées `Lat:` / `Lon:` intégrées ; vous
pouvez donc consulter et réutiliser vos captures à trois endroits :

- **Sur ordinateur — [map.unleashedflip.com](https://map.unleashedflip.com) :** ouvrez l'outil web (voir
  [Outils web](/fr/mobile/web-tools)) et chargez les fichiers `.sub` depuis `/ext/subghz/wardriving/` et
  `/ext/subghz/wardriving/autosaved/` pour placer tous les signaux capturés sur une carte interactive.
- **Dans [qUnleashed](/fr/mobile/qunleashed-app) :** synchronisez l'archive de votre Flipper — les captures de
  wardriving (autosaves compris) apparaissent dans `Archive → Wardriving`, et tous les fichiers géolocalisés sont
  affichés sous forme de repères sur la carte dans `Tools → Saved Locations`.
- **Sur le Flipper — [Nearby Files](/fr/apps/nearby-files) :** ouvrez `Apps → GPIO → Nearby Files` pour trier
  automatiquement vos fichiers `.sub` de wardriving par distance depuis votre position actuelle et ouvrir/émuler les
  plus proches en quelques secondes.

## Où les fichiers sont stockés

| Chemin | Contenu |
|---|---|
| `/ext/subghz/wardriving/` | Fichiers `.sub` de wardriving enregistrés manuellement |
| `/ext/subghz/wardriving/autosaved/` | Signaux enregistrés automatiquement lorsque `Autosave` est sur `ON` |

## Pages liées

- [Nearby Files](/fr/apps/nearby-files) — parcourir les fichiers Sub-GHz, NFC, RFID et iButton géolocalisés triés par distance
- [Application compagnon qUnleashed](/fr/mobile/qunleashed-app) — fournit le GPS RPC en BLE et affiche les emplacements enregistrés
- [Outils web](/fr/mobile/web-tools) — inclut [map.unleashedflip.com](https://map.unleashedflip.com)
- [Sub-GHz Read](/fr/subghz/read) et [Réglages](/fr/subghz/settings)
