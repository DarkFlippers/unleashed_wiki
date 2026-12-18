---
title: Réglages du menu principal
order: 105
original: [https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/settings/main_menu_settings, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/applications/services/loader/loader_menu_config.h, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/system/menu_styles]
sources: [unleashed-src]
---
# Réglages du menu principal

**Main Menu → Settings → Main Menu** permet de personnaliser le menu principal du Flipper : changer le **style du menu**,
choisir la mise à l'échelle des icônes d'applications externes, **réorganiser** ou **masquer** les entrées intégrées, et
**épingler jusqu'à 30 applications `.fap` externes** juste à côté des outils intégrés.

::: tip Unleashed
Le firmware d'origine a un menu principal fixe. **Menu Style** se trouvait auparavant dans `Settings → Desktop`, et a
été déplacé ici avec l'édition complète de la disposition du menu.
:::

## Vue d'ensemble

![Réglages Main Menu affichant Style, Ext Icon, Reset to default et Add external app](/screens/settings/main_menu.png)

L'en-tête affiche **Main Menu** à gauche et une indication contextuelle à droite (`◄ ►`, `Hold:Reset`, `OK:Add`, `Hold:Hide`,
`Hold:Show`, `Hold:Del`, `OK:Move`, ou `▲▼` pendant le déplacement d'une entrée).

Les trois premières lignes contrôlent les options globales (séparées de la liste des entrées par une ligne pointillée) :

| Ligne | Valeurs / action | Rôle |
|---|---|---|
| **Style** | `Default` + styles installés | Change le style visuel du menu principal (plugins `menu_style_*.fal` dans `/ext/apps_data/loader/plugins/`). Affiche `Missing` si le fichier du style sélectionné a été supprimé, ou `Unknown` si la carte SD n'a pas pu être lue. Voir [Styles du menu principal](/fr/apps/menu-styles) |
| **Ext Icon** | `Zoom`, `Smooth`, `Frame`, `10px` | Façon dont l'icône 10×10 d'un `.fap` épinglé est rendue dans l'emplacement d'icône 14×14 du menu principal (voir ci-dessous) |
| **Reset to default** | **Maintenez <kbd>OK</kbd>** | Restaure l'ordre par défaut du menu intégré, réaffiche toutes les applications intégrées, retire toutes les applications `.fap` externes épinglées et réinitialise **Style** sur `Default` et **Ext Icon** sur `Zoom`. Un appui court sur <kbd>OK</kbd> ne fait rien afin d'éviter les réinitialisations accidentelles |
| **Add external app** | ouvre `/ext/apps/` | Parcourir la carte microSD et épingler n'importe quelle application `.fap` dans le menu principal (jusqu'à 30 applications épinglées) |

Changez **Style** ou **Ext Icon** avec <kbd>←</kbd> / <kbd>→</kbd> (ou appuyez sur <kbd>OK</kbd> pour passer à la
valeur suivante).

### Mise à l'échelle des icônes externes (`Ext Icon`)

Les entrées intégrées du menu principal ont des icônes en 14×14, tandis que les manifestes `.fap` stockent des icônes en
10×10. **Ext Icon** choisit comment les icônes des `.fap` épinglés sont mises à l'échelle lors de leur mise en cache
pour le menu principal :

| Mode | Apparence |
|---|---|
| `Zoom` | Mise à l'échelle au plus proche voisin vers 14×14 |
| `Smooth` | Mise à l'échelle par moyenne de zone vers 14×14 |
| `Frame` | Icône 10×10 non redimensionnée centrée dans un cadre arrondi de 1 px |
| `10px` | Icône 10×10 non redimensionnée centrée sans cadre |

## Réorganiser, masquer et épingler des applications

Sous `Add external app`, chaque entrée de votre menu principal est listée dans l'ordre numéroté :

![Liste des réglages Main Menu affichant une application EXT épinglée, une application intégrée affichée, une application intégrée masquée et Settings verrouillé](/screens/settings/main_menu_items.png)

### Indicateurs de ligne

| Indicateur | Signification |
|---|---|
| Carré plein (`■`) | Application intégrée **affichée** dans le menu principal |
| Carré vide (`□`) | Application intégrée **masquée** du menu principal |
| Cadenas (`🔒`) | **Settings** — peut être déplacé à n'importe quelle position, mais ne peut pas être masqué afin de toujours pouvoir annuler les changements |
| `EXT` | Application `.fap` externe épinglée depuis `/ext/apps/` |
| `N/A` | `.fap` épinglé qui n'a pas pu être lu (déplacé, supprimé ou problème de carte SD) ; conservé avec son nom et son icône en cache jusqu'à ce que vous le retiriez ou restauriez le fichier |

### Commandes

| Action | Comment faire |
|---|---|
| **Réorganiser une entrée** | Appuyez sur <kbd>OK</kbd> sur une entrée numérotée pour la saisir (la ligne se décale vers la droite et l'en-tête affiche `▲▼`). Déplacez avec <kbd>↑</kbd> / <kbd>↓</kbd>, puis appuyez sur <kbd>OK</kbd> pour la déposer — ou appuyez sur <kbd>Back</kbd> pour annuler et la remettre à sa place |
| **Masquer / afficher une application intégrée** | **Maintenez <kbd>OK</kbd>** jusqu'à ce que la barre de progression se remplisse (une courte vibration confirme). Ne s'applique pas à `Settings` |
| **Épingler un `.fap` externe** | Sélectionnez **Add external app** et appuyez sur <kbd>OK</kbd>, puis choisissez un `.fap` dans `/ext/apps/`. Les nouvelles entrées épinglées sont placées en position `1.` pour que vous puissiez immédiatement les déplacer où vous voulez. Choisir une application déjà épinglée saute vers son entrée existante |
| **Désépingler une application externe** | **Maintenez <kbd>OK</kbd>** sur une entrée `EXT` ou `N/A` jusqu'à ce que la barre de progression se remplisse |
| **Reset to default** | Sélectionnez **Reset to default** et **maintenez <kbd>OK</kbd>** jusqu'à ce que la barre de progression se remplisse (restaure l'ordre intégré, réaffiche toutes les entrées, retire les applications épinglées, réinitialise `Style` sur `Default` et `Ext Icon` sur `Zoom`) |
| **Enregistrer et appliquer** | Appuyez sur <kbd>Back</kbd> pour quitter **Main Menu** ; les modifications sont enregistrées automatiquement et le menu principal se reconstruit lorsque vous quittez **Settings** |

## Où la disposition est enregistrée

| Chemin | Contenu |
|---|---|
| `/int/.main_menu.settings` | Ordre enregistré du menu, indicateurs de masquage, mode `Ext Icon`, ainsi que les noms en cache et icônes 14×14 rendues des applications `.fap` épinglées |
| `/ext/apps_data/loader/plugins/` | Plugins de style du menu (`menu_style_*.fal`) |

- Comme les noms des applications épinglées et leurs icônes 14×14 rendues sont mis en cache dans
  `/int/.main_menu.settings`, l'ouverture du menu principal reste instantanée sans avoir à analyser les fichiers
  `.fap`. Si une application est mise à jour avec un nouveau nom ou une nouvelle icône, ouvrir **Settings → Main Menu**
  actualise son entrée en cache.
- Toute nouvelle application intégrée ajoutée par une mise à jour du firmware est insérée automatiquement (juste avant
  `Settings` lorsque `Settings` est en dernier, ou à la fin sinon).
- Les enregistrements écrivent d'abord une copie de secours (`/int/.main_menu.settings.tmp`) et vérifient un marqueur
  `!end` pour qu'une écriture interrompue n'efface jamais votre disposition. Si le fichier de disposition venait à être
  endommagé, l'application propose de récupérer ce qui peut être lu ou de réinitialiser la disposition par défaut.

## Pages liées

- [Paramètres](/fr/start/settings) — liste complète des entrées du menu Settings
- [Styles du menu principal](/fr/apps/menu-styles) — tous les styles disponibles (PS4, Wii, DSi, C64, CoverFlow, Grid, 3D, Macintosh…)
- [Bureau](/fr/start/desktop) — barre d'état, Quick Settings, Dummy Mode et applications favorites
- [Applications sur la carte SD (.fap)](/fr/apps/sd-card-apps)
