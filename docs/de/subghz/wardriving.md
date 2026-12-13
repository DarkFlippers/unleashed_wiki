---
title: Sub-GHz WarDriving
order: 205
original: [https://github.com/xMasterX/all-the-plugins/tree/main/base_pack/subghz_wardriving, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/ReadMe.md]
sources: [unleashed-src, unleashed-readme]
---
# Sub-GHz WarDriving

**Sub-GHz WarDriving** (`Apps → Sub-GHz → Sub-GHz WarDriving`) ist ein GPS-fähiger Sub-GHz-Empfänger zum
**Kartieren von Sub-GHz-Signalen** in einem Gebiet. Jedes dekodierte Signal wird mit deinen aktuellen GPS-Koordinaten
versehen und kann beim Gehen oder Fahren automatisch gespeichert werden.

::: tip Unleashed
Sub-GHz WarDriving gehört zum Paket **Base Apps**, das in den regulären und `e`-Builds von Unleashed enthalten ist
(siehe [Apps im Lieferumfang von Unleashed](/de/apps/catalog)). Du brauchst **kein** Hardware-GPS-Modul — du kannst
GPS-Daten direkt über Bluetooth von deinem Telefon mit der Begleit-App [qUnleashed](/de/mobile/qunleashed-app) im
**RPC**-Modus streamen.
:::

::: warning
Nutze diese App nur mit deiner eigenen Technik oder für legale Forschung und Standortanalysen.
:::

## Hauptmenü

![Sub-GHz-WarDriving-Hauptmenü: Read, Saved, Radio Settings](/screens/subghz/wardriving_menu.png)

| Menüpunkt | Funktion |
|---|---|
| `Read` | Auf Sub-GHz-Signale lauschen und jede Aufnahme mit Live-GPS-Koordinaten versehen |
| `Saved` | Gespeicherte Wardriving-`.sub`-Dateien öffnen, um sie zu emulieren, umzubenennen, zu löschen oder Geoinfos anzuzeigen |
| `Radio Settings` | Internes/externes Funkmodul, Sendeleistung, **GPS source**, UART-Pins/Baudrate, Dateinamen und Zählerschrittweite festlegen |

## GPS einrichten

Öffne `Radio Settings` und stelle `GPS source` passend zu deiner Standortquelle ein:

![Sub-GHz WarDriving Radio Settings mit GPS source auf RPC](/screens/subghz/wardriving_radio_settings.png)

### Option 1: Telefon-GPS über RPC (ohne Hardware-Modul)

Stelle **`GPS source` → `RPC`** ein, um Koordinaten direkt über eine **Bluetooth-(BLE)-** oder USB-Verbindung von
deinem Mobilgerät aus der Begleit-App **[qUnleashed](/de/mobile/qunleashed-app)** zu übernehmen.

::: important Telefon-Anforderungen für den RPC-Modus
- Installiere **[qUnleashed](/de/mobile/qunleashed-app)** und verbinde die App über Bluetooth (oder USB) mit deinem Flipper.
- Erlaube den **Standortzugriff** für qUnleashed in den Berechtigungen deines Telefons.
- **Lass qUnleashed während des Wardrivings geöffnet**, damit der Flipper weiterhin Koordinaten erhält (unter Android
  hält der Vordergrunddienst von qUnleashed die BLE-Verbindung im Hintergrund aktiv).
:::

Wenn `RPC` ausgewählt ist, sind `GPS Baudrate` und `GPS Pins` gesperrt (`Not used in this source`) — auf dem Flipper
muss nichts weiter konfiguriert werden.

### Option 2: Externes UART-GPS-Modul

Wenn du ein verkabeltes GPS-Modul an der GPIO-Leiste des Flippers verwendest:

1. Stelle `GPS source` auf `NMEA` (die meisten GPS-Module) oder `Ubox` (u-blox-Module).
2. Stelle `GPS Baudrate` ein (`4800`, `9600`, `19200`, `38400`, `57600` oder `115200` — die meisten Module nutzen `9600`).
3. Stelle `GPS Pins` passend zu deiner Verkabelung auf `13,14` (USART) oder `15,16` (LPUART).

Stelle `GPS source` auf `OFF`, wenn du den Empfänger ohne GPS betreiben möchtest.

## Signale mit Autosave aufnehmen und kartieren

Der praktischste Ablauf zum Kartieren von Signalen kombiniert **RPC- (oder UART-)GPS** mit **Autosave**, sodass du
unterwegs nicht jedes Signal von Hand speichern musst.

![Sub-GHz WarDriving Read Config mit aktiviertem Autosave](/screens/subghz/wardriving_config.png)

1. Verbinde deinen Flipper über BLE mit **qUnleashed** (Standortberechtigung erteilt, App läuft) oder stecke dein
   UART-GPS-Modul an.
2. Stelle in `Radio Settings` `GPS source` auf `RPC` (oder `NMEA` / `Ubox`). Optional kannst du `Protocol Names: ON`
   aktivieren, um gespeicherten Dateinamen den Protokollnamen voranzustellen.
3. Öffne `Read`, drücke <kbd>←</kbd> (`Config`) und schalte **`Autosave: ON`** ein.
4. Passe den Empfänger im selben `Config`-Menü für deine Route an:
   - `Frequency` & `Modulation`, oder aktiviere `Hopping` (stelle eine RSSI-Schwelle von `-90dBm` bis `-40dBm` ein),
     um automatisch über mehrere Frequenzen zu scannen.
   - `Remove Duplicates: ON`, um dasselbe Signal nicht immer wieder zu speichern (du kannst auf dieser Zeile auch
     <kbd>OK</kbd> drücken, um die aktuelle Liste sofort zu deduplizieren).
   - `Delete Old Signals on Full Memory: ON`, damit lange Sitzungen weiter aufnehmen, statt den RAM zu füllen.
   - `Ignore ...`-Filter (`ReversRB2`, `Alarms`, `Sensors`, `Princeton`, `Nice Flor-S / Nice One`), um störende Geräte
     auszublenden, die du nicht auf deiner Karte haben möchtest.
   - `Lock Keyboard`, wenn du den Flipper in die Tasche steckst oder in eine Halterung montierst (Entsperren durch
     dreimaliges Drücken von <kbd>Back</kbd>).
5. Kehre zu `Read` zurück und warte auf einen GPS-Fix, bevor du losgehst oder losfährst.

### GPS-Statusanzeigen beim Empfang

- **Status-LED:** blinkt **grün**, wenn GPS einen Fix hat (`Sats > 0`), **rot**, wenn GPS aktiviert ist, aber noch
  keinen Fix hat, und **cyan**, wenn `GPS source` auf `OFF` steht.
- **Zähler unten rechts:** wechselt bei aktiviertem GPS jede Sekunde zwischen der Anzahl aufgenommener Signale und der
  aktuellen Satellitenanzahl.

### Steuerung in `Read`

| Taste | Aktion |
|---|---|
| <kbd>←</kbd> | `Config` öffnen |
| <kbd>↑</kbd> / <kbd>↓</kbd> | Durch aufgenommene Signale blättern (zeigt kurz den Aufnahmezeitstempel) |
| <kbd>OK</kbd> | Signaldetails öffnen (`< Geo`, `Send`, `Save >`) |
| <kbd>OK</kbd> gedrückt halten | Markiertes Signal direkt senden |
| <kbd>→</kbd> gedrückt halten | Markiertes Signal aus der Sitzungsliste löschen |

## Geoinformationen auf dem Flipper anzeigen

Öffne ein beliebiges aufgenommenes Signal aus `Read` und drücke <kbd>←</kbd> (`Geo`), oder öffne eine gespeicherte
Datei aus `Saved` und wähle `Geographic info`:

![Sub-GHz WarDriving Geographic info mit Aufnahmekoordinaten, aktiven Satelliten, Entfernung und Richtung](/screens/subghz/wardriving_geo.png)

Der Bildschirm zeigt die Koordinaten der Aufnahme (`Captured at`), die aktuelle Satellitenzahl (`Sats`), die aktuelle
**Entfernung** (`m` / `km`) und die 8-Punkte-Kompass-**Richtung** (`Dir`) von deiner aktuellen Position zurück zum
Aufnahmeort sowie die aktuelle UTC-GPS-Zeit.

## Signalkarte später auswerten

Jedes gespeicherte Signal ist eine reguläre `.sub`-Datei mit eingebetteten `Lat:`- / `Lon:`-Koordinaten. Du kannst
deine Aufnahmen daher an drei Orten ansehen und nutzen:

- **Am Computer — [map.unleashedflip.com](https://map.unleashedflip.com):** Öffne das Browser-Werkzeug (siehe
  [Web-Tools](/de/mobile/web-tools)) und lade `.sub`-Dateien aus `/ext/subghz/wardriving/` und
  `/ext/subghz/wardriving/autosaved/`, um alle aufgenommenen Signale auf einer interaktiven Karte darzustellen.
- **In [qUnleashed](/de/mobile/qunleashed-app):** Synchronisiere das Archiv deines Flippers — Wardriving-Aufnahmen
  (inklusive Autosaves) erscheinen unter `Archive → Wardriving`, und alle Dateien mit Geotag werden als Kartenpins in
  `Tools → Saved Locations` angezeigt.
- **Auf dem Flipper — [Nearby Files](/de/apps/nearby-files):** Öffne `Apps → GPIO → Nearby Files`, um deine
  aufgenommenen Wardriving-`.sub`-Dateien automatisch nach Entfernung zu deinem aktuellen Standort zu sortieren und die
  nächstgelegenen in Sekunden zu öffnen oder zu emulieren.

## Wo die Dateien liegen

| Pfad | Inhalt |
|---|---|
| `/ext/subghz/wardriving/` | Manuell gespeicherte Wardriving-`.sub`-Dateien |
| `/ext/subghz/wardriving/autosaved/` | Automatisch gespeicherte Signale, wenn `Autosave` auf `ON` steht |

## Verwandte Seiten

- [Nearby Files](/de/apps/nearby-files) — Sub-GHz-, NFC-, RFID- und iButton-Dateien mit Geotag nach Entfernung sortiert durchsuchen
- [Begleit-App qUnleashed](/de/mobile/qunleashed-app) — liefert RPC-GPS über BLE und zeigt gespeicherte Standorte auf der Karte
- [Web-Tools](/de/mobile/web-tools) — enthält [map.unleashedflip.com](https://map.unleashedflip.com)
- [Sub-GHz Read](/de/subghz/read) und [Einstellungen](/de/subghz/settings)
