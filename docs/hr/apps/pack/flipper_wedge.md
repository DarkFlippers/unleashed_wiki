---
title: "Flipper Wedge"
description: "Čita RFID/NFC oznake i upisuje njihove UID-ove kao HID tipkovnicu putem USB-a ili Bluetootha. Podržava 5 načina skeniranja i NDEF tekstualne zapise."
pack: extra
category: "Tools"
appid: "flipper_wedge"
lastUpdated: false
original: ["https://github.com/DangerousThings/flipper-wedge", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_wedge"]
---
# Flipper Wedge

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_wedge.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">Alati</span>
</div>

Čita RFID/NFC oznake i upisuje njihove UID-ove kao HID tipkovnicu putem USB-a ili Bluetootha. Podržava 5 načina skeniranja i NDEF tekstualne zapise.

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | Alati |
| **Putanja na SD kartici** | `/ext/apps/Tools/flipper_wedge.fap` |
| **Autor** | Dangerous Things |
| **Verzija** | `1.1` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/flipper_wedge) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/DangerousThings/flipper-wedge" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → Tools → Flipper Wedge`, uđite u `Settings` i odaberite `Output:` (USB HID, Bluetooth putem `Pair Bluetooth...` ili istovremeni dvostruki izlaz) te međunarodni `KB Layout:` (iz `layouts/`).
- Odaberite jednu od 5 opcija za `Start Mode:` (`NFC Only`, `RFID Only`, `NDEF Mode`, `NFC + RFID` ili `RFID + NFC`) i prislonite oznaku kako bi se utipkao njezin UID ili NDEF tekstualni zapis.
- Podržava `125 kHz` RFID (EM4100, HID Prox, Indala) i `13.56 MHz` NFC (ISO14443A/B, MIFARE Classic/Ultralight, NTAG, NDEF Type 2/4/5).
- Konfigurirajte `Byte Delimiter:` (razmak, dvotočka, crtica, bez), `Append Enter:`, `NDEF Max Len:` (`250`/`500`/`1000`), razinu vibracije i `Log to SD:` (`/ext/apps_data/flipper_wedge/scan_log.txt`).

## Napomene paketa

Čita NFC/RFID oznake i upisuje UID-ove kao HID tipkovnica putem USB-a ili BT-a.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/DangerousThings/flipper-wedge)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_wedge)
- [Flipper Lab katalog](https://lab.flipper.net/apps/flipper_wedge)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
