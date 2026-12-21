---
title: "Coffee EEPROM"
description: "Legge e modifica i chip di memoria EEPROM di macchine da caffè ed espresso compatibili via GPIO."
pack: extra
category: "GPIO"
appid: "coffee_eeprom"
lastUpdated: false
original: ["https://github.com/wh00hw/Coffee-EEPROM-FAP", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/coffee_eeprom"]
---
# Coffee EEPROM

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/coffee_eeprom.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Legge e modifica i chip di memoria EEPROM di macchine da caffè ed espresso compatibili via GPIO.

![Screenshot di Coffee EEPROM su Flipper Zero](/pack/screens/coffee_eeprom.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `Programmers` |
| **Percorso SD** | `/ext/apps/GPIO/Programmers/coffee_eeprom.fap` |
| **Autore** | wh00hw |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/wh00hw/Coffee-EEPROM-FAP" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega l'EEPROM della macchina del caffè ai GPIO di Flipper: `SDA` → pin 15 (`C1`), `SCL` → pin 16 (`C0`), `VCC` (`3.3V`) → pin 9, `GND` → pin 18, con due resistenze di pull-up da `4.7kΩ` (`SDA`→`VCC` e `SCL`→`VCC`).
- Apri `Apps → GPIO → Programmers → Coffee EEPROM` per leggere il saldo crediti corrente all'avvio.
- Controlli: premi `Left` per caricare un dump `.bin` dallo storage, `Right` per salvare il dump `.bin` dell'EEPROM in `/ext/apps_data/coffee_eeprom/Dump` e tieni premuto `OK` per entrare nell'editor del credito.
- Nell'editor del credito usa `Left`/`Right` per spostare il cursore delle cifre e `Up`/`Down` per impostare il valore (da `0.01` a `655.35`).

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/wh00hw/Coffee-EEPROM-FAP)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/coffee_eeprom)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
