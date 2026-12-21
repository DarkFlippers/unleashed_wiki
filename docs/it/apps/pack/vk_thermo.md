---
title: "VK Thermo"
description: "Legge la temperatura dagli impianti VivoKey Thermo o Temptress via NFC. Supporta sensori TMP112/117/119, monitoraggio multi-dispositivo, cronologia e grafici."
pack: extra
category: "NFC"
appid: "vk_thermo"
lastUpdated: false
original: ["https://github.com/VivoKey/vkthermo-flipper", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vk_thermo"]
---
# VK Thermo

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/vk_thermo.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Legge la temperatura dagli impianti VivoKey Thermo o Temptress via NFC. Supporta sensori TMP112/117/119, monitoraggio multi-dispositivo, cronologia e grafici.

![Screenshot di VK Thermo su Flipper Zero](/pack/screens/vk_thermo.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | NFC |
| **Percorso SD** | `/ext/apps/NFC/vk_thermo.fap` |
| **Autore** | VivoKey Technologies |
| **Versione** | `1.1` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/VivoKey/vkthermo-flipper" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → NFC → VK Thermo` (la scansione continua parte subito) e tieni l'antenna NFC sopra un impianto ISO15693 VivoKey Thermo o Temptress.
- In scansione: `Left` apre il grafico, `OK` apre il log, `Right` apre le impostazioni (`Temp Unit:`, `EH Timeout:`, `Vibro/Haptic:`, `Sound:`, `LED FX:`), `Back` esce.
- In Log/Graph: `Left`/`Right` scorre gli UID tracciati; tieni `OK` in Log per cancellare la cronologia o premi `OK` in Graph per attivare/disattivare la modalità confronto.
- Le letture vengono esportate automaticamente per UID in `/ext/apps_data/vk_thermo/<UID>.csv` (`timestamp,device_type,celsius,fahrenheit,celsius2,fahrenheit2`).

## Note del pacchetto

Legge la temperatura dagli impianti VivoKey Thermo via NFC ISO15693.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/VivoKey/vkthermo-flipper)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vk_thermo)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
