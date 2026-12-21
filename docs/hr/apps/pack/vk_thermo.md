---
title: "VK Thermo"
description: "Očitava temperaturu s implantata VivoKey Thermo ili Temptress putem NFC-a. Podržava senzore TMP112/117/119, praćenje više uređaja, povijest i grafički prikaz."
pack: extra
category: "NFC"
appid: "vk_thermo"
lastUpdated: false
original: ["https://github.com/VivoKey/vkthermo-flipper", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vk_thermo"]
---
# VK Thermo

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/vk_thermo.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Očitava temperaturu s implantata VivoKey Thermo ili Temptress putem NFC-a. Podržava senzore TMP112/117/119, praćenje više uređaja, povijest i grafički prikaz.

![Snimka zaslona aplikacije VK Thermo na Flipper Zero](/pack/screens/vk_thermo.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | NFC |
| **Putanja na SD kartici** | `/ext/apps/NFC/vk_thermo.fap` |
| **Autor** | VivoKey Technologies |
| **Verzija** | `1.1` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/VivoKey/vkthermo-flipper" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → NFC → VK Thermo` (neprekidno skeniranje pokreće se automatski) i držite NFC antenu iznad implantata VivoKey Thermo ili Temptress ISO15693.
- Na zaslonu Scan: `Left` otvara graf, `OK` otvara dnevnik, `Right` otvara postavke (`Temp Unit:`, `EH Timeout:`, `Vibro/Haptic:`, `Sound:`, `LED FX:`), `Back` izlazi.
- U dnevniku/grafu: `Left`/`Right` mijenjaju praćene UID-ove; držite `OK` u dnevniku za brisanje povijesti ili pritisnite `OK` u grafu za način usporedbe.
- Očitanja se automatski izvoze po UID-u u `/ext/apps_data/vk_thermo/<UID>.csv` (`timestamp,device_type,celsius,fahrenheit,celsius2,fahrenheit2`).

## Napomene paketa

Čitanje temperature s implantata VivoKey Thermo putem ISO15693 NFC-a.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/VivoKey/vkthermo-flipper)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vk_thermo)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
