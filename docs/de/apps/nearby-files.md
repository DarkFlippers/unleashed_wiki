---
title: Nearby Files
order: 135
original: [https://github.com/xMasterX/all-the-plugins/tree/main/base_pack/nearby_files, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/ReadMe.md]
sources: [unleashed-src, unleashed-readme]
---
# Nearby Files

**Nearby Files** (`Apps → GPIO → Nearby Files`) ist ein GPS-gestützter Dateibrowser für den Flipper Zero. Die App
durchsucht deine gespeicherten **Sub-GHz-**, **NFC-**, **125-kHz-RFID-** und **iButton-**Dateien, filtert nach denen
mit GPS-Koordinaten, sortiert sie **von deinem aktuellen Standort aus die nächsten zuerst** und öffnet jede ausgewählte
Datei direkt in ihrer nativen App.

::: tip Unleashed
Nearby Files gehört zum Paket **Base Apps**, das in den regulären und `e`-Builds von Unleashed enthalten ist (siehe
[Apps im Lieferumfang von Unleashed](/de/apps/catalog)). Es arbeitet sowohl mit **qUnleashed** über Bluetooth/USB im
**RPC**-Modus als auch mit externen UART-GPS-Modulen zusammen und ergänzt sich direkt mit
[Sub-GHz WarDriving](/de/subghz/wardriving).
:::

## So funktioniert es

![Nearby-Files-Liste mit nach Entfernung sortierten gespeicherten Dateien](/screens/apps/nearby_files_list.png)

1. Beim Start wartet die App auf einen gültigen GPS-Fix (`Waiting for GPS...` mit aktueller Satellitenzahl) und
   durchsucht dann deine SD-Karte (`Calculating distances...`).
2. Jede unterstützte Datei mit gültigen Koordinaten wird nach Luftlinie zu deinem aktuellen Standort sortiert und als
   `[15m] Name`, `[180m] Name`, `[1.3km] Name` oder `[23km] Name` angezeigt.
3. Drücke <kbd>OK</kbd> auf einem Eintrag, um die passende Flipper-App direkt mit dieser Datei zu starten. Sobald du
   die App verlässt, bringt dich der Flipper automatisch zurück zu Nearby Files.
4. Während du durch die Liste scrollst, sortiert Nearby Files absichtlich **nicht** live neu, damit dir kein Eintrag
   genau beim Drücken von <kbd>OK</kbd> unter dem Daumen wegspringt. Wenn du dich an einen neuen Ort bewegt hast, drücke
   <kbd>Back</kbd> und wähle `Refresh List`.

### Unterstützte Dateitypen

Nearby Files durchsucht diese vier Ordner rekursiv (Unterordner `assets/` und versteckte Dotfiles werden übersprungen):

| Ordner | Erweiterung | Öffnet in |
|---|---|---|
| `/ext/subghz/` | `.sub` | Sub-GHz (inklusive `/ext/subghz/wardriving/` und `/autosaved/`) |
| `/ext/nfc/` | `.nfc` | NFC |
| `/ext/lfrfid/` | `.rfid` | 125 kHz RFID |
| `/ext/ibutton/` | `.ibtn` | iButton |

## Menü und GPS-Quelle

Drücke <kbd>Back</kbd> in der Dateiliste (oder auf dem GPS-Wartebildschirm), um das Menü zu öffnen:

![Nearby-Files-Menü: Refresh List, Add GPS to file, GPS Source](/screens/apps/nearby_files_menu.png)

| Menüpunkt | Funktion |
|---|---|
| `Refresh List` | Aktuellen GPS-Fix neu einlesen und alle Dateien mit Geotag neu scannen und sortieren |
| `Add GPS to file` | Deine aktuellen GPS-Koordinaten in eine bestehende `.sub`-, `.nfc`-, `.rfid`- oder `.ibtn`-Datei schreiben |
| `GPS Source` | Zwischen `Companion app (RPC)` und `UART module (NMEA)` umschalten |
| `GPS Baudrate` | UART-Baudrate einstellen (`4800`–`115200`, Standard `9600`); im RPC-Modus gesperrt |
| `About` | App-Version und Credits |
| `Exit` | Nearby Files schließen |

### GPS-Quelle auswählen

![Nearby Files Auswahl der GPS Source mit gewähltem Companion app (RPC)](/screens/apps/nearby_files_gps_source.png)

#### Companion app (RPC) — Telefon-GPS über BLE oder USB

Wähle **`Companion app (RPC)`**, um GPS-Koordinaten über die Begleit-App
**[qUnleashed](/de/mobile/qunleashed-app)** von deinem Telefon zu beziehen, ohne zusätzliche Hardware am Flipper.

::: important Telefon-Anforderungen für den RPC-Modus
- Verbinde **[qUnleashed](/de/mobile/qunleashed-app)** über Bluetooth (BLE) oder USB mit deinem Flipper.
- Gewähre qUnleashed auf deinem Telefon **Standortzugriff**.
- **Lass qUnleashed geöffnet**, während du Nearby Files nutzt (ist die App geschlossen oder nicht verbunden, zeigt
  Nearby Files `No USB/BLE GPS` / `Connect companion GPS`).
:::

Im RPC-Modus ist `GPS Baudrate` gesperrt (`Not used in RPC mode`).

#### UART module (NMEA) — externes GPS-Modul

Wähle **`UART module (NMEA)`**, wenn du ein externes NMEA-GPS-Modul an der GPIO-Leiste angeschlossen hast:

| GPS-Modul-Pin | Flipper-Zero-GPIO-Pin |
|---|---|
| `VCC` | Pin `9` (`3.3V`) |
| `GND` | Pin `11` oder `18` (`GND`) |
| `TX` | Pin `14` (`RX`) |
| `RX` | Pin `13` (`TX`) |

Stelle `GPS Baudrate` passend zu deinem Modul ein (die meisten Module nutzen `9600`). Falls UART-Konflikte auftreten,
stelle sicher, dass `Settings → Expansion Modules → Listen UART` auf `None` steht.

## Bestehende Dateien taggen (`Add GPS to file`)

Du kannst jeden bereits gespeicherten Schlüssel oder jede Fernbedienung mit GPS-Koordinaten versehen — zum Beispiel
deinen Büro-NFC-Ausweis, den 125-kHz-Wohnungs-Transponder, den iButton-Schlüssel oder die Garagen-`.sub`-Fernbedienung:

1. Stelle dich in die Nähe der Tür, Schranke oder des Lesers und warte, bis Nearby Files einen GPS-Fix hat.
2. Drücke <kbd>Back</kbd>, um das Menü zu öffnen, und wähle **`Add GPS to file`**.
3. Wähle die Kategorie (`SubGHz file`, `NFC file`, `LF RFID file` oder `iButton file`) und anschließend die Datei.
4. Nearby Files schreibt (oder aktualisiert) `Lat:` und `Lon:` mit 6 Nachkommastellen direkt in die Datei.

In `.sub`-Dateien werden `Lat:` und `Lon:` direkt vor `Protocol:` eingefügt; in `.nfc`-, `.rfid`- und `.ibtn`-Dateien
werden sie am Ende angehängt.

### Koordinatenformat

Nearby Files erkennt jedes der folgenden Feldpaare in einer Flipper-Datei (Nullwerte oder fehlende Werte werden
übersprungen):

```text
Lat: 55.755826
Lon: 37.617300
```

`Latitude:` / `Longitude:` (sowie das ältere `Latitute:`) werden ebenfalls akzeptiert, sodass Dateien aus
**[Sub-GHz WarDriving](/de/subghz/wardriving)** oder von Hand bearbeitete Dateien sofort funktionieren.

## Zusammenspiel mit Sub-GHz WarDriving und Karten-Tools

- **[Sub-GHz WarDriving](/de/subghz/wardriving):** Nimm Signale mit `Autosave: ON` auf — jede `.sub`-Datei in
  `/ext/subghz/wardriving/` hat bereits einen Geotag und erscheint automatisch in Nearby Files, sobald du wieder in
  dieser Gegend bist.
- **Kartenansichten:** Jede mit `Add GPS to file` getaggte (oder von WarDriving gespeicherte) `.sub`-, `.nfc`-,
  `.rfid`- oder `.ibtn`-Datei lässt sich auch auf einer Karte unter
  **[map.unleashedflip.com](https://map.unleashedflip.com)** oder in **[qUnleashed](/de/mobile/qunleashed-app)**
  (`Tools → Saved Locations`) anzeigen.

## Wo die Einstellungen liegen

| Pfad | Inhalt |
|---|---|
| `/ext/apps_data/nearby_files/config.bin` | Gespeicherte GPS-Quelle und UART-Baudrate |

## Verwandte Seiten

- [Sub-GHz WarDriving](/de/subghz/wardriving) — Sub-GHz-Signale aufnehmen und automatisch mit Geotags versehen
- [Begleit-App qUnleashed](/de/mobile/qunleashed-app) — RPC-GPS über BLE und `Tools → Saved Locations`
- [Web-Tools](/de/mobile/web-tools) — [map.unleashedflip.com](https://map.unleashedflip.com)
- [Apps im Lieferumfang von Unleashed](/de/apps/catalog)
