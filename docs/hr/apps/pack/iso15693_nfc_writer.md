---
title: "ISO 15693-3 NFC Writer"
description: "Čitanje i pisanje podatkovnih blokova na visokofrekventnim ISO 15693-3 (NFC-V) RFID/NFC oznakama."
pack: extra
category: "NFC"
appid: "iso15693_nfc_writer"
lastUpdated: false
original: ["https://github.com/ch4istO/unleashed-firmware/tree/dev/applications_user/iso15693_nfc_writer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iso15693_nfc_writer"]
---
# ISO 15693-3 NFC Writer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/iso15693_nfc_writer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Čitanje i pisanje podatkovnih blokova na visokofrekventnim ISO 15693-3 (NFC-V) RFID/NFC oznakama.

![Snimka zaslona aplikacije ISO 15693-3 NFC Writer na Flipper Zero](/pack/screens/iso15693_nfc_writer.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | NFC |
| **Putanja na SD kartici** | `/ext/apps/NFC/iso15693_nfc_writer.fap` |
| **Autor** | ch4istO |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/ch4istO/unleashed-firmware/tree/dev/applications_user/iso15693_nfc_writer" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → NFC → ISO 15693-3 NFC Writer` i prislonite ISO 15693-3 / NFC-V oznaku (npr. `ICODE SLIX`) na stražnju stranu Flippera.
- Postavite `Set Address` i `Set Data` (zadano 4 bajta) prije `Read/Write Single Block`, ili koristite `Read Dump`, `Write Dump` i `FF to All Block` (`.txt` dumpovi u `/ext/apps_data/ISO15693-3_Writer/`).
- Konfigurirajte heksadecimalne vrijednosti putem `Set AFI` / `Set DSFID` za upis identifikatora sustava ili koristite `Lock Block`, `Lock All Blocks`, `Lock AFI` i `Lock DSFID` (sve operacije zaključavanja trajne su i nepovratne).

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/ch4istO/unleashed-firmware/tree/dev/applications_user/iso15693_nfc_writer)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iso15693_nfc_writer)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
