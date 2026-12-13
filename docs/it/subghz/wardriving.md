---
title: Sub-GHz WarDriving
order: 205
original: [https://github.com/xMasterX/all-the-plugins/tree/main/base_pack/subghz_wardriving, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/ReadMe.md]
sources: [unleashed-src, unleashed-readme]
---
# Sub-GHz WarDriving

**Sub-GHz WarDriving** (`Apps → Sub-GHz → Sub-GHz WarDriving`) è un ricevitore Sub-GHz con supporto GPS pensato per
**mappare i segnali Sub-GHz** in un'area. Ogni segnale decodificato viene contrassegnato con le tue coordinate GPS
attuali e può essere salvato automaticamente mentre cammini o guidi.

::: tip Unleashed
Sub-GHz WarDriving è incluso nel pacchetto **Base Apps** fornito nelle build Unleashed normali ed `e` (vedi
[App incluse in Unleashed](/it/apps/catalog)). **Non** hai bisogno di un modulo GPS hardware: puoi trasmettere il GPS
direttamente dal telefono via Bluetooth usando l'app companion [qUnleashed](/it/mobile/qunleashed-app) in modalità
**RPC**.
:::

::: warning
Usa questa app solo con apparecchiature di tua proprietà o per ricerca lecita e rilievi sul campo.
:::

## Menu principale

![Menu principale di Sub-GHz WarDriving: Read, Saved, Radio Settings](/screens/subghz/wardriving_menu.png)

| Voce di menu | Cosa fa |
|---|---|
| `Read` | Ascolta i segnali Sub-GHz e abbina ogni acquisizione alle coordinate GPS in tempo reale |
| `Saved` | Apre i file `.sub` di wardriving salvati per emularli, rinominarli, eliminarli o vedere le info geografiche |
| `Radio Settings` | Sceglie radio interna/esterna, potenza TX, **GPS source**, pin/baudrate UART, nomi file e passo del contatore |

## Configurare il GPS

Apri `Radio Settings` e imposta `GPS source` in base a come fornisci i dati di posizione:

![Radio Settings di Sub-GHz WarDriving con GPS source impostato su RPC](/screens/subghz/wardriving_radio_settings.png)

### Opzione 1: GPS del telefono via RPC (nessun modulo hardware)

Imposta **`GPS source` → `RPC`** per ricevere le coordinate direttamente dal tuo dispositivo mobile tramite
collegamento **Bluetooth (BLE)** (o USB) dall'app companion **[qUnleashed](/it/mobile/qunleashed-app)**.

::: important Requisiti sul telefono per la modalità RPC
- Installa e collega **[qUnleashed](/it/mobile/qunleashed-app)** al Flipper via Bluetooth (o USB).
- Consenti l'**accesso alla posizione** per qUnleashed nelle autorizzazioni del telefono.
- **Tieni qUnleashed in esecuzione** durante il wardriving in modo che il Flipper continui a ricevere le coordinate
  (su Android il servizio in primo piano di qUnleashed mantiene attivo il collegamento BLE in background).
:::

Quando `RPC` è selezionato, `GPS Baudrate` e `GPS Pins` sono bloccati (`Not used in this source`) e sul Flipper non
serve configurare altro.

### Opzione 2: Modulo GPS UART esterno

Se usi un modulo GPS cablato sull'header GPIO del Flipper:

1. Imposta `GPS source` su `NMEA` (la maggior parte dei moduli GPS) o `Ubox` (moduli u-blox).
2. Imposta `GPS Baudrate` (`4800`, `9600`, `19200`, `38400`, `57600` o `115200` — quasi tutti i moduli usano `9600`).
3. Imposta `GPS Pins` su `13,14` (USART) o `15,16` (LPUART) in base al cablaggio.

Imposta `GPS source` su `OFF` se vuoi usare il ricevitore senza GPS.

## Acquisire e mappare segnali con Autosave

Il flusso più pratico per mappare i segnali è combinare il **GPS via RPC (o UART)** con **Autosave**, così non devi
salvare ogni segnale a mano mentre ti sposti.

![Configurazione di Read in Sub-GHz WarDriving con Autosave attivo](/screens/subghz/wardriving_config.png)

1. Collega il Flipper a **qUnleashed** via BLE (permesso di posizione concesso, app in esecuzione), oppure collega il
   modulo GPS UART.
2. In `Radio Settings`, imposta `GPS source` su `RPC` (oppure `NMEA` / `Ubox`). Volendo attiva `Protocol Names: ON` per
   aggiungere il nome del protocollo come prefisso ai file salvati.
3. Apri `Read`, premi <kbd>←</kbd> (`Config`) e attiva **`Autosave: ON`**.
4. Nello stesso menu `Config`, regola il ricevitore per il tuo percorso:
   - `Frequency` e `Modulation`, oppure attiva `Hopping` (imposta una soglia RSSI da `-90dBm` a `-40dBm`) per
     scansionare automaticamente più frequenze.
   - `Remove Duplicates: ON` per evitare di salvare lo stesso segnale più e più volte (puoi anche premere <kbd>OK</kbd>
     su questa riga per deduplicare subito l'elenco corrente).
   - `Delete Old Signals on Full Memory: ON` così le sessioni lunghe continuano ad acquisire invece di saturare la RAM.
   - I filtri `Ignore ...` (`ReversRB2`, `Alarms`, `Sensors`, `Princeton`, `Nice Flor-S / Nice One`) per ignorare i
     dispositivi rumorosi che non vuoi sulla mappa.
   - `Lock Keyboard` se metti il Flipper in tasca o su un supporto (sblocca premendo <kbd>Back</kbd> tre volte).
5. Torna a `Read` e attendi un fix GPS prima di muoverti.

### Indicatori di stato GPS durante la ricezione

- **LED di stato:** lampeggia **verde** quando il GPS ha il fix (`Sats > 0`), **rosso** quando il GPS è attivo ma non
  ha ancora il fix e **ciano** quando `GPS source` è `OFF`.
- **Contatore in basso a destra:** alterna ogni secondo il numero di segnali acquisiti e il numero di satelliti in tempo
  reale quando il GPS è attivo.

### Controlli in `Read`

| Tasto | Azione |
|---|---|
| <kbd>←</kbd> | Apre `Config` |
| <kbd>↑</kbd> / <kbd>↓</kbd> | Scorre i segnali acquisiti (mostra brevemente l'ora dell'acquisizione) |
| <kbd>OK</kbd> | Apre i dettagli del segnale (`< Geo`, `Send`, `Save >`) |
| Tieni premuto <kbd>OK</kbd> | Trasmette rapidamente il segnale evidenziato |
| Tieni premuto <kbd>→</kbd> | Elimina il segnale evidenziato dall'elenco della sessione |

## Vedere le informazioni geografiche sul Flipper

Apri qualsiasi segnale acquisito da `Read` e premi <kbd>←</kbd> (`Geo`), oppure apri un file salvato da `Saved` e
scegli `Geographic info`:

![Schermata Geographic info di Sub-GHz WarDriving con coordinate di acquisizione, satelliti live, distanza e direzione](/screens/subghz/wardriving_geo.png)

La schermata mostra le coordinate in cui il segnale è stato acquisito (`Captured at`), il numero di satelliti in tempo
reale (`Sats`), la **distanza** live (`m` / `km`) e la **direzione** a 8 punti cardinali (`Dir`) dalla tua posizione
attuale al punto di acquisizione, oltre all'ora GPS UTC corrente.

## Rivedere la mappa dei segnali in seguito

Ogni segnale salvato è un normale file `.sub` con coordinate `Lat:` / `Lon:` integrate, quindi puoi consultare e usare
le acquisizioni in tre posti:

- **Sul computer — [map.unleashedflip.com](https://map.unleashedflip.com):** apri lo strumento nel browser (vedi
  [Strumenti web](/it/mobile/web-tools)) e carica i file `.sub` da `/ext/subghz/wardriving/` e
  `/ext/subghz/wardriving/autosaved/` per visualizzare tutti i segnali acquisiti su una mappa interattiva.
- **In [qUnleashed](/it/mobile/qunleashed-app):** sincronizza l'archivio del Flipper — le acquisizioni di wardriving
  (autosalvataggi inclusi) compaiono in `Archive → Wardriving`, e tutti i file geotaggati vengono mostrati come pin
  sulla mappa in `Tools → Saved Locations`.
- **Sul Flipper — [Nearby Files](/it/apps/nearby-files):** apri `Apps → GPIO → Nearby Files` per ordinare
  automaticamente i tuoi file `.sub` di wardriving in base alla distanza dalla posizione attuale e aprire/emulare i più
  vicini in pochi secondi.

## Dove sono salvati i file

| Percorso | Contenuto |
|---|---|
| `/ext/subghz/wardriving/` | File `.sub` di wardriving salvati manualmente |
| `/ext/subghz/wardriving/autosaved/` | Segnali salvati automaticamente quando `Autosave` è `ON` |

## Pagine correlate

- [Nearby Files](/it/apps/nearby-files) — sfogliare file Sub-GHz, NFC, RFID e iButton geotaggati ordinati per distanza
- [App companion qUnleashed](/it/mobile/qunleashed-app) — fornisce il GPS via RPC su BLE e mostra le posizioni salvate
- [Strumenti web](/it/mobile/web-tools) — include [map.unleashedflip.com](https://map.unleashedflip.com)
- [Read](/it/subghz/read) e [Radio Settings](/it/subghz/settings)
