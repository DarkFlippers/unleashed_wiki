---
title: Nearby Files
order: 135
original: [https://github.com/xMasterX/all-the-plugins/tree/main/base_pack/nearby_files, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/ReadMe.md]
sources: [unleashed-src, unleashed-readme]
---
# Nearby Files

**Nearby Files** (`Apps → GPIO → Nearby Files`) preglednik je datoteka za Flipper Zero temeljen na GPS-u. Pretražuje vaše
spremljene **Sub-GHz**, **NFC**, **125 kHz RFID** i **iButton** datoteke, filtrira one koje imaju GPS koordinate,
sortira ih **od najbliže prema najdaljoj** u odnosu na mjesto gdje stojite te odabranu datoteku otvara izravno u
njezinoj matičnoj aplikaciji.

::: tip Unleashed
Nearby Files dolazi u paketu **Base Apps** uključenom u standardne i `e` inačice Unleasheda (pogledajte
[Aplikacije uključene u Unleashed](/hr/apps/catalog)). Radi s aplikacijom **qUnleashed** putem Bluetootha/USB-a u načinu
**RPC**, kao i s vanjskim UART GPS modulima, te se izravno nadopunjuje s aplikacijom [Sub-GHz WarDriving](/hr/subghz/wardriving).
:::

## Kako radi

![Popis u aplikaciji Nearby Files koji prikazuje spremljene datoteke sortirane po udaljenosti](/screens/apps/nearby_files_list.png)

1. Kada pokrenete aplikaciju, ona čeka valjani GPS fiks (`Waiting for GPS...` uz trenutačni broj satelita), a zatim
   pretražuje vašu SD karticu (`Calculating distances...`).
2. Svaka podržana datoteka koja sadrži valjane koordinate rangira se prema zračnoj udaljenosti od vaše trenutačne
   lokacije i prikazuje kao `[15m] Name`, `[180m] Name`, `[1.3km] Name` ili `[23km] Name`.
3. Pritisnite <kbd>OK</kbd> na bilo kojoj stavci kako biste izravno pokrenuli odgovarajuću Flipper aplikaciju s tom
   datotekom. Kada izađete iz te aplikacije, Flipper vas automatski vraća u Nearby Files.
4. Dok listate popis, Nearby Files namjerno **ne** sortira uživo kako vam stavka nikad ne bi skočila pod palcem baš u
   trenutku kada pritisnete <kbd>OK</kbd>. Nakon što se premjestite na drugo mjesto, pritisnite <kbd>Back</kbd> i odaberite
   `Refresh List`.

### Podržane vrste datoteka

Nearby Files rekurzivno pretražuje ove četiri mape (preskačući podmape `assets/` i skrivene datoteke koje počinju točkom):

| Mapa | Nastavak | Otvara se u |
|---|---|---|
| `/ext/subghz/` | `.sub` | Sub-GHz (uključuje `/ext/subghz/wardriving/` i `/autosaved/`) |
| `/ext/nfc/` | `.nfc` | NFC |
| `/ext/lfrfid/` | `.rfid` | 125 kHz RFID |
| `/ext/ibutton/` | `.ibtn` | iButton |

## Izbornik i izvor GPS-a

Pritisnite <kbd>Back</kbd> s popisa datoteka (ili sa zaslona čekanja GPS-a) za otvaranje izbornika:

![Izbornik aplikacije Nearby Files: Refresh List, Add GPS to file, GPS Source](/screens/apps/nearby_files_menu.png)

| Stavka izbornika | Što radi |
|---|---|
| `Refresh List` | Ponovno očitava vaš trenutačni GPS fiks te ponovno skenira i sortira sve geooznačene datoteke |
| `Add GPS to file` | Upisuje vaše trenutačne GPS koordinate u bilo koju postojeću `.sub`, `.nfc`, `.rfid` ili `.ibtn` datoteku |
| `GPS Source` | Prebacivanje između `Companion app (RPC)` i `UART module (NMEA)` |
| `GPS Baudrate` | Postavlja UART baudrate (`4800`–`115200`, zadano `9600`); zaključano u RPC načinu |
| `About` | Inačica aplikacije i zasluge |
| `Exit` | Zatvara Nearby Files |

### Odabir izvora GPS-a

![Odabir opcije GPS Source u aplikaciji Nearby Files s odabranim Companion app (RPC)](/screens/apps/nearby_files_gps_source.png)

#### Companion app (RPC) — GPS s mobitela putem BLE-a ili USB-a

Odaberite **`Companion app (RPC)`** za preuzimanje GPS koordinata s mobitela pomoću prateće aplikacije
**[qUnleashed](/hr/mobile/qunleashed-app)**, bez ikakvog dodatnog hardvera priključenog na Flipper.

::: important Zahtjevi na mobitelu za RPC način
- Povežite **[qUnleashed](/hr/mobile/qunleashed-app)** sa svojim Flipperom putem Bluetootha (BLE) ili USB-a.
- Odobrite **pristup lokaciji** aplikaciji qUnleashed na svom mobitelu.
- **Držite qUnleashed pokrenutim** dok koristite Nearby Files (ako je aplikacija zatvorena ili nije povezana, Nearby Files
  prikazuje `No USB/BLE GPS` / `Connect companion GPS`).
:::

U RPC načinu opcija `GPS Baudrate` je zaključana (`Not used in RPC mode`).

#### UART module (NMEA) — vanjski GPS modul

Odaberite **`UART module (NMEA)`** ako imate vanjski NMEA GPS modul spojen na GPIO zaglavlje:

| Pin GPS modula | GPIO pin Flipper Zeroa |
|---|---|
| `VCC` | Pin `9` (`3.3V`) |
| `GND` | Pin `11` ili `18` (`GND`) |
| `TX` | Pin `14` (`RX`) |
| `RX` | Pin `13` (`TX`) |

Postavite `GPS Baudrate` tako da odgovara vašem modulu (većina modula koristi `9600`). Ako naiđete na sukobe UART-a,
provjerite je li `Settings → Expansion Modules → Listen UART` postavljeno na `None`.

## Označavanje postojećih datoteka (`Add GPS to file`)

GPS koordinate možete dodati bilo kojem ključu ili daljinskom upravljaču koji već imate spremljen — primjerice uredskoj
NFC kartici, 125 kHz privjesku za zgradu, iButton ključu ili garažnom `.sub` daljinskom upravljaču:

1. Stanite blizu vrata, rampe ili čitača i pričekajte dok Nearby Files ne dobije GPS fiks.
2. Pritisnite <kbd>Back</kbd> za otvaranje izbornika i odaberite **`Add GPS to file`**.
3. Odaberite kategoriju (`SubGHz file`, `NFC file`, `LF RFID file` ili `iButton file`) i odaberite datoteku.
4. Nearby Files zapisuje (ili ažurira) `Lat:` i `Lon:` sa 6 decimalnih mjesta izravno unutar datoteke.

U `.sub` datotekama `Lat:` i `Lon:` umeću se neposredno prije `Protocol:`; u `.nfc`, `.rfid` i `.ibtn` datotekama
dodaju se na kraj.

### Format koordinata

Nearby Files prepoznaje bilo koji od ovih parova polja unutar Flipper datoteke (nulte ili nedostajuće vrijednosti se
preskaču):

```text
Lat: 55.755826
Lon: 37.617300
```

`Latitude:` / `Longitude:` (kao i stariji oblik `Latitute:`) također se prihvaćaju, pa datoteke koje je stvorio
**[Sub-GHz WarDriving](/hr/subghz/wardriving)** ili koje su uređene ručno rade bez ikakvih prilagodbi.

## Korištenje sa Sub-GHz WarDrivingom i alatima za karte

- **[Sub-GHz WarDriving](/hr/subghz/wardriving):** snimajte signale uz `Autosave: ON` — svaka `.sub` datoteka u
  `/ext/subghz/wardriving/` već je geooznačena i automatski se prikazuje u aplikaciji Nearby Files kad god se vratite na
  to područje.
- **Preglednici karata:** svaka `.sub`, `.nfc`, `.rfid` ili `.ibtn` datoteka označena opcijom `Add GPS to file` (ili
  spremljena putem WarDrivinga) može se pregledati i na karti na **[map.unleashedflip.com](https://map.unleashedflip.com)**
  ili u aplikaciji **[qUnleashed](/hr/mobile/qunleashed-app)** (`Tools → Saved Locations`).

## Gdje se spremaju postavke

| Putanja | Sadržaj |
|---|---|
| `/ext/apps_data/nearby_files/config.bin` | Spremljeni izvor GPS-a i UART baudrate |

## Povezane stranice

- [Sub-GHz WarDriving](/hr/subghz/wardriving) — snimanje i automatsko geooznačavanje Sub-GHz signala
- [Prateća aplikacija qUnleashed](/hr/mobile/qunleashed-app) — RPC GPS putem BLE-a i `Tools → Saved Locations`
- [Web-alati](/hr/mobile/web-tools) — [map.unleashedflip.com](https://map.unleashedflip.com)
- [Aplikacije uključene u Unleashed](/hr/apps/catalog)
