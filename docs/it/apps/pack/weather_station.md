---
title: "Weather Station"
description: "Riceve dati meteo da un'ampia gamma di sensori remoti Sub-GHz supportati."
pack: base
category: "Sub-GHz"
appid: "weather_station"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/weather_station"]
---
# Weather Station

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/weather_station.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Sensors</span>
</div>

Riceve dati meteo da un'ampia gamma di sensori remoti Sub-GHz supportati.

![Screenshot di Weather Station su Flipper Zero](/pack/screens/weather_station.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | Sub-GHz |
| **Sottocartella** | `Sensors` |
| **Percorso SD** | `/ext/apps/Sub-GHz/Sensors/weather_station.fap` |
| **Versione** | `2.2` |
| **Catalogo ufficiale** | [Ufficiale (OFW)](https://lab.flipper.net/apps/weather_station) |

## Come usarla

- Apri `Apps → Sub-GHz → Sensors → Weather Station` e scegli `Read Weather Station` per ricevere i sensori meteo Sub-GHz nelle vicinanze.
- Regola `Frequency`, `Hopping` e `Modulation` (CC1101 interno o esterno), oppure usa `Lock Keyboard` durante l'ascolto non presidiato.
- Scegli `Read RAW File` per decodificare i pacchetti meteo da una cattura `.sub` RAW salvata in `/ext/subghz`.

## Note del pacchetto

Aggiunto supporto radio esterna + lettura file RAW (decodifica sensori da una registrazione Sub-GHz RAW salvata) di @Lechnio.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/weather_station)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/weather_station)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
