---
title: Build-Varianten & enthaltene Apps
order: 10
original: [https://github.com/DarkFlippers/unleashed-firmware/blob/dev/ReadMe.md, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/CHANGELOG.md, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/main, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/system]
sources: [unleashed-readme, unleashed-src]
---
# Build-Varianten & enthaltene Apps

Jede Unleashed-Installation besteht aus bis zu **drei Ebenen** von Apps:

1. **System-Apps (eingebaut)** — Teil der Firmware selbst, in **jedem** Build enthalten.
2. **Base-Pack (82 Apps)** — ausgewählte Community-Tools, Sensoren und Spiele, vorinstalliert im **Standard**- und im <span class="ul-build-tag ul-build-e">e</span>-Build.
3. **Extra-Pack (314 Apps)** — die vollständige Community-Sammlung, nur im <span class="ul-build-tag ul-build-e">e</span>-Build vorinstalliert.

## Build-Varianten {#build-variants}

Release-Dateien heißen `flipper-z-f7-update-(version)(e / c).tgz`. Der Buchstabe am Ende bestimmt die vorinstallierten App-Packs:

| Build | Suffix | System-Apps | Base-Pack (82) | Extra-Pack (314) | Geeignet für |
|---|:---:|:---:|:---:|:---:|---|
| **Standard** | *(keins)* | Ja | Ja | Nein | Alltag mit wichtigen Community-Apps |
| <span class="ul-build-tag ul-build-e">e</span> **Extra** | `e` | Ja | Ja | Ja | Alles vorinstalliert (396 Pack-Apps) |
| <span class="ul-build-tag ul-build-c">c</span> **Clean** | `c` | Ja | Nein | Nein | Minimal-Setup für eigene `.fap`-Auswahl |

Am einfachsten installierst oder wechselst du Varianten über den [Web Installer](/de/mobile/web-tools) (siehe [Unleashed installieren](/de/start/install)).

::: tip System-Apps bleiben geschützt
System-Apps sind **nicht** Teil des Base- oder Extra-Packs. Firmware-Updates schreiben sie getrennt auf die SD-Karte — ein App-Pack überschreibt niemals eine System-App.
:::

## Base- und Extra-Packs {#base-and-extra-packs}

Beide Packs werden in [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/tree/dev) gepflegt und lassen sich direkt hier im Wiki mit Screenshots, Pinouts und Anleitungen durchsuchen:

- **[Alle 396 Pack-Apps durchsuchen](/de/apps/pack/)** — nach Pack, Kategorie oder Stichwort filtern
- **[Base-Pack (82 Apps)](/de/apps/pack/?pack=base)** — im **Standard**- und <span class="ul-build-tag ul-build-e">e</span>-Build enthalten
- **[Extra-Pack (314 Apps)](/de/apps/pack/?pack=extra)** — im <span class="ul-build-tag ul-build-e">e</span>-Build enthalten

### Pack manuell installieren oder aktualisieren

Um ein Pack zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen (oder zwischen Firmware-Releases zu aktualisieren):

1. Lade das Base- oder Extra-`.zip` aus den [Releases von xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunter.
2. Entpacke es und kopiere die Kategorie-Ordner nach `/ext/apps/` auf deiner microSD-Karte.
3. Prüfe, dass die API-Version des Packs zur Firmware passt (`Current API:` oben im Firmware-Changelog).

## Eingebaute System-Apps (in jedem Build)

### Hauptmenü

Sub-GHz, Archive, Settings und Kerndienste sind direkt in die Firmware kompiliert. Zusätzlich im Hauptmenü:

| App | Funktion | Herkunft / Autoren |
|---|---|---|
| GPIO | GPIO-Pin-Steuerung, USB-UART-Brücke, 1-Wire/iButton-Tools | OFW |
| iButton | Dallas-/Cyfral-/Metakom-Schlüssel lesen, speichern und emulieren | OFW |
| Infrared | IR-Signale lernen, speichern und senden; Universalfernbedienungen | OFW |
| NFC | NFC-Karten lesen, speichern, emulieren und auswerten | OFW |
| 125 kHz RFID | LF-RFID-Tags lesen, speichern, emulieren und schreiben | OFW |
| Bad USB | DuckyScript-Payloads über USB und BadKB über Bluetooth | OFW + BadKB (Willy-JL, ClaraCrazy, XFW) |
| U2F | FIDO-U2F-Sicherheitstoken über USB ([U2F](/de/apps/u2f)) | OFW |
| Clock | Nachttischuhr mit Helligkeitsregelung, Wecker und Timer ([Clock](/de/apps/clock)) | @nymda, @Willy-JL, @mishamyte, @xMasterX |
| Sub-GHz Remote | Bis zu 5 gespeicherte `.sub`-Dateien auf Tasten legen ([Sub-GHz Remote](/de/subghz/remote)) | @gid9798, @xMasterX |

### In `Main Menu → Apps`

| App | Ordner | Funktion | Herkunft / Autoren |
|---|---|---|---|
| MFKey | NFC | MIFARE-Classic-Schlüssel aus Detect-Reader-Nonces berechnen ([MFKey](/de/nfc/mfkey-app)) | @noproto |
| T5577 | RFID | T5577-Blöcke lesen, bearbeiten, schreiben, löschen und Passwörter mitschneiden ([T5577](/de/rfid/t5577-app)) | @mishamyte |
| Nice O-Code | Sub-GHz | Installateur-Code von Nice-O-Code-Fernbedienungen ermitteln ([Nice O-Code](/de/subghz/nice-o-code)) | @xMasterX |
| Security+ PIN | Sub-GHz | Tastatur-PIN aus Security+-2.0-Aufzeichnungen ermitteln ([Security+ PIN](/de/subghz/secplus-pin)) | @xMasterX |
| Seed Capturer | Sub-GHz | Fix+Hop-Paare zur Offline-Seed-Wiederherstellung sammeln ([Seed Capturer](/de/subghz/seed-capturer)) | @xMasterX |
| Remote Analyzer | Sub-GHz | Fernbedienungen am internen CC1101 mit Frequenzanalysator dekodieren ([Remote Analyzer](/de/subghz/remote-analyzer)) | @xMasterX |
| Sub-GHz RAW Edit | Sub-GHz | RAW-`.sub`-Aufnahmen schneiden, zusammenführen und dekodieren ([RAW-Editor](/de/subghz/raw-editor)) | Lechnio |
| SIM800 | GPIO | SIM800C/SIM800L-GSM-Modul steuern: Anrufe, SMS, USSD, AT ([SIM800](/de/gpio/sim800)) | @xMasterX |
| FindMy Flipper | Bluetooth | BLE-Beacon für Apple Find My / Google Find My Device ([FindMy Flipper](/de/apps/find-my-flipper)) | @MatthewKuKanich |
| USB Keyboard & Mouse | USB | HID-Tastatur/-Maus-Fernbedienung über USB ([HID-Fernbedienung](/de/apps/hid-remote)) | OFW |
| Bluetooth Remote | Bluetooth | HID-Tastatur/-Maus-Fernbedienung über Bluetooth ([HID-Fernbedienung](/de/apps/hid-remote)) | OFW |
| Snake Game | Games | Klassisches Snake ([Snake](/de/apps/snake)) | OFW |

Unleashed enthält außerdem **Hauptmenü-Stile** (`Settings → Main Menu → Style`, siehe [Hauptmenü-Stile](/de/apps/menu-styles)) sowie den **JavaScript-Runner** für `.js`-Skripte (siehe [JavaScript](/de/dev/js-about)).

## Offizieller Flipper-Apps-Katalog

Unleashed bleibt API-kompatibel zur offiziellen Firmware. Du kannst Apps daher auch direkt über [Flipper Lab](https://lab.flipper.net/apps) oder den Tab **Apps** in der [Flipper-Mobil-App](/de/mobile/mobile-app) installieren (siehe [Apps auf der SD-Karte](/de/apps/sd-card-apps)).

## Verwandte Seiten

- [App-Packs-Verzeichnis (396 Apps)](/de/apps/pack/)
- [Apps auf der SD-Karte (.fap)](/de/apps/sd-card-apps)
- [Fehlerbehebung bei Apps](/de/apps/troubleshoot)
- [Unleashed installieren](/de/start/install)
