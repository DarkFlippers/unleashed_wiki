---
title: "HID File Transfer"
description: "Trasferimento file tramite USB HID (scarica l'app client dal repository originale)."
pack: extra
category: "USB"
appid: "hidtransfer"
lastUpdated: false
original: ["https://github.com/Kavakuo/HID-File-Transfer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/hid_file_transfer"]
---
# HID File Transfer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/hidtransfer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Trasferimento file tramite USB HID (scarica l'app client dal repository originale).

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | USB |
| **Percorso SD** | `/ext/apps/USB/hidtransfer.fap` |
| **Autore** | Kavakuo |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/Kavakuo/HID-File-Transfer" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Trasferisce file via USB HID (~260 KB/s su 6 endpoint) senza accesso a memorie USB di massa; richiede Windows (PowerShell, anche senza privilegi elevati) o Linux (richiede root).
- Fase 1: apri un editor di testo sull'host, esegui il payload BadUSB `HIDMinimalClient` (~3 min), salva ed esegui lo script PowerShell/Bash generato, quindi estrai e avvia lo `.zip` creato.
- Fase 2: apri `Apps → USB → HID File Transfer`, scegli `Send Client` per inviare `HIDFullClient.zip`/`HIDFullClient.exe.zip` (~60 KB/s), poi avvia `HIDFullClient` sul PC.
- Usa `Send File` o `Receive File` (oppure `Debug Send`/`Debug Receive`) per scambiare file con l'host.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/Kavakuo/HID-File-Transfer)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/hid_file_transfer)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
