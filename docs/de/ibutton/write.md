---
title: Auf Rohlinge schreiben
order: 20
original: [https://docs.flipper.net/zero/ibutton/write, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/documentation/iButtonBlanks.md, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/main/ibutton, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/lib/ibutton, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/lib/ibutton/protocols/blanks]
sources: [unleashed-src, unleashed-docs, flipper-docs]
---
# iButton-Schlüssel auf Rohlinge schreiben

Original-iButton-Schlüssel haben eine ab Werk festgelegte ID, die sich nicht ändern lässt. Zum Kopieren brauchst du
einen **Rohling** — einen wiederbeschreibbaren Schlüssel, dessen ID programmierbar ist. Flipper Zero hat zwei
Schreibmodi:

- **Write ID** — schreibt die ID (ROM bzw. Code) auf einen Rohling. Das ist das übliche „ich will eine Kopie meines
  Türsprechanlagen-Schlüssels“.
- **Full Write on Same Type** — nur für DS1992, DS1996 und DS1971: kopiert den **Speicherinhalt** auf einen anderen
  echten Schlüssel desselben Typs (DS1992 → DS1992). Der Zielschlüssel behält seine eigene ID.

## Unterstützte Rohlinge

Die vollständige Kompatibilitätstabelle nach handelsüblichem Rohlingmodell findest du unter
[Schlüssel und Rohlinge](/de/ibutton/blanks).

| Schreibprotokoll (in Settings) | Rohlinge | Schreibt | Hinweise |
|---|---|---|---|
| **RW1990.1** | RW1990.1, TM08v2 | IDs von DS1990, DS1420 | Invertierte Bits; schaltet bei Rohlingen, die beim Schreiben Spannungseinbrüche haben, automatisch auf langsameres Mehrfach-Schreiben (~10 s oder länger) um |
| **RW1990.2** | RW1990.2 | IDs von DS1990, DS1420 | Nicht invertierte RW1990-Variante |
| **Arctic Bear** | Arctic Bear | DS1990-IDs (`01`) | Identifiziert den Rohling vor dem Schreiben, damit andere Rohlinge unberührt bleiben |
| **TM2004** | TM2004 (RW2004) | IDs von DS1990, DS1420, DS1992, DS1996, DS1971 und generischem 1-Wire | Es wird nur die ID geschrieben, obwohl der Rohling Speicher hat |
| **RW057CM** | RW057C+, RW057CM+, RW057CM3, RW057CM4, RW23 | **Cyfral** (alle 5 Modelle), **Metakom** (RW057CM+, RW057CM3, RW057CM4) | Dauert ~3 s; ohne Löschen wiederbeschreibbar |
| **TM01x** | TM01A | DS1990, generisches Dallas `(non-specific)`, **Cyfral**, **Metakom** | Cyfral/Metakom sperrt den Rohling bis zum Löschen über **Extra Actions → Erase TM01x** |

Der Flipper probiert jedes aktivierte Schreibprotokoll, das zu deinem Schlüssel passt — normalerweise musst du keines
von Hand auswählen.

::: tip Unleashed
- Unter **Settings → Write Blanks** kannst du jedes Schreibprotokoll ein- und ausschalten (alle 6 sind standardmäßig ON).
- Der Schreibbildschirm zeigt, welches Schreibprotokoll gerade probiert wird, und der Erfolgsbildschirm nennt das
  Protokoll, das geklappt hat (zum Beispiel *Written to TM2004!*).
- **Cyfral und Metakom** lassen sich auf **RW057CM**- (wiederbeschreibbar) und **TM01x**-Rohlinge (löschbar über
  **Extra Actions → Erase TM01x**) schreiben.
- Außerdem werden **Arctic Bear**-Rohlinge (für DS1990) und das Schreiben generischer Dallas-`(non-specific)`-Schlüssel
  auf **TM01x** unterstützt.
:::

::: warning Kein Cyfral / Metakom auf RW1990.1 oder TM08v2 schreiben
Halte während eines Cyfral- oder Metakom-Schreibvorgangs keinen RW1990.1- oder TM08v2-Rohling an den Flipper. Er kann
keine Cyfral-/Metakom-Codes senden, sodass der Vorgang nie gelingt — und da RW057CM RW1990.1-Schreibbefehle nutzt, kann
die bereits auf dem Rohling gespeicherte ID überschrieben werden.
:::

::: warning TM01x (TM01A) wird nach Cyfral / Metakom gesperrt — zum Wiederverwenden löschen
Für Cyfral und Metakom wird der TM01x-Rohling beschrieben, zurückgelesen, verglichen und dann in den Cyfral- bzw.
Metakom-Modus **gesperrt** (finalisiert). Im gesperrten Zustand funktioniert er als Schlüssel, antwortet aber nicht mehr
auf 1-Wire und lässt sich erst wieder beschreiben, nachdem du ihn über `iButton → Extra Actions → Erase TM01x` entsperrt
hast. Schlägt die Verifikation fehl, wird der Rohling nicht gesperrt und bleibt beschreibbar. Eine auf einen TM01x
geschriebene Dallas-ID sperrt ihn nicht.

Metakom-Schlüssel mit falscher Parität werden abgewiesen (*Invalid Metakom key: odd parity in byte N*).
:::

## Write ID

1. Öffne den Schlüssel: `Saved` → Schlüssel → **Write ID** (oder nach dem Lesen **More → Write ID**).

   ![Menü eines gespeicherten Schlüssels mit Emulate, Write ID, Edit und Rename](/screens/ibutton/saved_menu.png)

2. Der Bildschirm zeigt **Writing ID**, `[Protocol]`, den Schlüsselnamen (oder *Unsaved Key*) und in Klammern das
   gerade probierte Schreibprotokoll — etwa `(RW1990.1)`.

   ![Bildschirm Writing ID mit dem Protokoll [DS1990], dem Schlüsselnamen und dem probierten Rohling (RW1990.1)](/screens/ibutton/write.png)

3. Halte den Rohling wie beim Lesen an den **flachen Teil** des Kontaktfelds (linker Daten-Pin + mittlere Masse).
   Halte ihn still.
4. Der Flipper probiert jedes aktivierte Schreibprotokoll, das diesen Schlüssel tragen kann, und überprüft das Ergebnis.
5. **Written to RW1990.2!** (oder *Successfully written!*) — fertig. Der Bildschirm zeigt den Namen des
   Schreibprotokolls, nicht unbedingt das handelsübliche Rohlingmodell.
6. Nimm den Rohling ab und lies ihn mit `iButton → Read`, um zu bestätigen, dass er dieselbe ID bzw. denselben Code
   anzeigt.

Schlägt ein Schreibvorgang fehl, zeigt der Flipper keinen Fehler und bleibt auf **Writing ID**. Passiert etwa
30 Sekunden lang nichts, drücke <kbd>Back</kbd> und prüfe, ob der Rohling unter
[Schlüssel und Rohlinge](/de/ibutton/blanks) aufgeführt ist, sein Schreibprotokoll in Settings auf ON steht und (bei
TM01A) der Rohling nicht gesperrt ist.

## Einen gesperrten TM01x- (TM01A-)Rohling löschen {#erase-tm01x}

Ein als Cyfral oder Metakom gesperrter TM01A-Rohling muss gelöscht werden, bevor du einen anderen Schlüssel darauf
schreiben kannst:

1. Öffne `Main Menu → iButton → Extra Actions → Erase TM01x`.
2. Halte den Rohling an den **flachen Teil** des Kontaktfelds und halte ihn still, bis **Successfully erased!**
   erscheint.
3. Schreibe den neuen Schlüssel mit **Write ID**. Ein gelöschter TM01A nimmt jeden Schlüssel an, der für ihn unter
   [Schlüssel und Rohlinge](/de/ibutton/blanks) aufgeführt ist (DS1990, generisches Dallas, Cyfral oder Metakom).

Weitere Meldungen auf dem Löschbildschirm:

- **Nothing to Erase** (*This key already answers as Dallas*) — der Rohling ist nicht gesperrt; du kannst ihn direkt
  beschreiben.
- **Cannot Erase** — schlechter Kontakt, kein TM01x-Rohling, oder der Rohling ließ sich nicht entsperren; drücke
  <kbd>Back</kbd>, öffne **Erase TM01x** erneut und versuche es noch einmal.
- **Erase TM01x missing. Update the SD resources** — installiere die Firmware mit eingesteckter SD-Karte neu, damit das
  Plugin installiert wird.

## Full Write on Same Type

1. `Saved` → DS1992-/DS1996-/DS1971-Schlüssel → **Full Write on Same Type**.
2. Der Bildschirm zeigt **Full Writing**. Halte einen echten Schlüssel **desselben** Modells an das Kontaktfeld (z. B.
   DS1992 → DS1992).
3. Der Speicher wird geschrieben; die ID des Ziels bleibt erhalten. Der Flipper prüft das Zielmodell nicht, achte also
   selbst darauf, dass es übereinstimmt. Dieser Modus nutzt die Einstellung **Write Blanks** nicht.

## Settings → Write Blanks

`Main Menu → iButton → Settings → Write Blanks` listet **RW1990.1**, **RW1990.2**, **Arctic Bear**, **TM2004**,
**RW057CM** und **TM01x** mit **ON**/**OFF** (standardmäßig alle ON). Umschalten mit
<kbd>OK</kbd>/<kbd>←</kbd>/<kbd>→</kbd>; gespeichert wird beim Verlassen, in `/ext/ibutton/.ibutton.settings`. Das
CLI-Kommando `ikey write` nutzt dieselbe Einstellung.

Wenn du weißt, welchen Rohling du hast, kann es das Schreiben beschleunigen, nur dessen Schreibprotokoll auf ON zu
lassen, und verhindert Befehle, die für andere Rohlinge gedacht sind. Schalte die anderen wieder ein, bevor du einen
anderen Rohling verwendest.

Meldet die Seite *Settings page missing. Update the SD resources*, installiere die Firmware mit eingesteckter SD-Karte
neu.

## Fehlermeldungen

| Bildschirm | Bedeutung |
|---|---|
| **Cannot Write** — *No blanks enabled. Enable one in Settings* | Alle Rohling-Schreibprotokolle sind OFF |
| **Cannot Write** — *No enabled blank can write this key* | z. B. nur RW1990 aktiviert bei einem Metakom-Schlüssel |
| **Cannot Write** — *This key cannot be written* (oder der Grund des Protokolls, z. B. ungerade Parität) | Die Daten des Schlüssels sind zum Schreiben ungültig |
| Schreibbildschirm bleibt stehen, LED blinkt | Noch kein passender Rohling erfolgreich beschrieben — Kontakt, Rohlingmodell, Write-Blanks-Einstellungen prüfen oder ob ein TM01A gesperrt ist |

## Fehlerbehebung

- **Kontakt.** Die Mitte des Rohlings muss den Daten-Pin, sein Rand den Masse-Pin berühren.
- **Langsames Schreiben.** RW057CM-Schreibvorgänge dauern etwa 3 Sekunden; manche RW1990.1-/TM08v2-Rohlinge wechseln
  automatisch auf ein langsameres Mehrfach-Schreiben von etwa 10 Sekunden oder länger — halte den Rohling einfach weiter
  still.
- **Unbekannter Rohling-Typ.** Prüfe [Schlüssel und Rohlinge](/de/ibutton/blanks) und stelle sicher, dass das passende
  Protokoll auf ON steht. Manche billigen Rohlinge sind von Typen, die der Flipper nicht programmieren kann.
- **„Erfolg“, aber das Lesegerät weist die Kopie ab.** Manche Lesegeräte filtern Rohlinge heraus (sie prüfen auf
  typisches Rohling-Verhalten) — dagegen kann der Flipper nichts machen.
- **Gesperrter TM01x / TM01A.** Ein als Cyfral oder Metakom beschriebener TM01A ist gesperrt und muss vor dem erneuten
  Beschreiben über `iButton → Extra Actions → Erase TM01x` entsperrt werden.

## Verwandte Seiten

- [Schlüssel und Rohlinge](/de/ibutton/blanks) · [Lesen](/de/ibutton/read) · [Protokolle](/de/ibutton/protocols) · [Manuell anlegen](/de/ibutton/add-manually)
