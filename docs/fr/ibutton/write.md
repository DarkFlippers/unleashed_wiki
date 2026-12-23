---
title: Écriture sur supports vierges
order: 20
original: [https://docs.flipper.net/zero/ibutton/write, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/documentation/iButtonBlanks.md, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/main/ibutton, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/lib/ibutton, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/lib/ibutton/protocols/blanks]
sources: [unleashed-src, unleashed-docs, flipper-docs]
---
# Écrire des clés iButton sur des supports vierges

Les clés iButton d’origine ont un ID usine qui ne peut pas être modifié. Pour en copier une, il vous faut un **support
vierge** — une clé réinscriptible dont l’ID est programmable. Le Flipper Zero propose deux modes d’écriture :

- **Write ID** — écrit l’ID (la ROM / le code) sur un support vierge. C’est le cas classique du « je veux une copie de
  ma clé d’interphone ».
- **Full Write on Same Type** — réservé aux DS1992, DS1996 et DS1971 : copie le contenu de la **mémoire** vers une
  autre clé authentique du même type (DS1992 → DS1992). La clé cible conserve son propre ID.

## Supports vierges pris en charge

Voir [Clés et supports vierges](/fr/ibutton/blanks) pour le tableau complet de compatibilité clé-support par modèle
commercial.

| Protocole d’écriture (dans Settings) | Supports vierges | Ce qu’il écrit | Remarques |
|---|---|---|---|
| **RW1990.1** | RW1990.1, TM08v2 | ID DS1990, DS1420 | Bits inversés ; bascule automatiquement sur une écriture multi-passes plus lente (~10 s ou plus) pour les supports qui subissent une chute de tension en cours d’écriture |
| **RW1990.2** | RW1990.2 | ID DS1990, DS1420 | Variante RW1990 non inversée |
| **Arctic Bear** | Arctic Bear | ID DS1990 (`01`) | Identifie le support vierge avant d’écrire afin de ne pas toucher aux autres supports |
| **TM2004** | TM2004 (RW2004) | ID de DS1990, DS1420, DS1992, DS1996, DS1971 et 1-Wire générique | Seul l’ID est écrit, même si le support a de la mémoire |
| **RW057CM** | RW057C+, RW057CM+, RW057CM3, RW057CM4, RW23 | **Cyfral** (les 5 modèles), **Metakom** (RW057CM+, RW057CM3, RW057CM4) | Prend ~3 s ; réinscriptible sans effacement |
| **TM01x** | TM01A | DS1990, Dallas générique `(non-specific)`, **Cyfral**, **Metakom** | Cyfral/Metakom verrouille le support jusqu’à son effacement avec **Extra Actions → Erase TM01x** |

Le Flipper essaie chaque protocole d’écriture activé qui convient à votre clé : vous n’avez généralement pas besoin
d’en choisir un manuellement.

::: tip Unleashed
- **Settings → Write Blanks** permet d’activer ou de désactiver chaque protocole d’écriture (les 6 sont sur ON par défaut).
- L’écran d’écriture indique quel protocole d’écriture est en cours d’essai, et l’écran de réussite nomme celui qui l’a
  accepté (par exemple *Written to TM2004!*).
- Les clés **Cyfral et Metakom** peuvent être écrites sur des supports vierges **RW057CM** (réinscriptibles) et
  **TM01x** (effaçables via **Extra Actions → Erase TM01x**).
- Les supports **Arctic Bear** (pour DS1990) ainsi que l’écriture sur **TM01x** des clés Dallas génériques
  `(non-specific)` sont également pris en charge.
:::

::: warning N’écrivez pas de Cyfral / Metakom sur un RW1990.1 ou un TM08v2
Ne présentez pas un support vierge RW1990.1 ou TM08v2 pendant une écriture Cyfral ou Metakom. Il ne peut pas émettre de
codes Cyfral/Metakom, donc l’écriture ne réussit jamais — et comme RW057CM emploie des commandes d’écriture RW1990.1,
l’ID déjà stocké sur le support vierge peut être écrasé.
:::

::: warning Le TM01x (TM01A) se verrouille après Cyfral / Metakom — effacez-le pour le réutiliser
Pour Cyfral et Metakom, le support vierge TM01x est écrit, relu, comparé, puis **verrouillé** (finalisé) en mode Cyfral
ou Metakom. Tant qu’il est verrouillé, il fonctionne comme une clé mais ne répond plus en 1-Wire et ne peut plus être
réécrit tant que vous ne l’avez pas déverrouillé avec `iButton → Extra Actions → Erase TM01x`. Si la vérification
échoue, le support n’est pas verrouillé et reste inscriptible. Un ID Dallas écrit sur un TM01x ne le verrouille pas.

Les clés Metakom à parité incorrecte sont refusées (*Invalid Metakom key: odd parity in byte N*).
:::

## Write ID

1. Ouvrez la clé : `Saved` → clé → **Write ID** (ou **More → Write ID** après une lecture).

   ![Menu d’une clé enregistrée avec Emulate, Write ID, Edit et Rename](/screens/ibutton/saved_menu.png)

2. L’écran affiche **Writing ID**, `[Protocol]`, le nom de la clé (ou *Unsaved Key*) et, entre parenthèses, le protocole
   d’écriture en cours d’essai — par exemple `(RW1990.1)`.

   ![Écran Writing ID avec le protocole [DS1990], le nom de la clé et le support tenté, (RW1990.1)](/screens/ibutton/write.png)

3. Présentez le support vierge sur la **partie plate** de la plage (broche de données de gauche + masse du milieu),
   comme pour une lecture. Maintenez-le immobile.
4. Le Flipper essaie chaque protocole d’écriture activé capable de porter cette clé, puis vérifie le résultat.
5. **Written to RW1990.2!** (ou *Successfully written!*) — c’est terminé. L’écran affiche le nom du protocole
   d’écriture, pas nécessairement le modèle commercial du support vierge.
6. Retirez le support vierge et lisez-le avec `iButton → Read` pour vérifier qu’il affiche le même ID ou le même code.

Si une écriture échoue, le Flipper n’affiche aucune erreur et reste sur **Writing ID**. Si rien ne se passe pendant
environ 30 secondes, appuyez sur <kbd>Back</kbd> et vérifiez que le support vierge figure dans
[Clés et supports vierges](/fr/ibutton/blanks), que son protocole d’écriture est sur ON dans Settings et (pour un
TM01A) que le support n’est pas verrouillé.

## Effacer un support vierge TM01x (TM01A) verrouillé {#erase-tm01x}

Un support vierge TM01A verrouillé en Cyfral ou Metakom doit être effacé avant de pouvoir y écrire une autre clé :

1. Allez dans `Main Menu → iButton → Extra Actions → Erase TM01x`.
2. Présentez le support vierge sur la **partie plate** de la plage et maintenez-le immobile jusqu’à l’apparition de
   **Successfully erased!**.
3. Écrivez la nouvelle clé avec **Write ID**. Un TM01A effacé accepte toute clé listée pour lui dans
   [Clés et supports vierges](/fr/ibutton/blanks) (DS1990, Dallas générique, Cyfral ou Metakom).

Autres messages sur l’écran d’effacement :

- **Nothing to Erase** (*This key already answers as Dallas*) — le support vierge n’est pas verrouillé ; écrivez-le
  directement.
- **Cannot Erase** — mauvais contact, ce n’est pas un support vierge TM01x ou le déverrouillage a échoué ; appuyez sur
  <kbd>Back</kbd>, rouvrez **Erase TM01x** et réessayez.
- **Erase TM01x missing. Update the SD resources** — réinstallez le firmware avec la carte SD insérée afin d’installer
  le plugin.

## Full Write on Same Type

1. `Saved` → clé DS1992 / DS1996 / DS1971 → **Full Write on Same Type**.
2. L’écran affiche **Full Writing**. Présentez une clé authentique du **même** modèle (ex. DS1992 → DS1992).
3. La mémoire est écrite ; la clé cible conserve son propre ID. Le Flipper ne vérifie pas le modèle cible : assurez-vous
   donc qu’il correspond. Ce mode n’utilise pas le réglage **Write Blanks**.

## Settings → Write Blanks

`Main Menu → iButton → Settings → Write Blanks` liste **RW1990.1**, **RW1990.2**, **Arctic Bear**, **TM2004**,
**RW057CM** et **TM01x** avec **ON**/**OFF** (tous sur ON par défaut). Basculez l’état avec
<kbd>OK</kbd>/<kbd>←</kbd>/<kbd>→</kbd> ; le réglage est enregistré en quittant la page, dans
`/ext/ibutton/.ibutton.settings`. La commande CLI `ikey write` utilise le même réglage.

Si vous connaissez votre support vierge, ne laisser activé que son protocole d’écriture peut accélérer l’écriture et
éviter d’envoyer des commandes destinées à d’autres supports. Réactivez les autres avant d’utiliser un autre support
vierge.

Si la page signale *Settings page missing. Update the SD resources*, réinstallez le firmware avec la carte SD insérée.

## Erreurs

| Écran | Signification |
|---|---|
| **Cannot Write** — *No blanks enabled. Enable one in Settings* | Tous les protocoles d’écriture sur supports vierges sont sur OFF |
| **Cannot Write** — *No enabled blank can write this key* | Par exemple, seul RW1990 est activé pour une clé Metakom |
| **Cannot Write** — *This key cannot be written* (ou le motif propre au protocole, ex. parité impaire) | Les données de la clé ne sont pas valides pour une écriture |
| L’écran d’écriture reste affiché, la LED clignote | Aucun support compatible n’a encore réussi — vérifiez le contact, le modèle du support, les réglages Write Blanks ou si un TM01A est verrouillé |

## Dépannage

- **Contact.** Le centre du support vierge doit toucher la broche de données et sa couronne la broche de masse.
- **Écriture lente.** Les écritures RW057CM prennent environ 3 secondes ; certains supports RW1990.1 / TM08v2 basculent
  automatiquement vers une écriture multi-passes plus lente d’environ 10 secondes ou davantage — continuez à maintenir
  le support immobile.
- **Type de support inconnu.** Consultez [Clés et supports vierges](/fr/ibutton/blanks) et vérifiez que le protocole
  correspondant est sur ON. Certains supports bon marché sont de types que le Flipper ne sait pas programmer.
- **« Réussi », mais le lecteur refuse la copie.** Certains lecteurs filtrent les supports vierges (ils détectent le
  comportement propre aux clés réinscriptibles) — le Flipper n’y peut rien.
- **TM01x / TM01A verrouillé.** Un TM01A écrit en Cyfral ou Metakom est verrouillé et doit être déverrouillé avec
  `iButton → Extra Actions → Erase TM01x` avant de pouvoir être réécrit.

## Voir aussi

- [Clés et supports vierges](/fr/ibutton/blanks) · [Lecture](/fr/ibutton/read) · [Protocoles](/fr/ibutton/protocols) · [Ajout manuel](/fr/ibutton/add-manually)
