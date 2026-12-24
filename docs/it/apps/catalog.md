---
title: Varianti di build e app incluse
order: 10
original: [https://github.com/DarkFlippers/unleashed-firmware/blob/dev/ReadMe.md, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/CHANGELOG.md, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/main, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/system]
sources: [unleashed-readme, unleashed-src]
---
# Varianti di build e app incluse

Ogni installazione di Unleashed combina fino a **tre livelli** di app:

1. **App di sistema (integrate)** — fanno parte del firmware stesso e sono incluse in **ogni** build.
2. **Pacchetto Base (82 app)** — selezione di strumenti, sensori e giochi della community, preinstallata nella build **predefinita** e nella build <span class="ul-build-tag ul-build-e">e</span>.
3. **Pacchetto Extra (314 app)** — l'intera raccolta della community, preinstallata solo nella build <span class="ul-build-tag ul-build-e">e</span>.

## Varianti di build {#build-variants}

I file di release si chiamano `flipper-z-f7-update-(version)(e / c).tgz`. La lettera finale sceglie quali pacchetti sono preinstallati:

| Build | Suffisso | App di sistema | Pacchetto Base (82) | Pacchetto Extra (314) | A chi è rivolta |
|---|:---:|:---:|:---:|:---:|---|
| **Predefinita** | *(nessuno)* | Sì | Sì | No | Uso quotidiano con le app principali |
| <span class="ul-build-tag ul-build-e">e</span> **Extra** | `e` | Sì | Sì | Sì | Tutto preinstallato (396 app dei pacchetti) |
| <span class="ul-build-tag ul-build-c">c</span> **Clean** | `c` | Sì | No | No | Installazione minimale se scegli i tuoi `.fap` |

Il modo più semplice per installare o cambiare variante è il [Web Installer](/it/mobile/web-tools) (vedi [Installare Unleashed](/it/start/install)).

::: tip Le app integrate restano protette
Le app di sistema **non** fanno parte dei pacchetti Base o Extra. Gli aggiornamenti del firmware le scrivono separatamente sulla scheda SD: un pacchetto non sovrascrive mai un'app integrata.
:::

## Pacchetti Base ed Extra {#base-and-extra-packs}

Entrambi i pacchetti sono mantenuti in [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/tree/dev) e consultabili qui sulla wiki con screenshot, cablaggi e guide d'uso:

- **[Sfoglia tutte le 396 app dei pacchetti](/it/apps/pack/)** — filtra per pacchetto, categoria o parola chiave
- **[Pacchetto Base (82 app)](/it/apps/pack/?pack=base)** — incluso nella build **predefinita** e nella build <span class="ul-build-tag ul-build-e">e</span>
- **[Pacchetto Extra (314 app)](/it/apps/pack/?pack=extra)** — incluso nella build <span class="ul-build-tag ul-build-e">e</span>

### Installare o aggiornare un pacchetto manualmente

Per aggiungere un pacchetto a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span> (o aggiornare le app tra una release del firmware e l'altra):

1. Scarica il file `.zip` Base o Extra dalle [release di xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest).
2. Estrailo e copia le cartelle delle categorie in `/ext/apps/` sulla scheda microSD.
3. Verifica che la versione API del pacchetto coincida con quella del firmware (`Current API:` in cima al changelog).

## App di sistema integrate (in ogni build)

### Menu principale

Sub-GHz, Archive, Settings e i servizi principali sono compilati nel firmware. Nel menu principale trovi anche queste app integrate:

| App | Cosa fa | Origine / autori |
|---|---|---|
| GPIO | controllo pin GPIO, bridge USB-UART, strumenti 1-Wire/iButton | OFW |
| iButton | leggere, salvare ed emulare chiavi Dallas / Cyfral / Metakom | OFW |
| Infrared | acquisire, salvare e inviare segnali IR; telecomandi universali | OFW |
| NFC | leggere, salvare, emulare e analizzare carte NFC | OFW |
| 125 kHz RFID | leggere, salvare, emulare e scrivere tag RFID LF | OFW |
| Bad USB | payload DuckyScript via USB e BadKB via Bluetooth | OFW + BadKB (Willy-JL, ClaraCrazy, XFW) |
| U2F | token di sicurezza FIDO U2F via USB ([U2F](/it/apps/u2f)) | OFW |
| Clock | orologio da comodino con luminosità, sveglia e timer ([Clock](/it/apps/clock)) | @nymda, @Willy-JL, @mishamyte, @xMasterX |
| Sub-GHz Remote | associare fino a 5 file `.sub` ai pulsanti ([Sub-GHz Remote](/it/subghz/remote)) | @gid9798, @xMasterX |

### In `Main Menu → Apps`

| App | Cartella | Cosa fa | Origine / autori |
|---|---|---|---|
| MFKey | NFC | recuperare chiavi MIFARE Classic dai nonce di Detect Reader ([MFKey](/it/nfc/mfkey-app)) | @noproto |
| T5577 | RFID | leggere, modificare, scrivere, cancellare e intercettare password T5577 ([T5577](/it/rfid/t5577-app)) | @mishamyte |
| Nice O-Code | Sub-GHz | recuperare il codice installatore dai telecomandi Nice O-Code ([Nice O-Code](/it/subghz/nice-o-code)) | @xMasterX |
| Security+ PIN | Sub-GHz | trovare il PIN tastiera da catture Security+ 2.0 ([Security+ PIN](/it/subghz/secplus-pin)) | @xMasterX |
| Seed Capturer | Sub-GHz | raccogliere coppie Fix + Hop per recupero Seed offline ([Seed Capturer](/it/subghz/seed-capturer)) | @xMasterX |
| Remote Analyzer | Sub-GHz | decodificare telecomandi su CC1101 interno con analizzatore di frequenza ([Remote Analyzer](/it/subghz/remote-analyzer)) | @xMasterX |
| Sub-GHz RAW Edit | Sub-GHz | tagliare, unire e decodificare file RAW `.sub` ([Editor RAW](/it/subghz/raw-editor)) | Lechnio |
| SIM800 | GPIO | pilotare un modulo GSM SIM800C/SIM800L: chiamate, SMS, USSD, AT ([SIM800](/it/gpio/sim800)) | @xMasterX |
| FindMy Flipper | Bluetooth | beacon BLE per Apple Find My / Google Find My Device ([FindMy Flipper](/it/apps/find-my-flipper)) | @MatthewKuKanich |
| USB Keyboard & Mouse | USB | telecomando HID tastiera/mouse via USB ([Telecomando HID](/it/apps/hid-remote)) | OFW |
| Bluetooth Remote | Bluetooth | telecomando HID tastiera/mouse via Bluetooth ([Telecomando HID](/it/apps/hid-remote)) | OFW |
| Snake Game | Games | il classico Snake ([Snake](/it/apps/snake)) | OFW |

Unleashed include anche **stili del menu principale** (`Settings → Main Menu → Style`, vedi [Stili del menu principale](/it/apps/menu-styles)) e il **runner JavaScript** per script `.js` (vedi [JavaScript](/it/dev/js-about)).

## Catalogo ufficiale Flipper

Unleashed resta compatibile con l'API ufficiale, quindi puoi installare app anche da [Flipper Lab](https://lab.flipper.net/apps) o dalla scheda **Apps** dell'[app mobile Flipper](/it/mobile/mobile-app). Vedi [App su scheda SD](/it/apps/sd-card-apps).

## Pagine correlate

- [Elenco dei pacchetti di app (396 app)](/it/apps/pack/)
- [App su scheda SD (.fap)](/it/apps/sd-card-apps)
- [Risoluzione problemi delle app](/it/apps/troubleshoot)
- [Installare Unleashed](/it/start/install)
