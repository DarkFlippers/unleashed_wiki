---
title: Nearby Files
order: 135
original: [https://github.com/xMasterX/all-the-plugins/tree/main/base_pack/nearby_files, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/ReadMe.md]
sources: [unleashed-src, unleashed-readme]
---
# Nearby Files

**Nearby Files** (`Apps → GPIO → Nearby Files`) è un file browser basato sul GPS per Flipper Zero. Scansiona i tuoi
file **Sub-GHz**, **NFC**, **RFID 125 kHz** e **iButton** salvati, filtra quelli che hanno coordinate GPS, li ordina
**dal più vicino** rispetto a dove ti trovi e apre quello che scegli direttamente nella sua app nativa.

::: tip Unleashed
Nearby Files è incluso nel pacchetto **Base Apps** fornito nelle build Unleashed normali ed `e` (vedi
[App incluse in Unleashed](/it/apps/catalog)). Funziona con **qUnleashed** via Bluetooth/USB in modalità **RPC** oltre
che con moduli GPS UART esterni, e si abbina direttamente a [Sub-GHz WarDriving](/it/subghz/wardriving).
:::

## Come funziona

![Elenco di Nearby Files con i file salvati ordinati per distanza](/screens/apps/nearby_files_list.png)

1. Quando avvii l'app, attende un fix GPS valido (`Waiting for GPS...` con conteggio satelliti in tempo reale) e poi
   scansiona la scheda SD (`Calculating distances...`).
2. Ogni file supportato che contiene coordinate valide viene ordinato per distanza in linea d'aria dalla tua posizione
   attuale e mostrato come `[15m] Name`, `[180m] Name`, `[1.3km] Name` o `[23km] Name`.
3. Premi <kbd>OK</kbd> su qualsiasi voce per avviare l'app corrispondente del Flipper direttamente su quel file. Quando
   esci da quell'app, il Flipper ti riporta automaticamente in Nearby Files.
4. Mentre scorri l'elenco, Nearby Files intenzionalmente **non** riordina in tempo reale, così una voce non salta mai
   sotto il dito proprio mentre premi <kbd>OK</kbd>. Dopo esserti spostato in un nuovo punto, premi <kbd>Back</kbd> e
   scegli `Refresh List`.

### Tipi di file supportati

Nearby Files scansiona ricorsivamente queste quattro cartelle (saltando le sottocartelle `assets/` e i file nascosti
che iniziano con un punto):

| Cartella | Estensione | Si apre in |
|---|---|---|
| `/ext/subghz/` | `.sub` | Sub-GHz (include `/ext/subghz/wardriving/` e `/autosaved/`) |
| `/ext/nfc/` | `.nfc` | NFC |
| `/ext/lfrfid/` | `.rfid` | RFID 125 kHz |
| `/ext/ibutton/` | `.ibtn` | iButton |

## Menu e sorgente GPS

Premi <kbd>Back</kbd> dall'elenco dei file (o dalla schermata di attesa GPS) per aprire il menu:

![Menu di Nearby Files: Refresh List, Add GPS to file, GPS Source](/screens/apps/nearby_files_menu.png)

| Voce di menu | Cosa fa |
|---|---|
| `Refresh List` | Rilegge il fix GPS attuale e riscansiona/riordina tutti i file geotaggati |
| `Add GPS to file` | Inserisce le coordinate GPS attuali in qualsiasi file `.sub`, `.nfc`, `.rfid` o `.ibtn` esistente |
| `GPS Source` | Passa tra `Companion app (RPC)` e `UART module (NMEA)` |
| `GPS Baudrate` | Imposta il baudrate UART (`4800`–`115200`, predefinito `9600`); bloccato in modalità RPC |
| `About` | Versione dell'app e crediti |
| `Exit` | Chiude Nearby Files |

### Scegliere la sorgente GPS

![Selezione GPS Source in Nearby Files con Companion app (RPC) selezionato](/screens/apps/nearby_files_gps_source.png)

#### Companion app (RPC) — GPS del telefono via BLE o USB

Scegli **`Companion app (RPC)`** per ottenere le coordinate GPS dal telefono tramite l'app companion
**[qUnleashed](/it/mobile/qunleashed-app)**, senza hardware aggiuntivo collegato al Flipper.

::: important Requisiti sul telefono per la modalità RPC
- Collega **[qUnleashed](/it/mobile/qunleashed-app)** al Flipper via Bluetooth (BLE) o USB.
- Concedi l'**accesso alla posizione** a qUnleashed sul telefono.
- **Tieni qUnleashed in esecuzione** mentre usi Nearby Files (se l'app è chiusa o disconnessa, Nearby Files mostra
  `No USB/BLE GPS` / `Connect companion GPS`).
:::

In modalità RPC, `GPS Baudrate` è bloccato (`Not used in RPC mode`).

#### UART module (NMEA) — modulo GPS esterno

Scegli **`UART module (NMEA)`** se hai un modulo GPS NMEA esterno collegato all'header GPIO:

| Pin modulo GPS | Pin GPIO Flipper Zero |
|---|---|
| `VCC` | Pin `9` (`3.3V`) |
| `GND` | Pin `11` o `18` (`GND`) |
| `TX` | Pin `14` (`RX`) |
| `RX` | Pin `13` (`TX`) |

Imposta `GPS Baudrate` in base al tuo modulo (quasi tutti i moduli usano `9600`). Se riscontri conflitti sulla UART,
assicurati che `Settings → Expansion Modules → Listen UART` sia impostato su `None`.

## Taggare file esistenti (`Add GPS to file`)

Puoi aggiungere le coordinate GPS a qualsiasi chiave o telecomando che hai già salvato — per esempio il badge NFC
dell'ufficio, il tag 125 kHz del condominio, la chiave iButton o il telecomando `.sub` del garage:

1. Fermati vicino alla porta, alla sbarra o al lettore e attendi che Nearby Files ottenga il fix GPS.
2. Premi <kbd>Back</kbd> per aprire il menu e seleziona **`Add GPS to file`**.
3. Scegli la categoria (`SubGHz file`, `NFC file`, `LF RFID file` o `iButton file`) e seleziona il file.
4. Nearby Files scrive (o aggiorna) `Lat:` e `Lon:` con 6 cifre decimali direttamente dentro il file.

Nei file `.sub`, `Lat:` e `Lon:` vengono inseriti subito prima di `Protocol:`; nei file `.nfc`, `.rfid` e `.ibtn`
vengono aggiunti alla fine.

### Formato delle coordinate

Nearby Files riconosce una qualsiasi di queste coppie di campi all'interno di un file Flipper (valori nulli o mancanti
vengono ignorati):

```text
Lat: 55.755826
Lon: 37.617300
```

Sono accettati anche `Latitude:` / `Longitude:` (e il vecchio `Latitute:`), quindi i file creati da
**[Sub-GHz WarDriving](/it/subghz/wardriving)** o modificati a mano funzionano subito.

## Uso con Sub-GHz WarDriving e strumenti mappa

- **[Sub-GHz WarDriving](/it/subghz/wardriving):** acquisisci segnali con `Autosave: ON` — ogni file `.sub` in
  `/ext/subghz/wardriving/` è già geotaggato e compare automaticamente in Nearby Files ogni volta che torni in quella
  zona.
- **Visualizzatori su mappa:** qualsiasi file `.sub`, `.nfc`, `.rfid` o `.ibtn` etichettato con `Add GPS to file` (o
  salvato da WarDriving) può essere visto anche su mappa su
  **[map.unleashedflip.com](https://map.unleashedflip.com)** o in **[qUnleashed](/it/mobile/qunleashed-app)**
  (`Tools → Saved Locations`).

## Dove sono salvate le impostazioni

| Percorso | Contenuto |
|---|---|
| `/ext/apps_data/nearby_files/config.bin` | Sorgente GPS e baudrate UART salvati |

## Pagine correlate

- [Sub-GHz WarDriving](/it/subghz/wardriving) — acquisire e geotaggare automaticamente segnali Sub-GHz
- [App companion qUnleashed](/it/mobile/qunleashed-app) — GPS RPC su BLE e `Tools → Saved Locations`
- [Strumenti web](/it/mobile/web-tools) — [map.unleashedflip.com](https://map.unleashedflip.com)
- [App incluse in Unleashed](/it/apps/catalog)
