---
title: iButton
original: [https://docs.flipper.net/zero/ibutton, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/ReadMe.md, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/documentation/iButtonBlanks.md, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/main/ibutton, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/lib/ibutton]
sources: [unleashed-src, unleashed-docs, flipper-docs, unleashed-readme]
---
# iButton

iButton („Touch Memory“, in der GUS oft *таблетка* genannt) ist ein Schlüssel in einem kleinen Stahlgehäuse, der
durch Antippen eines Lesegeräts ausgelesen wird. Die meisten sprechen Dallas **1-Wire**; Türsprechanlagen nutzen
außerdem **Cyfral**- und **Metakom**-Schlüssel. Flipper Zero kann solche Schlüssel lesen, speichern, emulieren und
schreiben.

## Hardware

Das iButton-Modul ist ein Kontaktfeld mit drei federgelagerten Pogo-Pins auf der iButton-Platine.

- Die beiden äußeren Pins sind Daten (verbunden mit **GPIO-Pin 17**), der mittlere Pin ist **Masse**.
- **Schlüssel lesen / schreiben**: Der Schlüssel berührt den **flachen Teil** des Kontaktfelds — linker Daten-Pin +
  mittlerer Masse-Pin.
- **Emulation gegenüber einem Lesegerät**: Der **hervorstehende Teil** des Kontaktfelds berührt das Lesegerät —
  rechter Daten-Pin + mittlere Masse.
- Erreicht die Masse den Rand des Lesegeräts nicht, nimm zwei Kabel: GPIO **17** (Daten) und GPIO **8, 11 oder 18**
  (Masse).

## Hauptmenü

`Main Menu → iButton`:

![Das iButton-Menü mit Read, Saved, Add Manually, Extra Actions und Settings](/screens/ibutton/menu.png)

| Eintrag | Funktion | Seite |
|---|---|---|
| **Read** | Schlüsseltyp erkennen und ID lesen (bei DS1992/1996/1971 auch den Speicher) | [Lesen](/de/ibutton/read) |
| **Saved** | `/ext/ibutton/` durchsehen — emulieren, schreiben, bearbeiten, umbenennen, löschen | [Lesen](/de/ibutton/read), [Schreiben](/de/ibutton/write) |
| **Add Manually** | Schlüssel aus Protokoll + Hex-ID anlegen | [Manuell anlegen](/de/ibutton/add-manually) |
| **Extra Actions** | **Erase TM01x** — einen als Cyfral oder Metakom gesperrten TM01x-/TM01A-Rohling entsperren | [Schreiben](/de/ibutton/write), [Schlüssel und Rohlinge](/de/ibutton/blanks) |
| **Settings** | **Write Blanks** — welche Rohling-Schreibprotokolle beim Schreiben verwendet werden dürfen | [Schreiben](/de/ibutton/write), [Schlüssel und Rohlinge](/de/ibutton/blanks) |

::: tip Unleashed
Gegenüber der offiziellen Dokumentation hat Unleashed eine Seite **Settings → Write Blanks** (`RW1990.1`, `RW1990.2`,
`Arctic Bear`, `TM2004`, `RW057CM`, `TM01x`), zeigt an, welches Schreibprotokoll gerade probiert wird und welches
erfolgreich war, schreibt **Cyfral- und Metakom**-Schlüssel auf **RW057CM**- und **TM01x**-Rohlinge, entsperrt
gesperrte **TM01x-/TM01A**-Rohlinge über **Extra Actions → Erase TM01x**, schreibt generische Dallas-Schlüssel auf
**TM01x**, unterstützt **Arctic Bear** und **DS1420**, kommt mit langsamen stromsparenden **RW1990.1/TM08v2**-Rohlingen
zurecht und liest Dallas-Schlüssel, die nicht auf Search ROM antworten. Die ReadMe nennt außerdem ein
iButton-Fuzzer-Plugin.
:::

## Seiten in diesem Abschnitt

- [Schlüssel lesen](/de/ibutton/read) — lesen, speichern, emulieren, CRC-Fehler.
- [Auf Rohlinge schreiben](/de/ibutton/write) — RW1990, Arctic Bear, TM2004, RW057CM, TM01x; Write ID, Full Write, Erase TM01x.
- [Schlüssel und Rohlinge](/de/ibutton/blanks) — welcher Schlüsseltyp auf welches Rohlingmodell passt und wie TM01A gelöscht wird.
- [Manuell anlegen](/de/ibutton/add-manually) — Schlüssel aus einer ID erzeugen.
- [Unterstützte Protokolle](/de/ibutton/protocols) — Dallas DS1990/1992/1996/1971/1420, generisches 1-Wire, Cyfral,
  Metakom.
- [Fuzzer](/de/ibutton/fuzzer) — was die Firmware für die iButton-Fuzzer-App mitbringt.
- [Dateiformat](/de/ibutton/file-format) — `.ibtn`-Dateien.

## Dateien

| Pfad | Inhalt |
|---|---|
| `/ext/ibutton/*.ibtn` | Gespeicherte Schlüssel (Standard-Namenspräfix `iBtn`) |
| `/ext/ibutton/.ibutton.settings` | Einstellung Write Blanks |

::: warning
Kopiere und emuliere nur Schlüssel, die dir gehören oder die du testen darfst.
:::
