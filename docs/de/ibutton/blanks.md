---
title: Schlüssel und Rohlinge
order: 25
original: [https://github.com/DarkFlippers/unleashed-firmware/blob/dev/documentation/iButtonBlanks.md, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/lib/ibutton/protocols/blanks]
sources: [unleashed-docs, unleashed-src]
---
# iButton: Welcher Schlüssel auf welchen Rohling passt

Ein iButton-Schlüssel (Türsprechanlagen- oder Türschlüssel) öffnet ein Schloss, indem er seine ID oder seinen Code
sendet. Der Flipper kann diese ID bzw. diesen Code auf einen **Rohling** kopieren — einen wiederbeschreibbaren
Schlüssel zum Anfertigen von Kopien. Ein Rohling funktioniert nur mit bestimmten Schlüsseltypen; prüfe daher vor dem
Kauf oder Beschreiben die Tabelle.

## Hier verwendete Begriffe

- **Schlüsseltyp**: die Art des Schlüssels, den du kopierst — Dallas, Cyfral oder Metakom. Der Flipper zeigt ihn nach
  `iButton → Read` an, zum Beispiel `Dallas DS1990`. Seltenere Dallas-Schlüssel erscheinen als `Dallas (non-specific)`.
- **Family Code**: die ersten beiden Zeichen einer Dallas-ID. Sie geben das Schlüsselmodell an: Eine ID, die mit `01`
  beginnt, ist ein DS1990.
- **Rohling**: der Schlüssel, auf den du schreibst. Frag den Verkäufer nach dem genauen Modell, da es nur selten auf dem
  Schlüssel aufgedruckt ist.
- **Schreibprotokoll**: die Methode, mit der der Flipper einen Rohling beschreibt. Ein Protokoll kann für mehrere
  Rohlingmodelle gelten. Der Flipper findet das passende selbst heraus, du brauchst diesen Namen also nur für die
  [Einstellungen](#turn-write-protocols-on-and-off).

## Schlüssel und Rohlinge {#keys-and-blanks}

Suche links deinen Schlüsseltyp. Jeder dafür aufgeführte Rohling ist geeignet. Prüfe vor dem Kauf die vollständige
Modellbezeichnung: `RW057C+` und `RW057CM+` sind beispielsweise unterschiedliche Rohlinge.

Hat eine Zelle mehrere Zeilen, gehören Rohling und Schreibprotokoll in derselben Zeile zusammen.

| Dein Schlüssel | Geeignete Rohlinge | Schreibprotokoll | Hinweise |
|---|---|---|---|
| Cyfral | RW057C+, RW057CM+, RW057CM3, RW057CM4, RW23 | RW057CM | |
| Cyfral | TM01A | TM01x | [Nach dem Schreiben gesperrt](#tm01a) |
| Metakom | RW057CM+, RW057CM3, RW057CM4 | RW057CM | |
| Metakom | TM01A | TM01x | [Nach dem Schreiben gesperrt](#tm01a) |
| DS1990 (Family Code `01`) | Arctic Bear<br>RW1990.1, TM08v2<br>RW1990.2<br>TM01A<br>TM2004 (RW2004) | Arctic Bear<br>RW1990.1<br>RW1990.2<br>TM01x<br>TM2004 | Der häufigste Dallas-Schlüssel |
| DS1420 (Family Code `81`) | RW1990.1, TM08v2<br>RW1990.2<br>TM2004 (RW2004) | RW1990.1<br>RW1990.2<br>TM2004 | |
| DS1971 (`14`), DS1992 (`08`), DS1996 (`0C`) | TM2004 (RW2004) | TM2004 | [Es wird nur die ID kopiert](#keys-with-memory) |
| Andere Dallas-Schlüssel, angezeigt als `(non-specific)`, z. B. DS1994 (`04`) | TM01A<br>TM2004 (RW2004) | TM01x<br>TM2004 | Es wird nur die ID kopiert |

::: warning
Versuche nicht, einen Cyfral- oder Metakom-Schlüssel auf einen RW1990.1- oder TM08v2-Rohling zu schreiben. Er kann diese
Codes nicht senden: Der Schreibvorgang schlägt immer fehl, und die auf dem Rohling gespeicherte ID kann dabei
überschrieben werden.
:::

## Einen Rohling beschreiben

1. Lies deinen Schlüssel mit `iButton → Read`, drücke **More** und wähle **Save**. Mit einem gespeicherten Schlüssel
   kannst du es erneut versuchen, falls die Kopie nicht funktioniert.
2. Öffne ihn unter `iButton → Saved` und wähle **Write ID**.
3. Halte den Rohling an die iButton-Kontakte des Flippers. Halte ihn still bis zum Erfolgsbildschirm — dieser zeigt den
   Namen des **Schreibprotokolls**, nicht das Rohlingmodell.
4. Nimm den Rohling ab und lies ihn anschließend mit `iButton → Read`. Er sollte dieselbe ID bzw. denselben Code
   anzeigen.

Schlägt ein Schreibvorgang fehl, zeigt der Flipper keinen Fehler an: Er bleibt auf **Writing ID** und probiert weiter.
Passiert etwa 30 Sekunden lang nichts, drücke <kbd>Back</kbd> und prüfe, ob:

- der Rohling in der Tabelle für deinen Schlüssel aufgeführt ist;
- sein Schreibprotokoll [eingeschaltet](#turn-write-protocols-on-and-off) ist;
- der Rohling kein [gesperrter TM01A](#tm01a) ist.

## Schreibprotokolle ein- und ausschalten {#turn-write-protocols-on-and-off}

Jedes Schreibprotokoll hat unter `iButton → Settings → Write Blanks` einen **ON**/**OFF**-Schalter. Standardmäßig sind
alle eingeschaltet, und für die meisten reicht es, das so zu lassen. Der Flipper probiert die zu deinem Schlüssel
passenden Protokolle der Reihe nach aus.

Wenn du weißt, welchen Rohling du hast, kannst du nur dessen Protokoll eingeschaltet lassen. Das Schreiben kann dadurch
schneller gehen, und der Rohling erhält keine Befehle, die für andere Typen gedacht sind. Schalte die anderen wieder
ein, bevor du einen anderen Rohling verwendest.

Meldet der Flipper `No enabled blank can write this key` oder `No blanks enabled`, schalte ein in der Tabelle für deinen
Schlüssel aufgeführtes Protokoll ein.

## Hinweise zu Rohlingen

### TM01A {#tm01a}

**Warum er gelöscht werden muss.** Ein Cyfral- oder Metakom-Schreibvorgang sperrt den Rohling. Er funktioniert als
Schlüssel, lässt sich aber nicht erneut beschreiben. Lösche ihn zuerst, wenn du einen anderen Schlüssel darauf schreiben
willst oder den falschen geschrieben hast. Ein Dallas-Schreibvorgang sperrt ihn nicht, es gibt also nichts zu löschen.

**So löschst du ihn:**

1. Öffne `iButton → Extra Actions → Erase TM01x`.
2. Halte den Rohling an die iButton-Kontakte des Flippers. Halte ihn still, bis `Successfully erased!` erscheint.
3. Schreibe den neuen Schlüssel mit **Write ID**. Ein gelöschter Rohling nimmt jeden Schlüssel an, der in der
   [Tabelle](#keys-and-blanks) für TM01A aufgeführt ist.

Falls eine andere Meldung erscheint:

- **Nothing to Erase**: Der Rohling ist nicht gesperrt. Du kannst ihn direkt beschreiben.
- **Cannot Erase**: Der Rohling hatte keinen guten Kontakt, oder es ist kein TM01x. Drücke <kbd>Back</kbd>, öffne
  **Erase TM01x** erneut und versuche es noch einmal.

### Rohlinge mit dem RW057CM-Protokoll

- Ein Schreibvorgang dauert etwa 3 Sekunden.
- Sie können ohne Löschen erneut beschrieben werden.

### RW1990.1 und TM08v2

- Manche dieser Rohlinge brauchen einen langsameren Schreibvorgang, der etwa 10 Sekunden oder manchmal länger dauert.
  Der Flipper schaltet selbstständig darauf um. Halte den Rohling einfach weiter still.

## Schlüssel mit Speicher {#keys-with-memory}

DS1971, DS1992 und DS1996 speichern neben ihrer ID weitere Daten. Das Schlüsselmenü bietet dafür zwei Schreibaktionen,
und keine davon erstellt eine vollständige Kopie:

- **Write ID** kopiert nur die ID, auf einen TM2004-(RW2004-)Rohling.
- **Full Write on Same Type** kopiert nur den Speicher, auf einen anderen Schlüssel desselben Modells, zum Beispiel von
  einem DS1992 auf einen anderen DS1992. Dieser Schlüssel behält seine eigene ID. Der Flipper prüft das Modell nicht,
  achte also selbst darauf, dass es übereinstimmt. Die Einstellungen unter **Write Blanks** gelten hier nicht.

## Verwandte Seiten

- [Auf Rohlinge schreiben](/de/ibutton/write) · [Unterstützte Protokolle](/de/ibutton/protocols) · [Schlüssel lesen](/de/ibutton/read)
