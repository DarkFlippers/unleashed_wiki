---
title: Varijante izdanja i uključene aplikacije
order: 10
original: [https://github.com/DarkFlippers/unleashed-firmware/blob/dev/ReadMe.md, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/CHANGELOG.md, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/main, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/system]
sources: [unleashed-readme, unleashed-src]
---
# Varijante izdanja i uključene aplikacije

Svaka instalacija Unleasheda sastoji se od najviše **tri sloja** aplikacija:

1. **Ugrađene sistemske aplikacije** — dio samog firmvera, instaliraju se u **svakoj** inačici.
2. **Paket Base (82 aplikacije)** — odabrani alati, senzori i igre zajednice, predinstalirani u **zadanoj** i <span class="ul-build-tag ul-build-e">e</span> inačici.
3. **Paket Extra (314 aplikacija)** — potpuna zbirka zajednice, predinstalirana samo u <span class="ul-build-tag ul-build-e">e</span> inačici.

## Varijante izdanja {#build-variants}

Datoteke izdanja zovu se `flipper-z-f7-update-(version)(e / c).tgz`. Slovo na kraju određuje koji su paketi predinstalirani:

| Inačica | Sufiks | Sistemske | Paket Base (82) | Paket Extra (314) | Za koga |
|---|:---:|:---:|:---:|:---:|---|
| **Zadana** | *(nema)* | Da | Da | Ne | Svakodnevna upotreba s osnovnim aplikacijama |
| <span class="ul-build-tag ul-build-e">e</span> **Extra** | `e` | Da | Da | Da | Sve predinstalirano (396 aplikacija iz paketa) |
| <span class="ul-build-tag ul-build-c">c</span> **Clean** | `c` | Da | Ne | Ne | Minimalna instalacija ako sami birate `.fap` datoteke |

Najlakši način za instalaciju ili promjenu varijante je [Web Installer](/hr/mobile/web-tools) (pogledajte [Instalacija Unleasheda](/hr/start/install)).

::: tip Ugrađene aplikacije ostaju zaštićene
Sistemske aplikacije **nisu** dio paketa Base ni Extra. Ažuriranje Unleasheda zapisuje ih odvojeno na SD karticu, pa paket aplikacija nikad ne može prebrisati ugrađenu aplikaciju.
:::

## Paketi Base i Extra {#base-and-extra-packs}

Oba paketa održavaju se u [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/tree/dev) i možete ih pregledavati izravno ovdje na wikiju sa snimkama zaslona, shemama spajanja i uputama:

- **[Pregledaj svih 396 aplikacija iz paketa](/hr/apps/pack/)** — filtriraj po paketu, kategoriji ili ključnoj riječi
- **[Paket Base (82 aplikacije)](/hr/apps/pack/?pack=base)** — uključen u **zadanu** i <span class="ul-build-tag ul-build-e">e</span> inačicu
- **[Paket Extra (314 aplikacija)](/hr/apps/pack/?pack=extra)** — uključen u <span class="ul-build-tag ul-build-e">e</span> inačicu

### Ručna instalacija ili ažuriranje paketa

Za dodavanje paketa u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu (ili ažuriranje između izdanja firmvera):

1. Preuzmite `.zip` paket Base ili Extra sa stranice [izdanja xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest).
2. Raspakirajte i kopirajte mape kategorija u `/ext/apps/` na microSD kartici.
3. Provjerite odgovara li API verzija paketa vašem firmveru (`Current API:` na vrhu changeloga).

## Ugrađene sistemske aplikacije (u svakoj inačici)

### Glavni izbornik

Sub-GHz, Archive, Settings i glavni servisi ugrađeni su izravno u firmver. U glavnom izborniku dostupne su i ove ugrađene aplikacije:

| Aplikacija | Što radi | Podrijetlo / autori |
|---|---|---|
| GPIO | upravljanje GPIO pinovima, USB-UART most, 1-Wire/iButton alati | OFW |
| iButton | čitanje, spremanje i emulacija Dallas / Cyfral / Metakom ključeva | OFW |
| Infrared | snimanje, spremanje i slanje IR signala; univerzalni daljinski | OFW |
| NFC | čitanje, spremanje, emulacija i analiza NFC kartica | OFW |
| 125 kHz RFID | čitanje, spremanje, emulacija i pisanje LF RFID oznaka | OFW |
| Bad USB | DuckyScript skripte preko USB-a i BadKB preko Bluetootha | OFW + BadKB (Willy-JL, ClaraCrazy, XFW) |
| U2F | FIDO U2F sigurnosni ključ preko USB-a ([U2F](/hr/apps/u2f)) | OFW |
| Clock | noćni sat s podešavanjem svjetline, alarmom i tajmerom ([Clock](/hr/apps/clock)) | @nymda, @Willy-JL, @mishamyte, @xMasterX |
| Sub-GHz Remote | pridruživanje do 5 spremljenih `.sub` datoteka tipkama ([Sub-GHz Remote](/hr/subghz/remote)) | @gid9798, @xMasterX |

### Unutar `Main Menu → Apps`

| Aplikacija | Mapa | Što radi | Podrijetlo / autori |
|---|---|---|---|
| MFKey | NFC | oporavak MIFARE Classic ključeva iz nonceova Detect Readera ([MFKey](/hr/nfc/mfkey-app)) | @noproto |
| T5577 | RFID | čitanje, uređivanje, pisanje, brisanje i hvatanje lozinki na T5577 ([T5577](/hr/rfid/t5577-app)) | @mishamyte |
| Nice O-Code | Sub-GHz | oporavak instalaterskog koda za daljinske Nice O-Code ([Nice O-Code](/hr/subghz/nice-o-code)) | @xMasterX |
| Security+ PIN | Sub-GHz | pronalazak PIN-a tipkovnice iz snimke Security+ 2.0 ([Security+ PIN](/hr/subghz/secplus-pin)) | @xMasterX |
| Seed Capturer | Sub-GHz | prikupljanje Fix + Hop parova za offline oporavak Seeda ([Seed Capturer](/hr/subghz/seed-capturer)) | @xMasterX |
| Remote Analyzer | Sub-GHz | dekodiranje daljinskih na internom CC1101 s analizatorom frekvencija ([Remote Analyzer](/hr/subghz/remote-analyzer)) | @xMasterX |
| Sub-GHz RAW Edit | Sub-GHz | rezanje, spajanje i dekodiranje RAW `.sub` snimki ([RAW uređivač](/hr/subghz/raw-editor)) | Lechnio |
| SIM800 | GPIO | upravljanje GSM modulom SIM800C/SIM800L: pozivi, SMS, USSD, AT ([SIM800](/hr/gpio/sim800)) | @xMasterX |
| FindMy Flipper | Bluetooth | BLE lokacijski signal za Apple Find My / Google Find My Device ([FindMy Flipper](/hr/apps/find-my-flipper)) | @MatthewKuKanich |
| USB Keyboard & Mouse | USB | HID daljinski tipkovnice/miša preko USB-a ([HID daljinski](/hr/apps/hid-remote)) | OFW |
| Bluetooth Remote | Bluetooth | HID daljinski tipkovnice/miša preko Bluetootha ([HID daljinski](/hr/apps/hid-remote)) | OFW |
| Snake Game | Games | klasična zmija ([Snake](/hr/apps/snake)) | OFW |

Unleashed također uključuje **stilove glavnog izbornika** (`Settings → Main Menu → Style`, pogledajte [Stilovi glavnog izbornika](/hr/apps/menu-styles)) i **JavaScript pokretač** za `.js` skripte (pogledajte [JavaScript](/hr/dev/js-about)).

## Službeni Flipper katalog aplikacija

Unleashed zadržava kompatibilnost sa službenim API-jem, pa aplikacije možete instalirati i putem [Flipper Laba](https://lab.flipper.net/apps) ili kartice **Apps** u [mobilnoj aplikaciji Flipper](/hr/mobile/mobile-app). Pogledajte [Aplikacije na SD kartici](/hr/apps/sd-card-apps).

## Povezane stranice

- [Direktorij paketa aplikacija (396 aplikacija)](/hr/apps/pack/)
- [Aplikacije na SD kartici (.fap)](/hr/apps/sd-card-apps)
- [Rješavanje problema s aplikacijama](/hr/apps/troubleshoot)
- [Instalacija Unleasheda](/hr/start/install)
