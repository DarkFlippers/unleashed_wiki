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

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `Programmers` |
| **Percorso SD** | `/ext/apps/GPIO/Programmers/coffee_eeprom.fap` |
| **Autore** | wh00hw |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

- Collega il chip EEPROM della macchina da caffè target ai pin I2C di Flipper (`C0` SCL / `C1` SDA).
- Apri `Apps → GPIO → Programmers → Coffee EEPROM` per leggere, modificare e scrivere il contenuto del chip.
- I dump `.bin` dell'EEPROM vengono salvati in `/ext/apps_data/coffee_eeprom/Dump`.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/wh00hw/Coffee-EEPROM-FAP)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/coffee_eeprom)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
