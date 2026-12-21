---
title: "NFC Maker"
description: "Crea file NFC per indirizzi MAC Bluetooth, contatti, link, email, numeri di telefono, testo e reti Wi-Fi."
pack: base
category: "NFC"
appid: "nfc_maker"
lastUpdated: false
original: ["https://github.com/Next-Flip/Momentum-Apps/tree/dev/nfc_maker", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nfc_maker"]
---
# NFC Maker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_maker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Crea file NFC per indirizzi MAC Bluetooth, contatti, link, email, numeri di telefono, testo e reti Wi-Fi.

![Screenshot di NFC Maker su Flipper Zero](/pack/screens/nfc_maker.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | NFC |
| **Percorso SD** | `/ext/apps/NFC/nfc_maker.fap` |
| **Autore** | @WillyJL |
| **Versione** | `2.1` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/Next-Flip/Momentum-Apps/tree/dev/nfc_maker" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → NFC → NFC Maker` e scegli un modello NDEF (`HTTPS Link`, `Plain URL`, `WiFi Login`, `Contact Vcard`, `Bluetooth MAC`, `Mail Address`, `Text Note` o `Empty`).
- Scegli il tipo di tag target: `NTAG 203/213/215/216`, `NTAG I2C 1K/2K`, `MIFARE Classic 0.3K/1K/4K` o `SLIX`/`SLIX-S`/`SLIX-L`/`SLIX2`.
- Compila i campi (`Open`, `WPA 2 Personal` o `WPA 2 Enterprise` per il Wi-Fi) e salva il file `.nfc` generato in `/ext/nfc`.
- Emula o scrivi il file salvato da `NFC → Saved`; nota che iOS/iPhone non supporta alcuni tipi NDEF come `Contact Vcard` e `WiFi Login`.

## Note del pacchetto

crea tag con URL, Wi-Fi e altro.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/Next-Flip/Momentum-Apps/tree/dev/nfc_maker)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nfc_maker)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
