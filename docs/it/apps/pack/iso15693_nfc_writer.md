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

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | NFC |
| **Percorso SD** | `/ext/apps/NFC/iso15693_nfc_writer.fap` |
| **Autore** | ch4istO |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

- Apri `Apps → NFC → ISO 15693-3 NFC Writer` e avvicina un tag ISO 15693-3 (NFC-V) al retro di Flipper.
- Usa `Read Single Block`, `Read Dump`, `Write Single Block`, `Write Dump` o `FF to All Block` (file `.txt` in `/ext/apps_data/ISO15693-3_Writer`).
- Configura `AFI`/`DSFID` o blocca i blocchi tramite `Lock Block`, `Lock All Blocks` e `Lock AFI` (il blocco è irreversibile).

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/ch4istO/unleashed-firmware/tree/dev/applications_user/iso15693_nfc_writer)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iso15693_nfc_writer)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
