---
title: "NFC Login"
description: "Accesso desktop tramite NFC utilizzando USB HID o BLE HID."
pack: extra
category: "NFC"
appid: "nfc_login"
lastUpdated: false
original: ["https://github.com/Play2BReal/NFC-Login", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_login"]
---
# NFC Login

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_login.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Accesso desktop tramite NFC utilizzando USB HID o BLE HID.

![Screenshot di NFC Login su Flipper Zero](/pack/screens/nfc_login.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | NFC |
| **Percorso SD** | `/ext/apps/NFC/nfc_login.fap` |
| **Autore** | Play2BReal |
| **Versione** | `1.1.3` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/Play2BReal/NFC-Login" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega Flipper al computer via USB HID o BLE HID e apri `Apps → NFC → NFC Login` (al primo avvio richiede un passcode opzionale AES-256-CBC legato al secure enclave di Flipper).
- Scegli `Add NFC Card` (o importa da `.nfc`), assegnale un nome, avvicina il tag e imposta una password; gestisci le voci salvate in `List Cards` (archiviate in `/ext/apps_data/nfc_login`).
- Seleziona `Start Scan` e avvicina un tag registrato per digitare automaticamente la sua password; premi `Back` per fermare la scansione.
- In `Settings` cambia modalità USB/BLE, regola ritardi, invio di Enter, layout `.kl` (`/ext/badusb/assets/layouts`) o `Active Scan` (`ON` mantiene il campo attivo; `OFF` richiede di premere `OK` a ogni scansione).

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/Play2BReal/NFC-Login)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_login)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
