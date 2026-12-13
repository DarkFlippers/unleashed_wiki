---
title: Nearby Files
order: 135
original: [https://github.com/xMasterX/all-the-plugins/tree/main/base_pack/nearby_files, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/ReadMe.md]
sources: [unleashed-src, unleashed-readme]
---
# Nearby Files

**Nearby Files** (`Apps → GPIO → Nearby Files`) est un navigateur de fichiers piloté par GPS pour Flipper Zero. Il
analyse vos fichiers enregistrés **Sub-GHz**, **NFC**, **RFID 125 kHz** et **iButton**, ne retient que ceux qui
contiennent des coordonnées GPS, les trie **du plus proche au plus éloigné** de l'endroit où vous vous trouvez et ouvre
celui que vous choisissez directement dans son application native.

::: tip Unleashed
Nearby Files est inclus dans le pack **Base Apps** livré avec les builds Unleashed classiques et `e` (voir
[Applications fournies avec Unleashed](/fr/apps/catalog)). Elle fonctionne avec **qUnleashed** en Bluetooth/USB en mode
**RPC** ainsi qu'avec les modules GPS UART externes, et s'associe directement à
[Sub-GHz WarDriving](/fr/subghz/wardriving).
:::

## Fonctionnement

![Liste Nearby Files affichant les fichiers enregistrés triés par distance](/screens/apps/nearby_files_list.png)

1. Au lancement, l'application attend un fix GPS valide (`Waiting for GPS...` avec le nombre de satellites en direct),
   puis parcourt votre carte SD (`Calculating distances...`).
2. Chaque fichier pris en charge contenant des coordonnées valides est classé selon la distance à vol d'oiseau depuis
   votre position actuelle et affiché sous la forme `[15m] Name`, `[180m] Name`, `[1.3km] Name` ou `[23km] Name`.
3. Appuyez sur <kbd>OK</kbd> sur n'importe quel élément pour lancer directement l'application Flipper correspondante sur
   ce fichier. Lorsque vous quittez cette application, le Flipper vous ramène automatiquement dans Nearby Files.
4. Pendant que vous faites défiler la liste, Nearby Files ne la retrie volontairement **pas** en direct afin qu'une
   entrée ne saute jamais sous votre pouce au moment d'appuyer sur <kbd>OK</kbd>. Une fois déplacé vers un autre
   endroit, appuyez sur <kbd>Back</kbd> et choisissez `Refresh List`.

### Types de fichiers pris en charge

Nearby Files parcourt récursivement ces quatre dossiers (en ignorant les sous-dossiers `assets/` et les fichiers cachés
commençant par un point) :

| Dossier | Extension | S'ouvre dans |
|---|---|---|
| `/ext/subghz/` | `.sub` | Sub-GHz (inclut `/ext/subghz/wardriving/` et `/autosaved/`) |
| `/ext/nfc/` | `.nfc` | NFC |
| `/ext/lfrfid/` | `.rfid` | 125 kHz RFID |
| `/ext/ibutton/` | `.ibtn` | iButton |

## Menu et source GPS

Appuyez sur <kbd>Back</kbd> depuis la liste des fichiers (ou depuis l'écran d'attente du GPS) pour ouvrir le menu :

![Menu de Nearby Files : Refresh List, Add GPS to file, GPS Source](/screens/apps/nearby_files_menu.png)

| Entrée de menu | Rôle |
|---|---|
| `Refresh List` | Relire votre position GPS actuelle et réanalyser/retrier tous les fichiers géolocalisés |
| `Add GPS to file` | Enregistrer vos coordonnées GPS actuelles dans n'importe quel fichier `.sub`, `.nfc`, `.rfid` ou `.ibtn` existant |
| `GPS Source` | Basculer entre `Companion app (RPC)` et `UART module (NMEA)` |
| `GPS Baudrate` | Régler le débit UART (`4800`–`115200`, `9600` par défaut) ; verrouillé en mode RPC |
| `About` | Version de l'application et crédits |
| `Exit` | Fermer Nearby Files |

### Choisir la source GPS

![Sélection GPS Source dans Nearby Files avec Companion app (RPC) sélectionné](/screens/apps/nearby_files_gps_source.png)

#### Companion app (RPC) — GPS du téléphone en BLE ou USB

Choisissez **`Companion app (RPC)`** pour récupérer les coordonnées GPS depuis votre téléphone via l'application
compagnon **[qUnleashed](/fr/mobile/qunleashed-app)**, sans aucun matériel supplémentaire branché sur le Flipper.

::: important Prérequis sur le téléphone pour le mode RPC
- Connectez **[qUnleashed](/fr/mobile/qunleashed-app)** à votre Flipper en Bluetooth (BLE) ou en USB.
- Accordez l'**accès à la localisation** à qUnleashed sur votre téléphone.
- **Laissez qUnleashed ouvert** pendant que vous utilisez Nearby Files (si l'application est fermée ou déconnectée,
  Nearby Files affiche `No USB/BLE GPS` / `Connect companion GPS`).
:::

En mode RPC, `GPS Baudrate` est verrouillé (`Not used in RPC mode`).

#### UART module (NMEA) — module GPS externe

Choisissez **`UART module (NMEA)`** si vous avez un module GPS NMEA externe câblé sur le connecteur GPIO :

| Broche du module GPS | Broche GPIO du Flipper Zero |
|---|---|
| `VCC` | Broche `9` (`3.3V`) |
| `GND` | Broche `11` ou `18` (`GND`) |
| `TX` | Broche `14` (`RX`) |
| `RX` | Broche `13` (`TX`) |

Réglez `GPS Baudrate` selon votre module (la plupart des modules utilisent `9600`). En cas de conflit UART,
vérifiez que `Settings → Expansion Modules → Listen UART` est réglé sur `None`.

## Géolocaliser des fichiers existants (`Add GPS to file`)

Vous pouvez ajouter des coordonnées GPS à n'importe quelle clé ou télécommande déjà enregistrée — par exemple votre
badge NFC de bureau, le badge 125 kHz de votre immeuble, une clé iButton ou une télécommande de garage `.sub` :

1. Placez-vous près de la porte, de la barrière ou du lecteur et attendez que Nearby Files ait un fix GPS.
2. Appuyez sur <kbd>Back</kbd> pour ouvrir le menu et sélectionnez **`Add GPS to file`**.
3. Choisissez la catégorie (`SubGHz file`, `NFC file`, `LF RFID file` ou `iButton file`) puis sélectionnez le fichier.
4. Nearby Files écrit (ou met à jour) `Lat:` et `Lon:` avec 6 décimales directement dans le fichier.

Dans les fichiers `.sub`, `Lat:` et `Lon:` sont insérés juste avant `Protocol:` ; dans les fichiers `.nfc`, `.rfid` et
`.ibtn`, ils sont ajoutés à la fin.

### Format des coordonnées

Nearby Files reconnaît chacune de ces paires de champs dans un fichier Flipper (les valeurs nulles ou manquantes sont
ignorées) :

```text
Lat: 55.755826
Lon: 37.617300
```

`Latitude:` / `Longitude:` (ainsi que l'ancien `Latitute:`) sont également acceptés : les fichiers créés par
**[Sub-GHz WarDriving](/fr/subghz/wardriving)** ou modifiés à la main fonctionnent donc immédiatement.

## Utilisation avec Sub-GHz WarDriving et les outils de carte

- **[Sub-GHz WarDriving](/fr/subghz/wardriving) :** capturez des signaux avec `Autosave: ON` — chaque fichier `.sub`
  dans `/ext/subghz/wardriving/` est déjà géolocalisé et apparaît automatiquement dans Nearby Files dès que vous
  revenez dans le secteur.
- **Visionneuses de carte :** tout fichier `.sub`, `.nfc`, `.rfid` ou `.ibtn` marqué avec `Add GPS to file` (ou
  enregistré par WarDriving) peut aussi être affiché sur une carte sur
  **[map.unleashedflip.com](https://map.unleashedflip.com)** ou dans **[qUnleashed](/fr/mobile/qunleashed-app)**
  (`Tools → Saved Locations`).

## Où les réglages sont stockés

| Chemin | Contenu |
|---|---|
| `/ext/apps_data/nearby_files/config.bin` | Source GPS et débit UART enregistrés |

## Pages liées

- [Sub-GHz WarDriving](/fr/subghz/wardriving) — capturer et géolocaliser automatiquement des signaux Sub-GHz
- [Application compagnon qUnleashed](/fr/mobile/qunleashed-app) — GPS RPC en BLE et `Tools → Saved Locations`
- [Outils web](/fr/mobile/web-tools) — [map.unleashedflip.com](https://map.unleashedflip.com)
- [Applications fournies avec Unleashed](/fr/apps/catalog)
