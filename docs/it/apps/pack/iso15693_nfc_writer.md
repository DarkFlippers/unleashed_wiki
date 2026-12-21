---
title: "ISO 15693-3 NFC Writer"
description: "Legge e scrive blocchi di dati su tag RFID/NFC ad alta frequenza ISO 15693-3 (NFC-V)."
pack: extra
category: "NFC"
appid: "iso15693_nfc_writer"
lastUpdated: false
original: ["https://github.com/ch4istO/unleashed-firmware/tree/dev/applications_user/iso15693_nfc_writer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iso15693_nfc_writer"]
---
# ISO 15693-3 NFC Writer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/iso15693_nfc_writer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Legge e scrive blocchi di dati su tag RFID/NFC ad alta frequenza ISO 15693-3 (NFC-V).

![Screenshot di ISO 15693-3 NFC Writer su Flipper Zero](/pack/screens/iso15693_nfc_writer.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | NFC |
| **Percorso SD** | `/ext/apps/NFC/iso15693_nfc_writer.fap` |
| **Autore** | ch4istO |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/ch4istO/unleashed-firmware/tree/dev/applications_user/iso15693_nfc_writer" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → NFC → ISO 15693-3 NFC Writer` e appoggia un tag ISO 15693-3 / NFC-V (es. `ICODE SLIX`) sul retro di Flipper.
- Imposta `Set Address` e `Set Data` (4 byte predefiniti) prima di `Read/Write Single Block`, oppure usa `Read Dump`, `Write Dump` e `FF to All Block` (dump `.txt` in `/ext/apps_data/ISO15693-3_Writer/`).
- Configura i valori esadecimali con `Set AFI` / `Set DSFID` per scrivere gli identificativi di sistema, oppure usa `Lock Block`, `Lock All Blocks`, `Lock AFI` e `Lock DSFID` (tutti i blocchi sono permanenti e irreversibili).

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/ch4istO/unleashed-firmware/tree/dev/applications_user/iso15693_nfc_writer)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iso15693_nfc_writer)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
