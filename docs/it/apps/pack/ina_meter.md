---
title: "[INA2xx] INA Meter"
description: "Applicazione per leggere sensori TI INAxxx."
pack: extra
category: "GPIO"
appid: "ina_meter"
lastUpdated: false
original: ["https://github.com/cepetr/flipper-tina", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper-tina"]
---
# [INA2xx] INA Meter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ina_meter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Applicazione per leggere sensori TI INAxxx.

![Screenshot di [INA2xx] INA Meter su Flipper Zero](/pack/screens/ina_meter.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `Sensors` |
| **Percorso SD** | `/ext/apps/GPIO/Sensors/ina_meter.fap` |
| **Autore** | cepetr |
| **Versione** | `0.8` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/ina_meter) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/cepetr/flipper-tina" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega un sensore I2C TI `INA219`, `INA226` o `INA228` a `C0` (`SCL`, pin 16) e `C1` (`SDA`, pin 15) (controlla `Wiring info` nell'app).
- Apri `Apps → GPIO → Sensors → [INA2xx] INA Meter`; premi `Left` per la configurazione (`Sensor Type`, `I2C Address`, `Shunt`, `V/I Precision`, `Averaging` in `/ext/apps_data/ina_meter/config.ini`) e `Back` per il misuratore.
- Tieni premuto `Down` nella schermata del misuratore per alternare rapidamente tra due valori di shunt senza rientrare nelle impostazioni.
- Scegli i preset di precisione `Low`/`Medium`/`High`/`Max` (`Averaging` `256`/`1024` su INA226/INA228) e registra log CSV con timestamp in `/ext/apps_data/ina_meter/logs/`.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/cepetr/flipper-tina)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper-tina)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/ina_meter)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
