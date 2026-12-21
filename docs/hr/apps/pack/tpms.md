---
title: "TPMS Reader"
description: "Koristi Sub-GHz i RFID za čitanje ili aktivaciju TPMS senzora."
pack: extra
category: "Sub-GHz"
appid: "tpms"
lastUpdated: false
original: ["https://github.com/wosk/flipperzero-tpms", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/tpms_receiver"]
---
# TPMS Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tpms.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Sensors</span>
</div>

Koristi Sub-GHz i RFID za čitanje ili aktivaciju TPMS senzora.

![Snimka zaslona aplikacije TPMS Reader na Flipper Zero](/pack/screens/tpms.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | Sub-GHz |
| **Podmapa** | `Sensors` |
| **Putanja na SD kartici** | `/ext/apps/Sub-GHz/Sensors/tpms.fap` |
| **Autor** | @wosk |
| **Verzija** | `2.0` |
| **Službeni katalog** | [Objavio UFW](https://lab.flipper.net/apps/tpms) |

## Kako koristiti

- Otvorite `Apps → Sub-GHz → Sensors → TPMS Reader`, odaberite `Read TPMS` i postavite `Frequency:`, `Hopping:` ili `Modulation:` (FSK/OOK) za prijem paketa senzora.
- Za mirujuće senzore odaberite `Relearn` (ili `Relearn 125kHz`), prislonite stražnju stranu Flippera Zero uz ventil i pritisnite `Right` za 1-sekundni 125 kHz impuls buđenja.
- Koristite `Lock Keyboard` tijekom praćenja (`5V GPIO (pin 1)` je podržan za vanjske Sub-GHz module).

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/wosk/flipperzero-tpms)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/tpms_receiver)
- [Flipper Lab katalog](https://lab.flipper.net/apps/tpms)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
