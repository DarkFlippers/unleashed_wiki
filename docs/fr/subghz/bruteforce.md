---
title: Sub-GHz Bruteforce
order: 150
original: [https://github.com/DarkFlippers/unleashed-firmware/blob/dev/ReadMe.md, https://github.com/derskythe/flipperzero-subbrute, https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subbrute]
sources: [unleashed-readme, unleashed-src]
---
# Sub-GHz Bruteforce

**Sub-GHz Bruteforce** est une application de force brute sur les codes statiques, développée par l'équipe Unleashed.
Elle parcourt les codes possibles d'un protocole à code fixe et les émet l'un après l'autre. Vous pouvez utiliser un
protocole préconfiguré de sa liste (CAME, NICE, Ansonic, Holtek HT12X, Chamberlain, Linear / Linear Delta 3, UNILARM,
SMC5326, PT2260, PT2262), ou charger votre propre fichier `.sub` et choisir 1 ou 2 octets à faire varier.

::: warning
À n'utiliser que sur votre propre matériel ou avec une autorisation explicite. Attaquer par force brute le portail ou la
barrière d'autrui est illégal dans la plupart des pays.
:::

::: tip Unleashed
L'application ne fait pas partie de l'image du firmware et n'est pas dans l'arborescence des sources. Elle est distribuée
comme application externe (`.fap`) dans le pack Unleashed Base, compilée depuis
[xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins). Installez le pack (voir
[Applications sur la carte SD](/fr/apps/sd-card-apps)) et cherchez-la sous `Apps → Sub-GHz → Sub-GHz Bruteforcer`.
:::

## Quand c'est pertinent

- **Uniquement pour les codes statiques (fixes).** La force brute ne fonctionne que si le récepteur accepte indéfiniment
  le même code, comme avec les télécommandes à interrupteurs DIP de type CAME 12-bit, Nice Flo 12-bit, Princeton et
  similaires. Un récepteur à code tournant (KeeLoq, Nice Flor-S, CAME Atomo et autres) n'accepte jamais un code deviné :
  la force brute y est donc inutile (voir [Codes tournants](/fr/subghz/rolling-codes)).
- **Vous avez perdu la télécommande de votre propre installation à code fixe** et vous ne connaissez pas son code, ou
  vous voulez tester la rapidité avec laquelle votre système à code fixe peut être deviné.

Si vous disposez encore d'une télécommande fonctionnelle, il est beaucoup plus rapide de simplement la
[lire](/fr/subghz/read).

## Utilisation

### Protocoles préconfigurés

1. Ouvrez `Apps → Sub-GHz → Sub-GHz Bruteforcer`.
2. Choisissez un protocole et une fréquence avec <kbd>↑</kbd>/<kbd>↓</kbd> (`CAME 12bit 433MHz` par défaut).
3. Facultatif : réglez le nombre de répétitions de chaque code avec <kbd>←</kbd>/<kbd>→</kbd> (`1`–`100` ; les valeurs
   modifiées s'affichent sous forme `xN` à droite).
4. Appuyez sur <kbd>OK</kbd> pour ouvrir l'écran d'attaque, puis de nouveau sur <kbd>OK</kbd> pour lancer l'émission.
   Gardez le Flipper près du récepteur jusqu'à ce qu'il réagisse.

### Votre propre fichier `.sub`

1. Enregistrez d'abord un signal du protocole statique visé, par exemple avec [Read](/fr/subghz/read) ou
   [Add Manually](/fr/subghz/add-manually).
2. Dans Sub-GHz Bruteforcer, descendez jusqu'à **BF existing dump** tout en bas de la liste et sélectionnez votre
   fichier `.sub`.
3. Utilisez <kbd>←</kbd>/<kbd>→</kbd> pour sélectionner l'octet à faire varier, et appuyez sur <kbd>↑</kbd> pour
   basculer entre **One byte** (256 codes) et **Two bytes** (65 536 codes). Tous les autres octets restent tels qu'ils
   sont dans le fichier.
4. Appuyez sur <kbd>OK</kbd> pour ouvrir l'écran d'attaque, puis sur <kbd>OK</kbd> pour démarrer.

## Commandes de l'écran d'attaque

Lorsque l'attaque est **en pause** (à l'arrêt) :

| Bouton | Action |
|---|---|
| <kbd>OK</kbd> | **Démarrer** le balayage par force brute (en cours d'exécution, <kbd>OK</kbd> ou <kbd>Back</kbd> l'arrête) |
| <kbd>←</kbd> / <kbd>→</kbd> | Faire avancer ou reculer le code courant de `-1` / `+1` (maintenir pour sauter de `-50` / `+50`) |
| <kbd>↓</kbd> | Réémettre manuellement une fois le code courant (**Resend**) |
| Appui court <kbd>↑</kbd> (`Save`) | Enregistrer le code courant en fichier `.sub` dans `/ext/subghz/` |
| **Maintenir <kbd>↑</kbd>** | **Ouvrir le menu Extra Settings** pour le protocole courant |

## Paramètres supplémentaires (maintenir <kbd>↑</kbd>) {#extra-settings}

Sur l'écran d'attaque (hors émission), **maintenez <kbd>↑</kbd>** pour ouvrir le menu **Extra Settings** propre au
protocole. L'indication à l'écran n'affiche que `Save` pour un appui court : il est donc facile de passer à côté de
l'appui long sur <kbd>↑</kbd>.

Au départ, le menu n'affiche que **TimeDelay** et **Show Extra**. Sélectionnez **Show Extra** et appuyez sur
<kbd>OK</kbd> pour faire apparaître le reste des réglages (ils restent dépliés pour le reste de la session). Modifiez
n'importe quelle valeur avec <kbd>←</kbd>/<kbd>→</kbd> ; appuyer sur <kbd>Back</kbd> enregistre automatiquement vos
changements **par protocole** dans `/ext/apps_data/subghz_bruteforcer/bruteforcer.settings`.

| Réglage | Plage / valeur par défaut | Quand il s'affiche | Rôle |
|---|---|---|---|
| **TimeDelay** | `0`–`255` ms (`6` par défaut) | Toujours | Pause entre deux codes consécutifs pendant un balayage. `0` émet en continu à vitesse maximale ; des valeurs plus élevées laissent aux récepteurs lents le temps de décoder chaque trame sans manquer le bon code. |
| **Show Extra** | Action (<kbd>OK</kbd>) | Jusqu'à ouverture | Déplie le menu pour afficher **Repeats**, **Te** (si pris en charge) et **PT2262Code** (pour PT2262) pour la session en cours. |
| **Repeats** | `1`–`100` (`3`–`5` par défaut selon le protocole) | Après **Show Extra** | Nombre de fois que chaque code est émis à chaque pas. Synchronisé avec <kbd>←</kbd>/<kbd>→</kbd> sur la liste principale des protocoles. Des valeurs plus élevées aident les récepteurs exigeants à déclencher de façon fiable, au prix d'un balayage plus lent. |
| **Te** | `100`–`600` µs (valeur par défaut du protocole) | Après **Show Extra**, sur les protocoles dotés d'une valeur `TE` (Holtek HT12X, UNILARM, SMC5326, PT2260, PT2262, ou un fichier `.sub` chargé avec `TE`) | Remplace la durée d'impulsion de base du protocole (`TE`, en microsecondes). Utile lorsque l'oscillateur d'une télécommande dérive par rapport au timing standard (fréquent sur les clones Princeton/PT2262). Enregistré par protocole intégré ; pour un fichier `.sub` chargé, ne s'applique qu'au fichier courant. |
| **PT2262Code** | `0001`, `0010`, `0100`, `1000`, `1100`, `0F00`, `00F0`, `F000`, `1001` (`0001` par défaut) | Après **Show Extra**, uniquement sur les protocoles **PT2262** 24 bits | Choisit le code bouton (« ouverture ») sur 4 symboles ajouté après les 8 interrupteurs DIP trois états, afin de correspondre au canal bouton attendu par votre récepteur. Enregistré par emplacement de protocole PT2262. |

## Conseils et erreurs fréquentes

- **Mauvaise fréquence ou mauvaise modulation** : le récepteur n'entend rien. Vérifiez d'abord la bande avec le
  [Frequency Analyzer](/fr/subghz/frequency-analyzer).
- **Le récepteur manque le code** : augmentez **Repeats** (avec <kbd>→</kbd> dans la liste des protocoles ou dans Extra
  Settings) et augmentez **TimeDelay** (maintenez <kbd>↑</kbd> sur l'écran d'attaque) afin que les trames n'arrivent pas
  trop rapprochées.
- **Une télécommande PT2262 / DIP ne déclenche pas** : maintenez <kbd>↑</kbd> → **Show Extra** et essayez un autre canal
  bouton **PT2262Code**, ou ajustez finement **Te** si l'oscillateur du récepteur s'écarte du timing standard.
- **L'attaque dure longtemps** : le nombre de codes croît exponentiellement avec le nombre de bits. Les codes de 12 bits
  sont rapides, alors que des clés plus longues peuvent demander un temps déraisonnable. Réduisez l'espace de recherche
  en n'attaquant par force brute que les 1 à 2 octets inconnus de votre propre fichier `.sub`.
- **L'émission est bloquée** : la fréquence est en dehors de la plage autorisée. Voir
  [Fréquences](/fr/subghz/frequencies).

## Pages liées

- [Sub-GHz Bruteforcer (fiche du pack d'applications)](/fr/apps/pack/subghz_bruteforcer)
- [Systèmes pris en charge](/fr/subghz/supported-systems) : quels protocoles sont statiques
- [Add Manually](/fr/subghz/add-manually)
- [Format de fichier .sub](/fr/subghz/file-format)
