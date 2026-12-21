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

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/DangerousThings/flipper-wedge" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Tools → Flipper Wedge`, entra in `Settings` e scegli `Output:` (USB HID, Bluetooth via `Pair Bluetooth...` o doppio output simultaneo) oltre a `KB Layout:` internazionale (da `layouts/`).
- Scegli una delle 5 opzioni di `Start Mode:` (`NFC Only`, `RFID Only`, `NDEF Mode`, `NFC + RFID` o `RFID + NFC`) e avvicina un tag per digitarne l'UID o il record di testo NDEF.
- Supporta RFID `125 kHz` (EM4100, HID Prox, Indala) e NFC `13.56 MHz` (ISO14443A/B, MIFARE Classic/Ultralight, NTAG, NDEF Tipo 2/4/5).
- Configura `Byte Delimiter:` (spazio, due punti, trattino, nessuno), `Append Enter:`, `NDEF Max Len:` (`250`/`500`/`1000`), intensità vibrazione e `Log to SD:` (`/ext/apps_data/flipper_wedge/scan_log.txt`).

## Note del pacchetto

Legge tag NFC/RFID e digita gli UID come tastiera HID via USB o Bluetooth.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/DangerousThings/flipper-wedge)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_wedge)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/flipper_wedge)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
