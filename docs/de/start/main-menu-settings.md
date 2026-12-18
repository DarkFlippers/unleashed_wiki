---
title: Hauptmenü-Einstellungen
order: 105
original: [https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/settings/main_menu_settings, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/applications/services/loader/loader_menu_config.h, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/system/menu_styles]
sources: [unleashed-src]
---
# Hauptmenü-Einstellungen

**Main Menu → Settings → Main Menu** lässt dich das Hauptmenü des Flipper anpassen: den **Menüstil** wechseln,
festlegen, wie Icons externer Apps skaliert werden, eingebaute Einträge **neu anordnen** oder **ausblenden** und **bis zu
30 externe `.fap`-Apps** direkt neben den eingebauten Werkzeugen anpinnen.

::: tip Unleashed
Die Stock-Firmware hat ein festes Hauptmenü. **Menu Style** lag früher unter `Settings → Desktop` und ist jetzt
zusammen mit der vollständigen Layout-Bearbeitung hierher gewandert.
:::

## Überblick

![Main Menu-Einstellungen mit Style, Ext Icon, Reset to default und Add external app](/screens/settings/main_menu.png)

Die Kopfzeile zeigt links **Main Menu** und rechts einen Kontexthinweis (`◄ ►`, `Hold:Reset`, `OK:Add`, `Hold:Hide`,
`Hold:Show`, `Hold:Del`, `OK:Move`, oder `▲▼` beim Verschieben eines Eintrags).

Die obersten drei Zeilen steuern globale Optionen (durch eine gepunktete Linie von der Eintragsliste getrennt):

| Zeile | Werte / Aktion | Funktion |
|---|---|---|
| **Style** | `Default` + installierte Stile | Wechselt den visuellen Stil des Hauptmenüs (`menu_style_*.fal`-Plugins in `/ext/apps_data/loader/plugins/`). Zeigt `Missing`, wenn die gewählte Style-Datei gelöscht wurde, oder `Unknown`, wenn die SD-Karte nicht gelesen werden konnte. Siehe [Hauptmenü-Stile](/de/apps/menu-styles) |
| **Ext Icon** | `Zoom`, `Smooth`, `Frame`, `10px` | Wie das 10×10-Icon einer angepinnten `.fap` auf den 14×14-Icon-Platz des Hauptmenüs skaliert wird (siehe unten) |
| **Reset to default** | **<kbd>OK</kbd> gedrückt halten** | Stellt die Standard-Reihenfolge der eingebauten Apps wieder her, blendet alle eingebauten Apps wieder ein, entfernt alle angepinnten externen `.fap`-Apps und setzt **Style** auf `Default` sowie **Ext Icon** auf `Zoom` zurück. Ein kurzes <kbd>OK</kbd> bewirkt nichts, um versehentliches Zurücksetzen zu verhindern |
| **Add external app** | öffnet `/ext/apps/` | Die microSD-Karte durchsuchen und eine beliebige `.fap`-App ins Hauptmenü anpinnen (bis zu 30 angepinnte Apps) |

Ändere **Style** oder **Ext Icon** mit <kbd>←</kbd> / <kbd>→</kbd> (oder drücke <kbd>OK</kbd>, um zum nächsten Wert
weiterzuschalten).

### Skalierung von Icons externer Apps (`Ext Icon`)

Eingebaute Einträge im Hauptmenü haben 14×14-Icons, während `.fap`-Manifeste 10×10-Icons speichern. **Ext Icon** legt
fest, wie angepinnte `.fap`-Icons beim Zwischenspeichern für das Hauptmenü skaliert werden:

| Modus | Darstellung |
|---|---|
| `Zoom` | Nearest-Neighbour-Skalierung auf 14×14 |
| `Smooth` | Flächengewichtete Skalierung auf 14×14 |
| `Frame` | Unskaliertes 10×10 zentriert in einem abgerundeten 1-px-Rahmen |
| `10px` | Unskaliertes 10×10 zentriert ohne Rahmen |

## Apps neu anordnen, ausblenden und anpinnen

Unterhalb von `Add external app` steht jeder Eintrag deines Hauptmenüs in nummerierter Reihenfolge:

![Liste der Main Menu-Einstellungen mit angepinnter EXT-App, eingeblendeter eingebauter App, ausgeblendeter eingebauter App und gesperrtem Settings](/screens/settings/main_menu_items.png)

### Zeilenindikatoren

| Indikator | Bedeutung |
|---|---|
| Ausgefülltes Quadrat (`■`) | Eingebaute App wird im Hauptmenü **angezeigt** |
| Leeres Quadrat (`□`) | Eingebaute App ist im Hauptmenü **ausgeblendet** |
| Vorhängeschloss (`🔒`) | **Settings** — kann an jede Position verschoben, aber nicht ausgeblendet werden, damit du Änderungen immer rückgängig machen kannst |
| `EXT` | Angepinnte externe `.fap`-App aus `/ext/apps/` |
| `N/A` | Angepinnte `.fap`, die nicht gelesen werden konnte (verschoben, gelöscht oder SD-Karten-Problem); bleibt mit zwischengespeichertem Namen und Icon erhalten, bis du sie entfernst oder die Datei wiederherstellst |

### Bedienung

| Aktion | Vorgehen |
|---|---|
| **Eintrag neu anordnen** | Drücke <kbd>OK</kbd> auf einem nummerierten Eintrag, um ihn aufzunehmen (die Zeile rückt nach rechts und die Kopfzeile zeigt `▲▼`). Mit <kbd>↑</kbd> / <kbd>↓</kbd> verschieben und mit <kbd>OK</kbd> ablegen — oder <kbd>Back</kbd> drücken, um abzubrechen und ihn zurückzusetzen |
| **Eingebaute App aus-/einblenden** | **<kbd>OK</kbd> gedrückt halten**, bis der Fortschrittsbalken voll ist (kurze Vibration bestätigt). Gilt nicht für `Settings` |
| **Externe `.fap` anpinnen** | **Add external app** wählen und <kbd>OK</kbd> drücken, dann eine `.fap` aus `/ext/apps/` auswählen. Neue Pins landen auf Position `1.`, sodass du sie sofort an die gewünschte Stelle schieben kannst. Wählst du eine bereits angepinnte App, springt die Auswahl zu ihrem vorhandenen Eintrag |
| **Externe App lösen** | **<kbd>OK</kbd> gedrückt halten** auf einem `EXT`- oder `N/A`-Eintrag, bis der Fortschrittsbalken voll ist |
| **Reset to default** | **Reset to default** wählen und **<kbd>OK</kbd> gedrückt halten**, bis der Fortschrittsbalken voll ist (stellt die Standard-Reihenfolge wieder her, blendet alle Einträge wieder ein, entfernt angepinnte Apps und setzt `Style` auf `Default` sowie `Ext Icon` auf `Zoom` zurück) |
| **Speichern und übernehmen** | Drücke <kbd>Back</kbd>, um **Main Menu** zu verlassen; Änderungen werden automatisch gespeichert und das Hauptmenü baut sich neu auf, sobald du **Settings** verlässt |

## Wo das Layout gespeichert wird

| Pfad | Inhalt |
|---|---|
| `/int/.main_menu.settings` | Gespeicherte Menüreihenfolge, Ausblend-Flags, `Ext Icon`-Modus sowie zwischengespeicherte Namen + gerenderte 14×14-Icons für angepinnte `.fap`-Apps |
| `/ext/apps_data/loader/plugins/` | Menüstil-Plugins (`menu_style_*.fal`) |

- Da Namen und gerenderte 14×14-Icons angepinnter Apps in `/int/.main_menu.settings` zwischengespeichert werden, öffnet
  sich das Hauptmenü sofort, ohne `.fap`-Dateien zu parsen. Wenn eine App mit neuem Namen oder Icon aktualisiert wird,
  aktualisiert das Öffnen von **Settings → Main Menu** den zwischengespeicherten Eintrag.
- Jede neue eingebaute App, die durch ein Firmware-Update hinzukommt, wird automatisch eingefügt (direkt vor `Settings`,
  wenn `Settings` ganz unten steht, sonst am Ende).
- Beim Speichern wird zuerst eine Sicherungskopie (`/int/.main_menu.settings.tmp`) geschrieben und eine `!end`-Markierung
  geprüft, sodass ein unterbrochener Schreibvorgang dein Layout nie löscht. Falls die Layout-Datei jemals beschädigt
  ist, bietet die App an, die lesbaren Teile wiederherzustellen oder auf das Standardlayout zurückzusetzen.

## Verwandte Seiten

- [Einstellungen](/de/start/settings) — vollständige Liste aller Punkte unter Settings
- [Hauptmenü-Stile](/de/apps/menu-styles) — alle verfügbaren Stile (PS4, Wii, DSi, C64, CoverFlow, Grid, 3D, Macintosh …)
- [Desktop](/de/start/desktop) — Statusleiste, Quick Settings, Dummy Mode und Favoriten-Apps
- [Apps auf der SD-Karte (.fap)](/de/apps/sd-card-apps)
