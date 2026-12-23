---
title: Clés et supports vierges
order: 25
original: [https://github.com/DarkFlippers/unleashed-firmware/blob/dev/documentation/iButtonBlanks.md, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/lib/ibutton/protocols/blanks]
sources: [unleashed-docs, unleashed-src]
---
# iButton : quelle clé écrire sur quel support vierge

Une clé iButton (clé d’interphone ou de porte) ouvre une serrure en envoyant son ID ou son code. Le Flipper peut
copier cet ID ou ce code sur un **support vierge** — une clé réinscriptible vendue pour faire des copies. Un support
vierge ne fonctionne qu’avec certains types de clés : consultez donc le tableau avant d’en acheter ou d’en écrire un.

## Termes utilisés ici

- **Type de clé** : le genre de clé que vous copiez — Dallas, Cyfral ou Metakom. Le Flipper l’affiche après
  `iButton → Read`, par exemple `Dallas DS1990`. Les clés Dallas moins courantes apparaissent comme
  `Dallas (non-specific)`.
- **Family code** : les deux premiers caractères d’un ID Dallas. Ils indiquent le modèle de clé : un ID qui commence
  par `01` est une DS1990.
- **Support vierge** : la clé sur laquelle vous écrivez. Demandez le modèle au vendeur, car il est rarement imprimé sur
  la clé.
- **Protocole d’écriture** : la méthode utilisée par le Flipper pour écrire un support vierge. Un même protocole peut
  convenir à plusieurs modèles de supports vierges. Le Flipper trouve le bon tout seul : vous n’avez donc besoin de ce
  nom que pour les [réglages](#turn-write-protocols-on-and-off).

## Clés et supports vierges {#keys-and-blanks}

Cherchez votre type de clé à gauche. N’importe quel support vierge listé en face convient. Vérifiez le nom complet du
modèle avant d’acheter : `RW057C+` et `RW057CM+`, par exemple, sont des supports vierges différents.

Si une cellule comporte plusieurs lignes, le support vierge et le protocole d’écriture sur la même ligne vont ensemble.

| Votre clé | Supports vierges utilisables | Protocole d’écriture | Remarques |
|---|---|---|---|
| Cyfral | RW057C+, RW057CM+, RW057CM3, RW057CM4, RW23 | RW057CM | |
| Cyfral | TM01A | TM01x | [Verrouillé après l’écriture](#tm01a) |
| Metakom | RW057CM+, RW057CM3, RW057CM4 | RW057CM | |
| Metakom | TM01A | TM01x | [Verrouillé après l’écriture](#tm01a) |
| DS1990 (family code `01`) | Arctic Bear<br>RW1990.1, TM08v2<br>RW1990.2<br>TM01A<br>TM2004 (RW2004) | Arctic Bear<br>RW1990.1<br>RW1990.2<br>TM01x<br>TM2004 | La clé Dallas la plus courante |
| DS1420 (family code `81`) | RW1990.1, TM08v2<br>RW1990.2<br>TM2004 (RW2004) | RW1990.1<br>RW1990.2<br>TM2004 | |
| DS1971 (`14`), DS1992 (`08`), DS1996 (`0C`) | TM2004 (RW2004) | TM2004 | [Seul l’ID est copié](#keys-with-memory) |
| Autres clés Dallas, affichées comme `(non-specific)`, par exemple DS1994 (`04`) | TM01A<br>TM2004 (RW2004) | TM01x<br>TM2004 | Seul l’ID est copié |

::: warning
N’essayez pas d’écrire une clé Cyfral ou Metakom sur un support vierge RW1990.1 ou TM08v2. Il ne peut pas émettre ces
codes : l’écriture ne réussit jamais, et l’ID déjà présent sur le support vierge peut être écrasé.
:::

## Comment écrire un support vierge

1. Lisez votre clé avec `iButton → Read`, appuyez sur **More** et choisissez **Save**. Avec une clé enregistrée, vous
   pourrez réessayer si la copie ne fonctionne pas.
2. Ouvrez-la dans `iButton → Saved` et choisissez **Write ID**.
3. Maintenez le support vierge sur les contacts iButton du Flipper. Gardez-le immobile jusqu’à l’écran de réussite, qui
   affiche le nom du **protocole d’écriture**, et non celui du modèle de support vierge.
4. Retirez le support vierge, puis lisez-le avec `iButton → Read`. Il doit afficher le même ID ou le même code.

Si l’écriture échoue, le Flipper n’affiche aucune erreur : il reste sur **Writing ID** et continue d’essayer. Si rien
ne se passe au bout d’environ 30 secondes, appuyez sur <kbd>Back</kbd> et vérifiez que :

- le support vierge figure bien pour votre clé dans le tableau ;
- son protocole d’écriture est [activé](#turn-write-protocols-on-and-off) ;
- le support vierge n’est pas un [TM01A verrouillé](#tm01a).

## Activer et désactiver les protocoles d’écriture {#turn-write-protocols-on-and-off}

Chaque protocole d’écriture dispose d’un interrupteur **ON**/**OFF** dans `iButton → Settings → Write Blanks`. Tous
sont activés par défaut, et la plupart des utilisateurs peuvent les laisser ainsi. Le Flipper essaie un par un ceux qui
correspondent à votre clé.

Si vous connaissez le support vierge dont vous disposez, vous pouvez ne laisser activé que son protocole. L’écriture
peut alors être plus rapide, et le support ne reçoit pas de commandes destinées à d’autres types. Réactivez les autres
avant d’utiliser un autre support vierge.

Si le Flipper affiche `No enabled blank can write this key` ou `No blanks enabled`, activez un protocole listé pour
votre clé dans le tableau.

## Remarques sur les supports vierges

### TM01A {#tm01a}

**Pourquoi il faut l’effacer.** Une écriture Cyfral ou Metakom verrouille le support vierge. Il fonctionne comme une
clé, mais ne peut plus être réécrit. Effacez-le d’abord si vous voulez y placer une autre clé ou si vous avez écrit la
mauvaise. Une écriture Dallas ne le verrouille pas, il n’y a donc rien à effacer.

**Comment l’effacer :**

1. Ouvrez `iButton → Extra Actions → Erase TM01x`.
2. Maintenez le support vierge sur les contacts iButton du Flipper. Gardez-le immobile jusqu’à `Successfully erased!`.
3. Écrivez la nouvelle clé avec **Write ID**. Un support vierge effacé accepte toutes les clés listées pour le TM01A
   dans le [tableau](#keys-and-blanks).

Si un autre message apparaît :

- **Nothing to Erase** : le support vierge n’est pas verrouillé. Vous pouvez l’écrire immédiatement.
- **Cannot Erase** : le contact était mauvais ou il ne s’agit pas d’un TM01x. Appuyez sur <kbd>Back</kbd>, rouvrez
  **Erase TM01x** et réessayez.

### Supports vierges utilisant le protocole RW057CM

- Une écriture prend environ 3 secondes.
- Ils peuvent être réécrits sans effacement préalable.

### RW1990.1 et TM08v2

- Certains de ces supports vierges demandent une écriture plus lente, qui prend environ 10 secondes, parfois davantage.
  Le Flipper bascule sur ce mode tout seul. Continuez simplement à maintenir le support vierge.

## Clés à mémoire {#keys-with-memory}

Les DS1971, DS1992 et DS1996 stockent des données en plus de leur ID. Le menu de la clé propose deux actions d’écriture,
et aucune ne réalise une copie complète :

- **Write ID** copie uniquement l’ID, sur un support vierge TM2004 (RW2004).
- **Full Write on Same Type** copie uniquement la mémoire, vers une autre clé du même modèle, par exemple d’une DS1992
  vers une autre DS1992. Cette clé conserve son propre ID. Le Flipper ne vérifie pas le modèle : assurez-vous donc qu’il
  correspond. Les réglages **Write Blanks** ne s’appliquent pas ici.

## Voir aussi

- [Écriture sur supports vierges](/fr/ibutton/write) · [Protocoles pris en charge](/fr/ibutton/protocols) · [Lecture des clés](/fr/ibutton/read)
