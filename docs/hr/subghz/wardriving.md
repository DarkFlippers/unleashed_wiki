---
title: Sub-GHz WarDriving
order: 205
original: [https://github.com/xMasterX/all-the-plugins/tree/main/base_pack/subghz_wardriving, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/ReadMe.md]
sources: [unleashed-src, unleashed-readme]
---
# Sub-GHz WarDriving

**Sub-GHz WarDriving** (`Apps → Sub-GHz → Sub-GHz WarDriving`) je Sub-GHz prijemnik s podrškom za GPS, izrađen za
**mapiranje Sub-GHz signala** na nekom području. Svaki dekodirani signal označava se vašim trenutačnim GPS koordinatama
i može se automatski spremiti dok hodate ili se vozite.

::: tip Unleashed
Sub-GHz WarDriving dolazi u paketu **Base Apps** uključenom u standardne i `e` inačice Unleasheda (pogledajte
[Aplikacije uključene u Unleashed](/hr/apps/catalog)). **Ne** trebate hardverski GPS modul — GPS možete prenositi
izravno s mobitela putem Bluetootha koristeći prateću aplikaciju [qUnleashed](/hr/mobile/qunleashed-app) u načinu **RPC**.
:::

::: warning
Koristite ovu aplikaciju samo s vlastitom opremom ili za zakonito istraživanje i terenska mjerenja.
:::

## Glavni izbornik

![Glavni izbornik aplikacije Sub-GHz WarDriving: Read, Saved, Radio Settings](/screens/subghz/wardriving_menu.png)

| Stavka izbornika | Što radi |
|---|---|
| `Read` | Osluškuje Sub-GHz signale i svaku snimku označava trenutačnim GPS koordinatama |
| `Saved` | Otvara spremljene wardriving `.sub` datoteke za emulaciju, preimenovanje, brisanje ili pregled geografskih podataka |
| `Radio Settings` | Odabir unutarnjeg/vanjskog radija, snage odašiljanja, **GPS source**, UART pinova/baudratea, naziva datoteka i koraka brojača |

## Postavljanje GPS-a

Otvorite `Radio Settings` i postavite `GPS source` prema načinu na koji isporučujete podatke o lokaciji:

![Postavke Radio Settings u aplikaciji Sub-GHz WarDriving s opcijom GPS source postavljenom na RPC](/screens/subghz/wardriving_radio_settings.png)

### Opcija 1: GPS s mobitela putem RPC-a (bez hardverskog modula)

Postavite **`GPS source` → `RPC`** kako biste preuzimali koordinate izravno sa svog mobilnog uređaja putem veze
**Bluetooth (BLE)** (ili USB-a) iz prateće aplikacije **[qUnleashed](/hr/mobile/qunleashed-app)**.

::: important Zahtjevi na mobitelu za RPC način
- Instalirajte i povežite **[qUnleashed](/hr/mobile/qunleashed-app)** sa svojim Flipperom putem Bluetootha (ili USB-a).
- Dopustite **pristup lokaciji** za qUnleashed u dopuštenjima svog mobitela.
- **Držite qUnleashed pokrenutim** tijekom wardrivinga kako bi Flipper nastavio primati koordinate (na Androidu servis u
  prednjem planu aplikacije qUnleashed održava BLE vezu aktivnom u pozadini).
:::

Kada je odabran `RPC`, opcije `GPS Baudrate` i `GPS Pins` su zaključane (`Not used in this source`) — na Flipperu ne
treba ništa drugo konfigurirati.

### Opcija 2: Vanjski UART GPS modul

Ako koristite žičani GPS modul na GPIO zaglavlju Flippera:

1. Postavite `GPS source` na `NMEA` (većina GPS modula) ili `Ubox` (u-blox moduli).
2. Postavite `GPS Baudrate` (`4800`, `9600`, `19200`, `38400`, `57600` ili `115200` — većina modula koristi `9600`).
3. Postavite `GPS Pins` na `13,14` (USART) ili `15,16` (LPUART) u skladu s vašim ožičenjem.

Postavite `GPS source` na `OFF` ako želite pokrenuti prijemnik bez GPS-a.

## Snimanje i mapiranje signala uz Autosave

Najkorisniji tijek rada za mapiranje signala jest kombiniranje **RPC (ili UART) GPS-a** i opcije **Autosave**, tako da ne
morate ručno spremati svaki signal dok ste u pokretu.

![Konfiguracija Read načina u aplikaciji Sub-GHz WarDriving s uključenom opcijom Autosave](/screens/subghz/wardriving_config.png)

1. Povežite Flipper s aplikacijom **qUnleashed** putem BLE-a (dopuštenje za lokaciju odobreno, aplikacija pokrenuta) ili
   priključite svoj UART GPS modul.
2. U `Radio Settings` postavite `GPS source` na `RPC` (ili `NMEA` / `Ubox`). Po želji uključite `Protocol Names: ON` kako
   biste nazivima spremljenih datoteka dodali prefiks naziva protokola.
3. Otvorite `Read`, pritisnite <kbd>←</kbd> (`Config`) i uključite **`Autosave: ON`**.
4. U istom izborniku `Config` podesite prijemnik za svoju rutu:
   - `Frequency` i `Modulation`, ili uključite `Hopping` (postavite prag RSSI-ja od `-90dBm` do `-40dBm`) za automatsko
     skeniranje kroz više frekvencija.
   - `Remove Duplicates: ON` kako biste izbjegli stalno spremanje istog signala (možete i pritisnuti <kbd>OK</kbd> na tom
     retku za trenutačnu deduplikaciju trenutnog popisa).
   - `Delete Old Signals on Full Memory: ON` kako bi duge sesije nastavile snimati umjesto da popune RAM.
   - Filtre `Ignore ...` (`ReversRB2`, `Alarms`, `Sensors`, `Princeton`, `Nice Flor-S / Nice One`) za preskakanje šumnih
     uređaja koje ne želite na svojoj karti.
   - `Lock Keyboard` ako Flipper stavljate u džep ili nosač (otključajte pritiskom na <kbd>Back</kbd> tri puta).
5. Vratite se u `Read` i pričekajte GPS fiks prije nego što krenete.

### Pokazatelji stanja GPS-a tijekom primanja

- **Statusna LED dioda:** treperi **zeleno** kada GPS ima fiks (`Sats > 0`), **crveno** kada je GPS uključen, ali još nema
  fiks, te **cijan** kada je `GPS source` postavljen na `OFF`.
- **Brojač u donjem desnom kutu:** svake se sekunde izmjenjuje između broja snimljenih signala i trenutačnog broja satelita
  kada je GPS uključen.

### Kontrole u načinu `Read`

| Tipka | Radnja |
|---|---|
| <kbd>←</kbd> | Otvara `Config` |
| <kbd>↑</kbd> / <kbd>↓</kbd> | Pregledavanje snimljenih signala (kratko prikazuje vremensku oznaku snimke) |
| <kbd>OK</kbd> | Otvara pojedinosti signala (`< Geo`, `Send`, `Save >`) |
| Držanje <kbd>OK</kbd> | Brzo odašiljanje označenog signala |
| Držanje <kbd>→</kbd> | Brisanje označenog signala s popisa sesije |

## Pregled geografskih podataka na Flipperu

Otvorite bilo koji snimljeni signal iz `Read` i pritisnite <kbd>←</kbd> (`Geo`), ili otvorite spremljenu datoteku iz
`Saved` i odaberite `Geographic info`:

![Zaslon Geographic info u aplikaciji Sub-GHz WarDriving koji prikazuje koordinate snimke, aktivne satelite, udaljenost i smjer](/screens/subghz/wardriving_geo.png)

Zaslon prikazuje koordinate na kojima je signal snimljen (`Captured at`), trenutačni broj satelita (`Sats`),
trenutačnu **udaljenost** (`m` / `km`) i **smjer** kompasa u 8 točaka (`Dir`) od vašeg trenutačnog položaja natrag do
mjesta snimanja te trenutačno UTC GPS vrijeme.

## Naknadni pregled karte signala

Svaki spremljeni signal standardna je `.sub` datoteka s ugrađenim koordinatama `Lat:` / `Lon:`, pa svoje snimke možete
pregledavati i koristiti na tri mjesta:

- **Na računalu — [map.unleashedflip.com](https://map.unleashedflip.com):** otvorite alat u pregledniku (pogledajte
  [Web-alati](/hr/mobile/web-tools)) i učitajte `.sub` datoteke iz `/ext/subghz/wardriving/` i
  `/ext/subghz/wardriving/autosaved/` kako biste sve snimljene signale prikazali na interaktivnoj karti.
- **U aplikaciji [qUnleashed](/hr/mobile/qunleashed-app):** sinkronizirajte arhivu Flippera — wardriving snimke
  (uključujući automatski spremljene) pojavljuju se pod `Archive → Wardriving`, a sve geooznačene datoteke prikazane su kao
  oznake na karti u `Tools → Saved Locations`.
- **Na Flipperu — [Nearby Files](/hr/apps/nearby-files):** otvorite `Apps → GPIO → Nearby Files` za automatsko
  sortiranje snimljenih wardriving `.sub` datoteka prema udaljenosti od vaše trenutačne lokacije te otvaranje/emulaciju
  najbližih u nekoliko sekundi.

## Gdje se spremaju datoteke

| Putanja | Sadržaj |
|---|---|
| `/ext/subghz/wardriving/` | Ručno spremljene wardriving `.sub` datoteke |
| `/ext/subghz/wardriving/autosaved/` | Signali automatski spremljeni kada je `Autosave` uključen (`ON`) |

## Povezane stranice

- [Nearby Files](/hr/apps/nearby-files) — pregledavanje geooznačenih Sub-GHz, NFC, RFID i iButton datoteka sortiranih po udaljenosti
- [Prateća aplikacija qUnleashed](/hr/mobile/qunleashed-app) — pruža RPC GPS putem BLE-a i prikazuje spremljene lokacije
- [Web-alati](/hr/mobile/web-tools) — uključuje [map.unleashedflip.com](https://map.unleashedflip.com)
- [Sub-GHz Read](/hr/subghz/read) i [Postavke](/hr/subghz/settings)
