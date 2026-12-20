---
title: "Flipper Wedge"
description: "Legge tag RFID/NFC e digita i loro UID come tastiera HID via USB o Bluetooth. Supporta 5 modalità di scansione e record di testo NDEF."
pack: extra
category: "Tools"
appid: "flipper_wedge"
lastUpdated: false
original: ["https://github.com/DangerousThings/flipper-wedge", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_wedge"]
---
# Flipper Wedge

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_wedge.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">Strumenti</span>
</div>

Legge tag RFID/NFC e digita i loro UID come tastiera HID via USB o Bluetooth. Supporta 5 modalità di scansione e record di testo NDEF.

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Strumenti |
| **Percorso SD** | `/ext/apps/Tools/flipper_wedge.fap` |
| **Autore** | Dangerous Things |
| **Versione** | `1.1` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/flipper_wedge) |

## Come usarla

- Apri `Apps → Tools → Flipper Wedge`, entra in `Settings` e scegli `Output:` (USB o Bluetooth tramite `Pair Bluetooth...`) più `KB Layout:`.
- Seleziona una delle 5 modalità di scansione (`Start Mode:`) e avvicina un tag NFC o RFID per digitare il suo UID o record di testo NDEF come tastiera HID.
- Regola `Byte Delimiter:`, `Append Enter:`, `NDEF Max Len:` e `Log to SD:` (i log si salvano in `/ext/apps_data/flipper_wedge/scan_log.txt`; i layout in `layouts/`).

## Note del pacchetto

Legge tag NFC/RFID e digita gli UID come tastiera HID via USB o Bluetooth.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/DangerousThings/flipper-wedge)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_wedge)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/flipper_wedge)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
