---
title: "I2C BMS Reader"
description: "Lettore di batterie SBS e strumento di servizio per controller TI BQ30/BQ40."
pack: extra
category: "GPIO"
appid: "battery_reader"
lastUpdated: false
original: ["https://github.com/gazirov/battery_reader", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/battery_reader"]
---
# I2C BMS Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/battery_reader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Lettore di batterie SBS e strumento di servizio per controller TI BQ30/BQ40.

![Screenshot di I2C BMS Reader su Flipper Zero](/pack/screens/battery_reader.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Percorso SD** | `/ext/apps/GPIO/battery_reader.fap` |
| **Autore** | gazirov |
| **Versione** | `0.4.0` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/gazirov/battery_reader" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega un'interfaccia SMBus/I2C di smart battery (solo logica 3.3V) ai pin di Flipper `C0` (pin 16, `SCL`), `C1` (pin 15, `SDA`) e `GND`; alimenta la batteria dal proprio pacco, mai dai GPIO di Flipper.
- Apri `Apps → GPIO → I2C BMS Reader` per scansionare il bus, leggere le metriche SBS (tensione, corrente, carica, capacità, cicli, tensioni per cella) ed esportare report datati sulla scheda SD.
- Rileva automaticamente i profili DJI `BQ40z307`/`BQ9003` e `BQ30z55`/`BQ30z554` con preset DJI/TI `Unseal` e `Full Access`, `Clear PF` con conferma a pressione prolungata e `Seal / Reset Access`.
- Sicurezza: ripara i guasti fisici prima di azzerare il PF, richiudi sempre dopo la manutenzione ed evita pacchi danneggiati; le scritture BQ30 sono bloccate se una cella è `< 3600 mV`, `> 4400 mV` o con scarto `> 200 mV`.

## Note del pacchetto

Lettore/strumento di servizio per batterie SBS con controller TI BQ30/BQ40 (via I2C).

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/gazirov/battery_reader)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/battery_reader)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
