---
title: Sub-GHz Bruteforce
order: 150
original: [https://github.com/DarkFlippers/unleashed-firmware/blob/dev/ReadMe.md, https://github.com/derskythe/flipperzero-subbrute, https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subbrute]
sources: [unleashed-readme, unleashed-src]
---
# Sub-GHz Bruteforce

**Sub-GHz Bruteforce** ist eine App des Unleashed-Teams für Brute-Force auf statische Codes. Sie durchläuft die
möglichen Codes eines Protokolls mit festem Code und sendet sie einen nach dem anderen. Du kannst ein vorkonfiguriertes
Protokoll aus ihrer Liste nehmen (CAME, NICE, Ansonic, Holtek HT12X, Chamberlain, Linear / Linear Delta 3, UNILARM,
SMC5326, PT2260, PT2262) oder eine eigene `.sub`-Datei laden und 1 oder 2 Bytes zum Durchlaufen auswählen.

::: warning
Nutze sie nur an deiner eigenen Technik oder mit ausdrücklicher Erlaubnis. Das Durchprobieren von Codes an einem
fremden Tor oder einer fremden Schranke ist in den meisten Ländern illegal.
:::

::: tip Unleashed
Die App ist nicht Teil des Firmware-Images und steckt nicht im Firmware-Quellbaum. Sie wird als externe App (`.fap`) im
Unleashed-Base-Paket ausgeliefert, gebaut aus [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins).
Installiere das Paket (siehe [Apps auf der SD-Karte](/de/apps/sd-card-apps)) und such sie unter
`Apps → Sub-GHz → Sub-GHz Bruteforcer`.
:::

## Wann das sinnvoll ist

- **Nur bei statischem (festem) Code.** Brute Force funktioniert nur, wenn der Empfänger denselben Code dauerhaft
  akzeptiert, wie bei CAME 12 Bit, Nice Flo 12 Bit, Princeton-artigen und ähnlichen Fernbedienungen mit DIP-Schaltern.
  Ein Rolling-Code-Empfänger (KeeLoq, Nice Flor-S, CAME Atomo und andere) akzeptiert nie einen erratenen Code, Brute
  Force ist dort also nutzlos (siehe [Rolling Codes](/de/subghz/rolling-codes)).
- **Du hast die Fernbedienung deines eigenen Geräts mit festem Code verloren** und kennst dessen Code nicht, oder du
  willst testen, wie schnell dein eigenes System mit festem Code erraten werden kann.

Hast du noch eine funktionierende Fernbedienung, ist es viel schneller, sie einfach [zu lesen](/de/subghz/read).

## So benutzt du sie

### Vorkonfigurierte Protokolle

1. Öffne `Apps → Sub-GHz → Sub-GHz Bruteforcer`.
2. Wähle ein Protokoll und eine Frequenz mit <kbd>↑</kbd>/<kbd>↓</kbd> (Standard ist `CAME 12bit 433MHz`).
3. Optional: Passe mit <kbd>←</kbd>/<kbd>→</kbd> an, wie oft jeder Code wiederholt wird (`1`–`100`; geänderte Werte
   erscheinen rechts als `xN`).
4. Drücke <kbd>OK</kbd>, um den Angriffsbildschirm zu öffnen, und dann erneut <kbd>OK</kbd>, um mit dem Senden zu
   beginnen. Halte den Flipper nah am Empfänger, bis er reagiert.

### Deine eigene `.sub`-Datei

1. Speichere zuerst ein Signal des statischen Zielprotokolls, zum Beispiel mit [Read](/de/subghz/read) oder
   [Add Manually](/de/subghz/add-manually).
2. Scrolle in Sub-GHz Bruteforcer ganz nach unten zu **BF existing dump** und wähle deine `.sub`-Datei aus.
3. Markiere mit <kbd>←</kbd>/<kbd>→</kbd> das Byte, das du durchlaufen möchtest, und wechsle mit <kbd>↑</kbd> zwischen
   **One byte** (256 Codes) und **Two bytes** (65.536 Codes). Alle übrigen Bytes bleiben so, wie sie in der Datei stehen.
4. Drücke <kbd>OK</kbd>, um den Angriffsbildschirm zu öffnen, und dann <kbd>OK</kbd> zum Starten.

## Steuerung auf dem Angriffsbildschirm

Solange der Angriff **pausiert** (im Leerlauf) ist:

| Taste | Aktion |
|---|---|
| <kbd>OK</kbd> | Brute-Force-Durchlauf **starten** (während des Laufs stoppt <kbd>OK</kbd> oder <kbd>Back</kbd>) |
| <kbd>←</kbd> / <kbd>→</kbd> | Aktuellen Code um `-1` / `+1` weiterschalten (halten für `-50` / `+50`) |
| <kbd>↓</kbd> | Aktuellen Code einmal manuell neu senden (**Resend**) |
| Kurz <kbd>↑</kbd> (`Save`) | Aktuellen Code als `.sub`-Datei in `/ext/subghz/` speichern |
| **<kbd>↑</kbd> halten** | **Menü „Extra Settings“** für das aktuelle Protokoll öffnen |

## Extra Settings (<kbd>↑</kbd> halten) {#extra-settings}

**Halte auf dem Angriffsbildschirm (während nicht gesendet wird) <kbd>↑</kbd>**, um das protokollspezifische Menü
**Extra Settings** zu öffnen. Der Hinweis auf dem Bildschirm zeigt nur `Save` für einen kurzen Druck an, sodass man das
Halten von <kbd>↑</kbd> leicht übersieht.

Zuerst zeigt das Menü **TimeDelay** und **Show Extra**. Markiere **Show Extra** und drücke <kbd>OK</kbd>, um die
übrigen Einstellungen einzublenden (sie bleiben für den Rest der Sitzung aufgeklappt). Ändere beliebige Werte mit
<kbd>←</kbd>/<kbd>→</kbd>; beim Drücken von <kbd>Back</kbd> werden deine Änderungen automatisch **pro Protokoll** in
`/ext/apps_data/subghz_bruteforcer/bruteforcer.settings` gespeichert.

| Einstellung | Bereich / Standard | Wann sichtbar | Funktion |
|---|---|---|---|
| **TimeDelay** | `0`–`255` ms (Standard `6`) | Immer | Pause zwischen aufeinanderfolgend gesendeten Codes während eines Durchlaufs. `0` sendet ohne Pause für maximale Geschwindigkeit; höhere Werte geben trägen Empfängern Zeit, jeden Frame zu dekodieren, statt den richtigen Code zu verpassen. |
| **Show Extra** | Aktion (<kbd>OK</kbd>) | Bis aufgeklappt | Klappt das Menü auf und zeigt für die aktuelle Sitzung **Repeats**, **Te** (falls unterstützt) und **PT2262Code** (für PT2262) an. |
| **Repeats** | `1`–`100` (Standard `3`–`5` je Protokoll) | Nach **Show Extra** | Wie oft jeder Code pro Schritt gesendet wird. Synchronisiert mit <kbd>←</kbd>/<kbd>→</kbd> in der Haupt-Protokollliste. Höhere Werte helfen bei widerspenstigen Empfängern, verlangsamen aber den Durchlauf. |
| **Te** | `100`–`600` µs (Protokollstandard) | Nach **Show Extra**, bei Protokollen mit einem `TE`-Wert (Holtek HT12X, UNILARM, SMC5326, PT2260, PT2262 oder eine geladene `.sub`-Datei mit `TE`) | Überschreibt die Basis-Pulsdauer (`TE`, in Mikrosekunden) des Protokolls. Nützlich, wenn der Oszillator einer Fernbedienung vom Standard-Timing abweicht (häufig bei Princeton-/PT2262-Klonen). Wird pro eingebautem Protokoll gespeichert; bei geladenen `.sub`-Dateien gilt es nur für die aktuelle Datei. |
| **PT2262Code** | `0001`, `0010`, `0100`, `1000`, `1100`, `0F00`, `00F0`, `F000`, `1001` (Standard `0001`) | Nach **Show Extra**, nur bei **PT2262**-24-Bit-Protokollen | Wählt den 4-Symbol-Tasten- („Öffnen“-)Code aus, der an die 8 Tri-State-DIP-Schalter angehängt wird, damit er zum Tastenkanal passt, den dein Empfänger erwartet. Wird pro PT2262-Protokollplatz gespeichert. |

## Tipps und häufige Fehler

- **Falsche Frequenz oder Modulation**: der Empfänger hört nichts. Prüfe das Band zuerst mit dem
  [Frequency Analyzer](/de/subghz/frequency-analyzer).
- **Empfänger verpasst den Code**: erhöhe **Repeats** (mit <kbd>→</kbd> in der Protokollliste oder in den Extra
  Settings) und setze **TimeDelay** herauf (<kbd>↑</kbd> auf dem Angriffsbildschirm halten), damit Frames nicht zu dicht
  aufeinander folgen.
- **PT2262-/DIP-Fernbedienung löst nicht aus**: halte <kbd>↑</kbd> → **Show Extra** und probiere einen anderen
  **PT2262Code**-Tastenkanal, oder stimme **Te** fein ab, falls der Oszillator des Empfängers vom Standard-Timing
  abweicht.
- **Es läuft sehr lange**: die Anzahl der Codes wächst exponentiell mit der Anzahl der Bits. 12-Bit-Codes sind schnell
  durch, während längere Keys unpraktikabel lange dauern können. Grenze die Suche ein, indem du nur die unbekannten
  1–2 Bytes deiner eigenen `.sub`-Datei durchprobierst.
- **Das Senden wird blockiert**: die Frequenz liegt außerhalb des erlaubten Bereichs. Siehe
  [Frequenzen](/de/subghz/frequencies).

## Verwandte Seiten

- [Sub-GHz Bruteforcer (Eintrag im App-Paket)](/de/apps/pack/subghz_bruteforcer)
- [Unterstützte Systeme](/de/subghz/supported-systems): welche Protokolle statisch sind
- [Add Manually](/de/subghz/add-manually)
- [Das `.sub`-Dateiformat](/de/subghz/file-format)
