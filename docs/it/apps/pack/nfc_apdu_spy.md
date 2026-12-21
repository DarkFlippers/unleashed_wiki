---
title: "NFC Apdu Spy"
description: "Emula un badge ISO14443-4A e registra tutti gli APDU inviati da uno smartphone."
pack: extra
category: "NFC"
appid: "nfc_apdu_spy"
lastUpdated: false
original: ["https://github.com/Menrix/NFC_Apdu_Spy", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_apdu_spy"]
---
# NFC Apdu Spy

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_apdu_spy.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Emula un badge ISO14443-4A e registra tutti gli APDU inviati da uno smartphone.

![Screenshot di NFC Apdu Spy su Flipper Zero](/pack/screens/nfc_apdu_spy.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | NFC |
| **Percorso SD** | `/ext/apps/NFC/nfc_apdu_spy.fap` |
| **Autore** | Menrix (Don_Key_Moustache) |
| **Versione** | `1.0.2` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/Menrix/NFC_Apdu_Spy" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → NFC → NFC Apdu Spy`, scegli un profilo `.txt` in `/ext/apps_data/nfc_apdu_spy/profiles` (oppure `Scan` di un tag reale per crearne uno) e avvia lo sniffing.
- Avvicina un telefono o lettore a Flipper per emulare il tag ISO14443-4A / ISO-DEP e vedere in tempo reale APDU e risposte bidirezionali; salva i log `.txt` datati in `/ext/apps_data/nfc_apdu_spy` all'uscita.
- Controlli: `Left`/`Right` o `OK` lungo alternano vista 1-bit/Grigi, `Back` ferma lo sniffing (chiede se salvare) e `OK` lungo nella lista tag rinomina o elimina un profilo.
- Modifica i profili `.txt` con `# Name`, `UID`, `ATQA`, `SAK`, `ATS` e regole `<APDU> <reply>` (usa `*` come risposta jolly predefinita).

## Note del pacchetto

Emula un tag ISO14443-4A / ISO-DEP con profili modificabili e registra tutti gli APDU e le risposte in tempo reale e in `apps_data/nfc_apdu_spy`.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/Menrix/NFC_Apdu_Spy)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_apdu_spy)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
